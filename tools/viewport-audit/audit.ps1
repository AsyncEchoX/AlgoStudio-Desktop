[CmdletBinding()]
param(
    [string]$AppDir,
    [ValidateSet('All','Focused','Languages','Java','Cpp','Python')]
    [string]$Mode='All'
)
$ErrorActionPreference='Stop'
$project=(Resolve-Path -LiteralPath "$PSScriptRoot\..\..").Path
if (!$AppDir) { $AppDir=Join-Path $project 'dist\AlgoStudio' }
$app=(Resolve-Path -LiteralPath $AppDir).Path
$java=Join-Path $app 'runtime\bin\java.exe'
if (!(Test-Path -LiteralPath $java -PathType Leaf)) { throw 'Select the unzipped application directory.' }
$cp=(Get-ChildItem -LiteralPath "$app\app" -File -Filter '*.jar' | ForEach-Object { $_.FullName }) -join ';'
$test=Join-Path $project ('build\viewport-audit-'+[Guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($test)
Write-Host "Viewport reports in $test"

$flags=@('--add-modules=javafx.controls,jdk.compiler,jdk.jdi','-Dfile.encoding=UTF-8','-Dstdout.encoding=UTF-8','-Dstderr.encoding=UTF-8')
$files=@("$PSScriptRoot\ViewportAudit.java")
if ($Mode -ne 'Focused') { $files+="$PSScriptRoot\LanguageSweep.java" }
& $java @flags -m jdk.compiler/com.sun.tools.javac.Main --add-modules javafx.controls,jdk.jdi -encoding UTF-8 -cp $cp -d $test @files
if ($LASTEXITCODE -ne 0) { throw 'Could not compile the viewport audit with the bundled compiler.' }

$vm=@('-Xmx640m','-XX:ActiveProcessorCount=2','-Dprism.order=sw','-cp',"$test;$cp")
if ($Mode -in @('All','Focused')) {
    & $java @flags @vm cn.algostudio.audit.ViewportAudit "$test\focused.tsv"
    if ($LASTEXITCODE -ne 0) { throw 'Focused first-layout checks failed.' }
}
foreach ($language in @('JAVA','CPP','PYTHON')) {
    if ($Mode -in @('All','Languages',$language)) {
        $output=Join-Path $test ($language.ToLowerInvariant()+'.tsv')
        & $java @flags @vm cn.algostudio.audit.LanguageSweep $output $language
        if ($LASTEXITCODE -ne 0) { throw "$language viewport checks failed." }
    }
}
Write-Host "Viewport checks passed. Reports in $test"
