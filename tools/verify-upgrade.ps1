[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$PreviousDir,
    [string]$AppDir
)
$ErrorActionPreference = 'Stop'
$project = (Resolve-Path -LiteralPath (Split-Path -Parent $PSScriptRoot)).Path
if (!$AppDir) { $AppDir = Join-Path $project 'dist\AlgoStudio' }
$old = (Resolve-Path -LiteralPath $PreviousDir).Path
$new = (Resolve-Path -LiteralPath $AppDir).Path
$previous=(Get-Item -LiteralPath "$old\AlgoStudio.exe").VersionInfo.ProductVersion
if ($previous -notin @('1.0.1','1.1.0','1.2.0')) { throw 'Expected 1.0.1, 1.1.0 or 1.2.0 in PreviousDir.' }
if ($old -eq $new) { throw 'Specify two different, trusted application images.' }
$check = Join-Path $project ('build\upgrade-' + [Guid]::NewGuid().ToString('N'))
if (Test-Path -LiteralPath $check) { throw 'Refusing to reuse a previous profile.' }
[void](New-Item -ItemType Directory -Path $check)
$synthetic = Join-Path $check ('mock-profile-' + [Guid]::NewGuid().ToString('N'))
[void](New-Item -ItemType Directory -Path $synthetic)
$summary = Join-Path $check 'profile-upgrade.txt'
$oldLocal = $env:LOCALAPPDATA
try {
    # The two application versions may read only our freshly created learning profile.
    $env:LOCALAPPDATA = $synthetic
    foreach ($action in @('seed', 'verify')) {
        $app = if ($action -eq 'seed') { $old } else { $new }
        $version = if ($action -eq 'seed') { $previous } else { '1.3.1' }
        if ((Get-Item -LiteralPath "$app\AlgoStudio.exe").VersionInfo.ProductVersion -ne $version) {
            throw "Expected AlgoStudio $version"
        }
        $compiler = Join-Path $app 'runtime\bin\java.exe'
        $cp = (Get-ChildItem -LiteralPath "$app\app" -File -Filter '*.jar' | ForEach-Object { $_.FullName }) -join ';'
        $flags = @('--add-modules=javafx.controls,jdk.compiler,jdk.jdi,jdk.jdwp.agent',
            '-Dfile.encoding=UTF-8','-Dstdout.encoding=UTF-8','-Dstderr.encoding=UTF-8')
        $classes = Join-Path $check $action
        [void](New-Item -ItemType Directory -Path $classes)
        & $compiler @flags -m jdk.compiler/com.sun.tools.javac.Main --add-modules javafx.controls,jdk.jdi -encoding UTF-8 -cp $cp -d $classes "$PSScriptRoot\ProfileRoundTrip.java"
        if ($LASTEXITCODE -ne 0) { throw "Cannot compile the $version test." }
        $lines = & $compiler @flags -Xmx480m '-XX:ActiveProcessorCount=3' '-Dprism.order=sw' "-Dalgostudio.home=$synthetic" "-Dalgostudio.cpp.home=$app\cpp" "-Dalgostudio.cpp.runner=$app\cpp\algostudio-lessons.exe" -cp "$classes;$cp" cn.algostudio.desktop.ProfileRoundTrip $synthetic $action $previous
        if ($LASTEXITCODE -ne 0) { throw "Upgrade check failed for $version." }
        $lines | Write-Output
        $result = @($lines | Where-Object { $_ -like "PASS $version *" })
        if ($result.Count -ne 1) { throw "No unique result for $version." }
        [IO.File]::AppendAllText($summary, $result[0] + [Environment]::NewLine, [Text.UTF8Encoding]::new($false))
    }
} finally {
    $env:LOCALAPPDATA = $oldLocal
}
Write-Host "Upgrade checks passed. Report: $summary"
