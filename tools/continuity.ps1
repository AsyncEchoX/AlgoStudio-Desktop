[CmdletBinding()]
param([string]$AppDir,[switch]$LanguageSwitches)
$ErrorActionPreference='Stop'
$project=(Resolve-Path -LiteralPath (Split-Path -Parent $PSScriptRoot)).Path
if(!$AppDir) { $AppDir=Join-Path $project 'dist\AlgoStudio' }
$app=(Resolve-Path -LiteralPath $AppDir).Path
$java=Join-Path $app 'runtime\bin\java.exe'
$runner=Join-Path $app 'cpp\algostudio-lessons.exe'
$test=Join-Path $project ('build\continuity-'+[Guid]::NewGuid().ToString('N'))
if(!(Test-Path -LiteralPath $java) -or !(Test-Path -LiteralPath $runner)){ throw 'Select the unzipped application directory.' }
[void][IO.Directory]::CreateDirectory($test)
# Compile with the compiler actually shipped in the application image.
$cp=(Get-ChildItem -LiteralPath "$app\app" -File -Filter '*.jar' | ForEach-Object { $_.FullName }) -join ';'
$flags=@('--add-modules=javafx.controls,jdk.compiler,jdk.jdi,jdk.jdwp.agent','-Dfile.encoding=UTF-8','-Dstdout.encoding=UTF-8','-Dstderr.encoding=UTF-8')
& $java @flags -m jdk.compiler/com.sun.tools.javac.Main --add-modules javafx.controls,jdk.jdi -encoding UTF-8 -cp $cp -d $test "$PSScriptRoot\ContinuityAudit.java"
if($LASTEXITCODE -ne 0){throw 'Could not compile the playback test with the bundled compiler.'}
$arguments=@("$test\continuity.tsv")
$expected=15
if ($LanguageSwitches) {
    $arguments=@("$test\language-switches.tsv",'--switches')
    $expected=337
}
& $java @flags -Xmx840m "-XX:ActiveProcessorCount=4" "-Dprism.order=sw" "-Dalgostudio.cpp.home=$app\cpp" "-Dalgostudio.cpp.runner=$runner" -cp "$test;$cp" cn.algostudio.desktop.ContinuityAudit @arguments
if($LASTEXITCODE -ne 0){throw 'Playback test failed.'}
$rows=Get-Content -Encoding UTF8 -LiteralPath $arguments[0]
if($rows.Count -ne $expected){throw 'Missing playback rows.'}
Write-Host "Playback checks passed. Report: $($arguments[0])"
