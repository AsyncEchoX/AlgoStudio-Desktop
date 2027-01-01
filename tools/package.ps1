[CmdletBinding()]
param([switch]$SkipTests,[switch]$SkipZip,[switch]$Offline,[string]$BuildKit)
$ErrorActionPreference = 'Stop'
. "$PSScriptRoot\java21.ps1"
$root = (Resolve-Path -LiteralPath (Split-Path -Parent $PSScriptRoot)).Path
Set-Location -LiteralPath $root

function Assert-SuccessfulExit([string]$StepName) {
    if ($LASTEXITCODE -ne 0) { throw "$StepName failed with exit code $LASTEXITCODE." }
}
function Clear-GeneratedDirectory([string]$LocalPath) {
    if ($LocalPath -notin @('build\pack-input','build\runtime','dist\AlgoStudio','build\jmods')) { throw "Unexpected build path." }
    $full = [IO.Path]::GetFullPath((Join-Path $root $LocalPath))
    if (!$full.StartsWith($root + '\',[StringComparison]::OrdinalIgnoreCase)) { throw "Outside project." }
    if (Test-Path -LiteralPath $full) {
        $resolved = (Resolve-Path -LiteralPath $full).Path
        if ($resolved -ne $full) { throw "Resolved build path unexpected." }
        foreach ($folder in @($full,(Split-Path -Parent $full))) {
            if ((Get-Item -LiteralPath $folder -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "Refusing to clean a linked folder." }
        }
        Remove-Item -LiteralPath $full -Recurse -Force
    }
}
if ($BuildKit) {
    $Offline=$true
    . "$PSScriptRoot\buildkit.ps1"
    $local=Initialize-BuildKit -ProjectRoot $root -Kit $BuildKit
}
. "$PSScriptRoot\cpp.ps1"
Initialize-AlgoToolchain -ProjectRoot $root -Offline:$Offline
$tasks=@(':algo-desktop:stage',':algo-library:compileNative','-PwithCpp=true','--console','plain')
if (!$SkipTests) {
    $tasks+=@('test',':algo-library:courseRelease',':algo-tests:auditRenderer',':algo-tests:auditScale125',':algo-tests:auditScale150','-Pcapture=true','--rerun-tasks','--no-parallel')
}
if ($Offline) { $tasks+='--offline' }
$compilerAlias=Enter-AlgoCompilerPath
try {
    if ($BuildKit) {
        & "$env:JAVA_HOME\bin\java.exe" "-Dfile.encoding=UTF-8" -cp "$local\gradle\wrapper\gradle-wrapper.jar" org.gradle.wrapper.GradleWrapperMain -p $root "-PalgoMaven=$local\maven" --no-daemon @tasks
    } else {
        & .\gradlew.bat --no-daemon @tasks
    }
    Assert-SuccessfulExit 'Gradle'
} finally { Exit-AlgoCompilerPath $compilerAlias }
if (!$SkipTests) {
    [void](New-Item -ItemType Directory -Path "$root\dist" -Force)
    [void](New-Item -ItemType Directory -Path "$root\docs\reports" -Force)
    . "$PSScriptRoot\test-summary.ps1"
    Write-TestSummary -ProjectRoot $root -Target "$root\docs\reports\tests.tsv"
    Copy-Item -LiteralPath 'algo-library\build\release\ALGORITHM_COVERAGE.md' -Destination $root -Force
    Copy-Item -LiteralPath 'algo-library\build\release\AlgoStudio-Exercises.zip' -Destination "$root\dist" -Force
    Copy-Item -LiteralPath 'algo-library\build\reports\cpp-parity\results.tsv' -Destination "$root\docs\reports\cpp-parity.tsv" -Force
    Copy-Item -LiteralPath 'algo-library\build\reports\python-parity\results.tsv' -Destination "$root\docs\reports\python-parity.tsv" -Force
    Copy-Item -LiteralPath 'algo-tests\build\reports\renderer-audit.txt' -Destination "$root\docs\reports" -Force
    foreach($pct in @(125,150)) {
        Copy-Item -LiteralPath "$root\build\screens\scale-$pct\scale.txt" -Destination "$root\docs\reports\scale-$pct.txt" -Force
    }
    foreach($name in @('pulses.txt','cpp-pulses.txt','python-pulses.txt')) {
        Copy-Item -LiteralPath "$root\build\screens\$name" -Destination "$root\docs\reports" -Force
    }
}

$fx='21.0.8'
$zip=Join-Path $root "build\javafx-jmods-$fx.zip"
$fxHash='A19E964C14AD011D58726F00D8C810BA3D9DA5DC369EA3E1B2F71E617302DA0E'
$jdkModules=Join-Path $env:JAVA_HOME 'jmods'
if (!(Test-Path -LiteralPath $zip)) {
    if ($Offline) { throw "Missing cached JavaFX jmods: $zip" }
    & curl.exe -fL --retry 3 --max-time 480 "https://download2.gluonhq.com/openjfx/$fx/openjfx-$($fx)_windows-x64_bin-jmods.zip" -o "$zip.part"
    Assert-SuccessfulExit 'JavaFX download'
    if ((Get-AlgoFileDigest "$zip.part") -ne $fxHash) { throw 'JavaFX SHA-256 mismatch' }
    Move-Item -LiteralPath "$zip.part" -Destination $zip
}
if ((Get-AlgoFileDigest $zip) -ne $fxHash) { throw 'Invalid JavaFX jmod archive.' }
Clear-GeneratedDirectory 'build\jmods'
$modules=(New-Item -ItemType Directory -Path (Join-Path $root 'build\jmods') -Force).FullName
& tar.exe -xf $zip -C $modules
Assert-SuccessfulExit 'JavaFX extraction'
$fxModules=Join-Path $modules "javafx-jmods-$fx"
$rt=Join-Path $root 'build\runtime'
Clear-GeneratedDirectory 'build\runtime'
$includes='java.base,java.desktop,java.logging,java.sql,java.naming,java.management,java.xml,java.net.http,java.instrument,java.scripting,java.prefs,java.compiler,jdk.compiler,jdk.jdi,jdk.jdwp.agent,jdk.attach,jdk.charsets,jdk.crypto.ec,jdk.unsupported,jdk.unsupported.desktop,jdk.localedata,jdk.zipfs,jdk.management,javafx.controls'
& "$env:JAVA_HOME\bin\jlink.exe" --module-path "$jdkModules;$fxModules" --add-modules $includes --strip-debug --no-header-files --no-man-pages --compress=zip-6 --output $rt
Assert-SuccessfulExit 'jlink'
foreach ($binary in @('java.exe','jdwp.dll','dt_socket.dll','javafx\glass.dll','javafx\prism_sw.dll')) {
    if (!(Test-Path -LiteralPath (Join-Path $rt "bin\$binary"))) { throw "Incomplete runtime: $binary" }
}
$inputFolder=Join-Path $root 'build\pack-input'
Clear-GeneratedDirectory 'build\pack-input'
[void](New-Item -ItemType Directory -Path $inputFolder -Force)
Get-ChildItem -LiteralPath "$root\algo-desktop\build\stage" -File -Filter '*.jar' |
    Where-Object { $_.Name -notlike 'javafx-*' } | Copy-Item -Destination $inputFolder
$dest=Join-Path $root 'dist'
[void](New-Item -ItemType Directory -Path $dest -Force)
Clear-GeneratedDirectory 'dist\AlgoStudio'
$mainJars=@(Get-ChildItem -LiteralPath $inputFolder -File -Filter 'algo-desktop-*.jar')
if ($mainJars.Count -ne 1 -or $mainJars[0].Name -notmatch '^algo-desktop-(\d+\.\d+\.\d+)\.jar$') {
    throw 'Cannot determine the version of the desktop application.'
}
$version=$Matches[1]
$mainJar=$mainJars[0].Name
& "$env:JAVA_HOME\bin\jpackage.exe" --type app-image --input $inputFolder --name AlgoStudio --app-version $version --vendor AlgoStudio --main-jar $mainJar --main-class cn.algostudio.desktop.Launcher --dest $dest --icon "$root\tools\AlgoStudio.ico" --runtime-image $rt --java-options '--add-modules=javafx.controls,jdk.jdi,jdk.compiler,jdk.jdwp.agent' --java-options '-Dfile.encoding=UTF-8' --java-options '-Xmx1024m'
Assert-SuccessfulExit 'jpackage'
$app=Join-Path $dest 'AlgoStudio'
$cpp=Join-Path $app 'cpp'
$verifyBin=Join-Path $root 'algo-library\build\cpp\algostudio-lessons.exe'
if(!(Test-Path -LiteralPath $verifyBin)){throw 'Native course executable is missing.'}
Write-Host 'Staging self-contained GNU C++ compiler, debugger and runtime libraries...'
# The Python standard-library tests include test-only TLS private keys.
# GDB needs Python itself, but does not require the upstream test suite.
$pythonTests=@(Get-ChildItem -LiteralPath (Join-Path $env:ALGOSTUDIO_CPP_HOME 'lib') -Directory |
    Where-Object { $_.Name -match '^python\d+\.\d+$' } |
    ForEach-Object { Join-Path $_.FullName 'test' })
& robocopy.exe $env:ALGOSTUDIO_CPP_HOME $cpp /E /XJ /R:2 /W:1 /MT:8 /NFL /NDL /NP /NJH /NJS /XD __pycache__ @pythonTests /XF '*.pyc'
if($LASTEXITCODE -ge 8){throw "Toolchain copy failed with code $LASTEXITCODE."}
if (Test-Path -Path "$cpp\lib\python*\test") { throw 'Python test data must not be distributed.' }
Copy-Item -LiteralPath $verifyBin -Destination $cpp
Copy-Item -LiteralPath "$PSScriptRoot\cpp-toolchain.tsv" -Destination $cpp
Copy-Item -LiteralPath 'algo-debugger\DEBUGGER.md' -Destination $app
# Only include the reviewed public tables and figures. Keep source-only links
# usable in the installed guide without shipping a second copy of the source tree.
$sourceUrl="https://github.com/AsyncEchoX/AlgoStudio-Desktop/blob/v$version/"
$notes=Join-Path $app 'docs\nowcoder'
[void][IO.Directory]::CreateDirectory($notes)
foreach ($name in 'new38.png','ttl.png','sql-err.png','company.png','nowcoder-3000.xlsx',
                   'live.tsv','frequency.tsv','search.tsv','screening.tsv','queries.tsv','company-pages.tsv') {
    Copy-Item -LiteralPath (Join-Path $root "docs\nowcoder\$name") -Destination $notes
}
Copy-Item -LiteralPath "$root\docs\codetop-20261229.tsv" -Destination "$app\docs"
foreach ($name in 'USER_GUIDE.md','KNOWN_ISSUES.md','THIRD_PARTY.md','docs\nowcoder\README.md','docs\nowcoder\handwritten.md') {
    $text=[IO.File]::ReadAllText((Join-Path $root $name))
    if ($name -like 'docs\nowcoder\*') {
        $text=$text -creplace '\]\(\.\./\.\./(?=README\.md|algo-desktop/|algo-tests/|tools/)',"]($sourceUrl"
    } else {
        $text=$text -creplace '\]\((?=README\.md#|docs/CODETOP\.md#)',"]($sourceUrl"
    }
    [IO.File]::WriteAllText((Join-Path $app $name),$text,[Text.UTF8Encoding]::new($false))
}
# Keep the local guide usable with networking disabled. Include only the images it references.
$guideImages=Join-Path $app 'docs\screenshots'
[void][IO.Directory]::CreateDirectory($guideImages)
foreach ($name in @('python-question.png','codetop-339.png','codetop-500.png')) {
    $picture=if($SkipTests) {Join-Path $root "docs\screenshots\$name"} else {Join-Path $root "build\screens\$name"}
    if (!(Test-Path -LiteralPath $picture -PathType Leaf)) { throw "Missing guide image: $name" }
    Copy-Item -LiteralPath $picture -Destination $guideImages
}
Copy-Item -LiteralPath 'algo-desktop\src\main\resources\fonts\OFL.txt' -Destination "$app\JetBrainsMono-OFL.txt"
Copy-Item -LiteralPath "$PSScriptRoot\portable.cmd" -Destination "$app\launch.cmd"
if(Test-Path -LiteralPath "$root\licenses"){Copy-Item -LiteralPath "$root\licenses" -Destination $app -Recurse}
if(!(Test-Path -LiteralPath "$app\AlgoStudio.exe")){throw 'Application image is missing.'}
& "$PSScriptRoot\verify.ps1" -AppDir $app
if(!$SkipZip) {
    & tar.exe -a -cf "$dest\AlgoStudio-Windows-x64.zip" -C $dest AlgoStudio
    Assert-SuccessfulExit 'ZIP creation'
    $digest=(Get-AlgoFileDigest "$dest\AlgoStudio-Windows-x64.zip").ToLowerInvariant()
    [IO.File]::WriteAllText("$dest\AlgoStudio-Windows-x64.zip.sha256",($digest+'  AlgoStudio-Windows-x64.zip'+[Environment]::NewLine))
    & "$PSScriptRoot\installer\build.ps1" -Zip "$dest\AlgoStudio-Windows-x64.zip" -Version $version
}
Write-Host "Windows application ready: $app\AlgoStudio.exe"
