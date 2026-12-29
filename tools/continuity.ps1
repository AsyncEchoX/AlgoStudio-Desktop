[CmdletBinding()]
param(
    [string]$AppDir,
    [ValidateSet('JAVA','CPP','PYTHON')][string]$AuditLanguage,
    [switch]$LanguageSwitches,
    [switch]$CodeTop,
    [string]$Ranks,
    [string]$LessonIds,
    [switch]$RankSearch,
    [switch]$SpeedChanges,
    [switch]$SystemGraphics,
    [switch]$OtherCourses,
    [switch]$LiveSwitches,
    [switch]$SampleSteps,
    [switch]$Slides,
    [switch]$RapidSteps,
    [switch]$StudySpeed,
    [switch]$Groups,
    [switch]$Listings
)
$modes=@($LanguageSwitches,$CodeTop,$OtherCourses,$RankSearch,$SpeedChanges,$LiveSwitches,$SampleSteps,$Slides,$RapidSteps,$StudySpeed,$Groups,$Listings)
if (@($modes | Where-Object { $_.IsPresent }).Count -gt 1) { throw 'Choose one audit mode.' }
$ErrorActionPreference='Stop'
$project=(Resolve-Path -LiteralPath (Split-Path -Parent $PSScriptRoot)).Path
if(!$AppDir) { $AppDir=Join-Path $project 'dist\AlgoStudio' }
$selection=@{}
$included=@()
if ($PSBoundParameters.ContainsKey('LessonIds')) {
    if (!$CodeTop -or $PSBoundParameters.ContainsKey('Ranks')) { throw 'Use -LessonIds with -CodeTop without -Ranks.' }
    $LessonIds=(Resolve-Path -LiteralPath $LessonIds -ErrorAction Stop).Path
    $included=@(Get-Content -LiteralPath $LessonIds -Encoding UTF8)
    if (!$included.Count -or @($included | Where-Object { $_ -cnotmatch '^[a-z0-9-]+$' }).Count -or
        @($included | Sort-Object -Unique).Count -ne $included.Count) { throw 'Expected one distinct lesson ID per line.' }
}
if ($PSBoundParameters.ContainsKey('Ranks')) {
    if (!$CodeTop) { throw 'Use -Ranks only with -CodeTop.' }
    foreach ($interval in $Ranks.Split(',')) {
        if ($interval -notmatch '^([1-9][0-9]{0,2})(?:-([1-9][0-9]{0,2}))?$') { throw 'Example: -Ranks "1,200-205,500"' }
        $first=[int]$Matches[1]
        $last=if ($Matches[2]) { [int]$Matches[2] } else { $first }
        if ($first -gt $last -or $last -gt 500) { throw 'Choose ascending ranks between 1 and 500.' }
        foreach ($rank in $first..$last) { $selection[$rank]=$true }
    }
}
$app=(Resolve-Path -LiteralPath $AppDir).Path
$java=Join-Path $app 'runtime\bin\java.exe'
$runner=Join-Path $app 'cpp\algostudio-lessons.exe'
$test=Join-Path $project ('build\continuity-'+[Guid]::NewGuid().ToString('N'))
if(!(Test-Path -LiteralPath $java) -or !(Test-Path -LiteralPath $runner)){ throw 'Select the unzipped application directory.' }
[void][IO.Directory]::CreateDirectory($test)
# Compile with the compiler actually shipped in the application image.
$cp=(Get-ChildItem -LiteralPath "$app\app" -File -Filter '*.jar' | ForEach-Object { $_.FullName }) -join ';'
$flags=@('--add-modules=javafx.controls,jdk.compiler,jdk.jdi,jdk.jdwp.agent','-Dfile.encoding=UTF-8','-Dstdout.encoding=UTF-8','-Dstderr.encoding=UTF-8')
$audit=if ($RankSearch) { 'RankUiAudit' }
    elseif ($Slides) { 'SlideAudit' }
    elseif ($RapidSteps) { 'RapidStepAudit' }
    elseif ($Groups) { 'GroupAudit' }
    else { 'ContinuityAudit' }
$entry="cn.algostudio.desktop.$audit"
& $java @flags -m jdk.compiler/com.sun.tools.javac.Main --add-modules javafx.controls,jdk.jdi -encoding UTF-8 -cp $cp -d $test "$PSScriptRoot\$audit.java"
if($LASTEXITCODE -ne 0){throw 'Could not compile the UI test with the bundled compiler.'}
$arguments=@("$test\continuity.tsv")
$expected=25
if ($RankSearch) {
    $arguments=@("$test\rank-ui.tsv")
    $expected=4501
} elseif ($SpeedChanges) {
    $arguments=@("$test\speed-changes.tsv",'--speed-changes')
    $expected=37
} elseif ($Slides) {
    $arguments=@("$test\execution-slides.tsv")
    $expected=199
} elseif ($RapidSteps) {
    $entry="cn.algostudio.debugger.$audit"
    $scale=if ($SystemGraphics) { '1.25' } else { '1.5' }
    $flags+="-Dglass.win.uiScale=$scale"
    $arguments=@("$test\rapid-steps.tsv")
    $expected=10
} elseif ($StudySpeed) {
    $arguments=@("$test\study-speed.tsv",'--study-speed')
    $expected=1690
} elseif ($Groups) {
    $arguments=@("$test\sidebar-groups.tsv")
    $expected=28
} elseif ($Listings) {
    $arguments=@("$test\listings.tsv",'--listings')
    $expected=361
} elseif ($SampleSteps) {
    $arguments=@("$test\sample-steps.tsv",'--sample-steps')
    $expected=19816
} elseif ($LiveSwitches) {
    $arguments=@("$test\live-switches.tsv",'--live-switches')
    $expected=73
} elseif ($LanguageSwitches) {
    $arguments=@("$test\language-switches.tsv",'--switches')
    $expected=6889
} elseif ($CodeTop) {
    $arguments=@("$test\codetop-playback.tsv",'--codetop')
    $expected=3325
    if ($included.Count) {
        $flags+="-Dalgostudio.audit.ids=$LessonIds"
        $expected=1+3*$included.Count
    }
    if ($selection.Count) {
        $flags+="-Dalgostudio.audit.ranks=$(($selection.Keys | Sort-Object) -join ',')"
        $solutions=Get-Content -Encoding UTF8 -LiteralPath "$project/algo-library/src/main/resources/solutions.tsv"
        $count=@($solutions | Where-Object { $selection.ContainsKey([int]($_.Split([char]9)[0])) }).Count
        if ($count -lt 2*$selection.Count) { throw 'Missing ranked methods.' }
        $expected=1+3*$count
    }
} elseif ($OtherCourses) {
    $arguments=@("$test\other-playback.tsv",'--other-courses')
    $expected=121
}
# The three long replays can also be run once per language with isolated profiles.
if ($AuditLanguage) {
    if (!($CodeTop -or $OtherCourses -or $SampleSteps)) { throw 'Use -AuditLanguage with -CodeTop, -OtherCourses or -SampleSteps.' }
    $flags+="-Dalgostudio.audit.language=$($AuditLanguage.ToUpperInvariant())"
    $expected=[int](($expected-1)/3)+1
}
# Use a reproducible renderer by default. The optional desktop run lets JavaFX
# pick the local graphics pipeline, as it does when started from the shortcut.
$graphics=if ($SystemGraphics) { '-Dprism.verbose=true' } else { '-Dprism.order=sw' }
& $java @flags -Xmx840m "-XX:ActiveProcessorCount=4" $graphics "-Dalgostudio.cpp.home=$app\cpp" "-Dalgostudio.cpp.runner=$runner" -cp "$test;$cp" $entry @arguments
if($LASTEXITCODE -ne 0){throw 'UI test failed.'}
$rows=Get-Content -Encoding UTF8 -LiteralPath $arguments[0]
if($rows.Count -ne $expected){throw 'Missing UI test results.'}
if ($RankSearch) {
    $extra=Get-Content -Encoding UTF8 -LiteralPath "$test\extra-rank-ui.tsv"
    if ($extra.Count -ne 361) { throw 'Missing extended CodeTop checks.' }
    Write-Host "Rank and search checks passed. Report: $($arguments[0])"
}
else { Write-Host "Playback checks passed. Report: $($arguments[0])" }
