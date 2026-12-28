[CmdletBinding()]
param(
    [string] $AppDir,
    [switch] $FromBuild,
    [ValidateSet('First','All','Remaining')] [string] $Mode = 'First',
    [string] $Lesson,
    [ValidateRange(0,2147483647)] [int] $Example = 0,
    [string] $ChangedSince
)

$ErrorActionPreference = 'Stop'
$project = (Resolve-Path -LiteralPath (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))).Path
if ($FromBuild -and $AppDir) { throw 'Choose either -AppDir or -FromBuild.' }
if ($Lesson -and $Lesson -cnotmatch '^[a-z0-9][a-z0-9-]*(,[a-z0-9][a-z0-9-]*)*$') {
    throw 'Provide lowercase lesson IDs separated by commas.'
}
if ($Example -gt 0 -and (!$Lesson -or $Lesson.Contains(','))) {
    throw '-Example needs a single -Lesson.'
}
if (!$Lesson) { $Lesson = '-' }
$modeName = @('First','All','Remaining') | Where-Object { $_ -eq $Mode }
if ($ChangedSince) { $ChangedSince = (Resolve-Path -LiteralPath $ChangedSince).Path }

if ($FromBuild) {
    $jdk = $env:JAVA_HOME
    if (!$jdk) { $jdk = $env:JAVA_HOME_21_X64 }
    if (!$jdk) { throw 'Set JAVA_HOME to a JDK 21 directory.' }
    $java = Join-Path $jdk 'bin\java.exe'
    $cpp = $env:ALGOSTUDIO_CPP_HOME
    if (!$cpp) { $cpp = Join-Path $project 'build\toolchain\cpp' }
    $roots = foreach ($module in 'core','engine','library','renderer','debugger') {
        $compiled = Join-Path $project "algo-$module\build\classes\java\main"
        if (!(Test-Path -LiteralPath $compiled -PathType Container)) {
            throw "Missing compiled classes for algo-$module. Run the Gradle classes tasks first."
        }
        $compiled
        $assets = Join-Path $project "algo-$module\build\resources\main"
        if (Test-Path -LiteralPath $assets -PathType Container) { $assets }
    }
    $cp = $roots -join ';'
} else {
    if (!$AppDir) { $AppDir = Join-Path $project 'dist\AlgoStudio' }
    $app = (Resolve-Path -LiteralPath $AppDir).Path
    $java = Join-Path $app 'runtime\bin\java.exe'
    $cpp = Join-Path $app 'cpp'
    $cp = (Get-ChildItem -LiteralPath "$app\app" -File -Filter '*.jar' | ForEach-Object { $_.FullName }) -join ';'
}

if (!(Test-Path -LiteralPath $java -PathType Leaf) -or
        !(Test-Path -LiteralPath "$cpp\bin\python.exe" -PathType Leaf)) {
    throw 'This audit requires the complete AlgoStudio runtime, including cpp\bin\python.exe.'
}
$cpp = (Resolve-Path -LiteralPath $cpp).Path
$directory = Join-Path $project ('build\python-audit-' + [Guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($directory)
$report = Join-Path $directory 'python-lab.tsv'
$flags = @('--add-modules=jdk.compiler,jdk.jdi','-Dfile.encoding=UTF-8','-Dstdout.encoding=UTF-8','-Dstderr.encoding=UTF-8')
& $java @flags -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -cp $cp -d $directory "$PSScriptRoot\PythonLabAudit.java"
if ($LASTEXITCODE -ne 0) { throw 'Could not compile the Python laboratory audit.' }

$arguments = @("$PSScriptRoot\line-events.py", $report, $modeName, $Lesson, [string]$Example)
if ($ChangedSince) { $arguments += $ChangedSince }
Write-Host "Report: $report"
& $java @flags -Xmx420m '-XX:ActiveProcessorCount=2' "-Dalgostudio.cpp.home=$cpp" -cp "$directory;$cp" cn.algostudio.debugger.PythonLabAudit @arguments
if ($LASTEXITCODE -ne 0 -or !(Test-Path -LiteralPath $report -PathType Leaf)) {
    throw "Python laboratory audit failed. Report: $report"
}
