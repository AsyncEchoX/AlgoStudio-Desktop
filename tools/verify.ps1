[CmdletBinding()]
param([string]$AppDir,[string]$OutputDir)
$ErrorActionPreference='Stop'
$root = (Resolve-Path -LiteralPath (Split-Path -Parent $PSScriptRoot)).Path
if (!$AppDir) { $AppDir=Join-Path $root 'dist\AlgoStudio' }
if (!$OutputDir) { $OutputDir=Join-Path $root ('build\check-'+[Guid]::NewGuid().ToString('N')) }
$AppDir=(Resolve-Path -LiteralPath $AppDir).Path
$runtime=Join-Path $AppDir 'runtime\bin\java.exe'
$exe=Join-Path $AppDir 'AlgoStudio.exe'
if (!(Test-Path -LiteralPath $runtime) -or !(Test-Path -LiteralPath $exe)) { throw 'Cannot find the application image.' }
if (Test-Path -LiteralPath $OutputDir) { throw 'Choose a new empty location for this test run.' }
$OutputDir=[IO.Path]::GetFullPath($OutputDir)
[void](New-Item -ItemType Directory -Path (Split-Path -Parent $OutputDir) -Force)
Write-Host "Self-test output: $OutputDir"
$oldPath=$env:Path
$oldHome=$env:JAVA_HOME
$oldCp=$env:CLASSPATH
$oldCpp=$env:ALGOSTUDIO_CPP_HOME
$oldRunner=$env:ALGOSTUDIO_CPP_RUNNER
try {
    $env:Path="$env:SystemRoot\System32;$env:SystemRoot"
    $env:JAVA_HOME=$null
    $env:CLASSPATH=$null
    $env:ALGOSTUDIO_CPP_HOME=$null
    $env:ALGOSTUDIO_CPP_RUNNER=$null
    $p=Start-Process -FilePath $exe -WorkingDirectory $AppDir -ArgumentList @('--self-test',('"' + $OutputDir + '"')) -WindowStyle Hidden -PassThru
    # The offline check starts each C++ and Python example in a separate process.
    if (!$p.WaitForExit(5400000)) {
        if (!$p.HasExited) { $p.Kill() }
        throw 'Image check exceeded 5400 seconds.'
    }
    if(Test-Path -LiteralPath "$OutputDir\check.log"){Get-Content -LiteralPath "$OutputDir\check.log" -Encoding UTF8}
    if(Test-Path -LiteralPath "$OutputDir\failed.txt"){Get-Content -LiteralPath "$OutputDir\failed.txt" -Encoding UTF8}
    if ($p.ExitCode -ne 0 -or !(Test-Path -LiteralPath "$OutputDir\passed.txt")) { throw "Portable check failed, code $($p.ExitCode)" }
} finally {
    $env:Path=$oldPath
    $env:JAVA_HOME=$oldHome
    $env:CLASSPATH=$oldCp
    $env:ALGOSTUDIO_CPP_HOME=$oldCpp
    $env:ALGOSTUDIO_CPP_RUNNER=$oldRunner
}
Write-Host 'Packaged runtime and application check passed.'
