. "$PSScriptRoot\java21.ps1"
. "$PSScriptRoot\cpp.ps1"
Initialize-AlgoToolchain -ProjectRoot (Split-Path -Parent $PSScriptRoot)
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
$compilerAlias=Enter-AlgoCompilerPath
try {
    & .\gradlew.bat :algo-desktop:run --console plain
    $code=$LASTEXITCODE
} finally { Exit-AlgoCompilerPath $compilerAlias }
exit $code
