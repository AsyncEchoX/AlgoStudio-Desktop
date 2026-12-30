[CmdletBinding()]
param(
    [string]$AppDir,
    [ValidateSet('JAVA','CPP','PYTHON')][string]$AuditLanguage,
    [switch]$LanguageSwitches,
    [switch]$CodeTop,
    [string]$Ranks,
    [string]$LessonIds,
    [switch]$RepeatGaps,
    [string]$RepeatFrom,
    [switch]$RankSearch,
    [switch]$RankScopes,
    [switch]$Interview,
    [switch]$InterviewMotion,
    [switch]$SqlPractice,
    [switch]$SqlJudge,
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
$modes=@($LanguageSwitches,$CodeTop,$OtherCourses,$RankSearch,$RankScopes,$Interview,$InterviewMotion,$SqlPractice,$SqlJudge,$SpeedChanges,$LiveSwitches,$SampleSteps,$Slides,$RapidSteps,$StudySpeed,$Groups,$Listings)
if (@($modes | Where-Object { $_.IsPresent }).Count -gt 1) { throw 'Choose one audit mode.' }
$ErrorActionPreference='Stop'
if ($RepeatGaps -and !($CodeTop -or $OtherCourses)) { throw 'Use -RepeatGaps with a full playback mode.' }
if ($RepeatFrom) {
    if (@($modes | Where-Object { $_.IsPresent }).Count -or $AuditLanguage) { throw 'Use -RepeatFrom by itself.' }
    $RepeatFrom=(Resolve-Path -LiteralPath $RepeatFrom).Path
}
$project=(Resolve-Path -LiteralPath (Split-Path -Parent $PSScriptRoot)).Path
if(!$AppDir) { $AppDir=Join-Path $project 'dist\AlgoStudio' }
$resources=Join-Path $project 'algo-library/src/main/resources'
$solutions=Get-Content -Encoding UTF8 -LiteralPath "$resources/solutions.tsv"
$rankCount=[int]($solutions[-1].Split([char]9)[0])
$extraCount=@(Get-Content -Encoding UTF8 -LiteralPath "$resources/codetop-extra.tsv").Count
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
        if ($interval -notmatch '^([1-9][0-9]{0,3})(?:-([1-9][0-9]{0,3}))?$') { throw 'Example: -Ranks "1,200-205,500"' }
        $first=[int]$Matches[1]
        $last=if ($Matches[2]) { [int]$Matches[2] } else { $first }
        if ($first -gt $last -or $last -gt $rankCount) { throw "Choose ascending ranks between 1 and $rankCount." }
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
$audit=if ($RankSearch -or $RankScopes) { 'RankUiAudit' }
    elseif ($Interview) { 'InterviewUiAudit' }
    elseif ($InterviewMotion) { 'InterviewMotionAudit' }
    elseif ($SqlPractice) { 'SqlPracticeAudit' }
    elseif ($SqlJudge) { 'SqlJudgeAudit' }
    elseif ($Slides) { 'SlideAudit' }
    elseif ($RapidSteps) { 'RapidStepAudit' }
    elseif ($Groups) { 'GroupAudit' }
    else { 'ContinuityAudit' }
$entry="cn.algostudio.desktop.$audit"
& $java @flags -m jdk.compiler/com.sun.tools.javac.Main --add-modules javafx.controls,jdk.jdi -encoding UTF-8 -cp $cp -d $test "$PSScriptRoot\$audit.java"
if($LASTEXITCODE -ne 0){throw 'Could not compile the UI test with the bundled compiler.'}
$arguments=@("$test\continuity.tsv")
$expected=25
if ($RepeatFrom) {
    $arguments=@("$test\repeated-playback.tsv",'--repeat-gaps',$RepeatFrom)
    $expected=1+@(Import-Csv -LiteralPath $RepeatFrom -Encoding UTF8 -Delimiter "`t" | Where-Object { [int]$_.gaps_gt50_ms -gt 0 }).Count
} elseif ($Interview) {
    $arguments=@("$test\interview.tsv")
    $expected=70
} elseif ($InterviewMotion) {
    $arguments=@("$test\interview-motion.tsv")
    $expected=13
} elseif ($SqlPractice) {
    $arguments=@("$test\sql-practice.tsv")
    $expected=27
} elseif ($SqlJudge) {
    $arguments=@("$test\sql-judge.tsv")
    $expected=53
} elseif ($RankScopes) {
    $arguments=@("$test\rank-scopes.tsv",'--scopes-only')
    $expected=1+4*4
} elseif ($RankSearch) {
    $arguments=@("$test\rank-ui.tsv")
    $expected=1+9*$rankCount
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
    $samples=(Select-String -Path "$resources/lessons/*.algo" -Pattern '^case=' -Encoding UTF8 | Measure-Object).Count
    $expected=1+3*$samples
} elseif ($LiveSwitches) {
    $arguments=@("$test\live-switches.tsv",'--live-switches')
    $expected=73
} elseif ($LanguageSwitches) {
    $arguments=@("$test\language-switches.tsv",'--switches')
    $expected=1+6*($solutions.Count+$extraCount)
} elseif ($CodeTop) {
    $arguments=@("$test\codetop-playback.tsv",'--codetop')
    $expected=1+3*$solutions.Count
    if ($included.Count) {
        $flags+="-Dalgostudio.audit.ids=$LessonIds"
        $expected=1+3*$included.Count
    }
    if ($selection.Count) {
        $flags+="-Dalgostudio.audit.ranks=$(($selection.Keys | Sort-Object) -join ',')"
        $count=@($solutions | Where-Object { $selection.ContainsKey([int]($_.Split([char]9)[0])) }).Count
        if ($count -lt 2*$selection.Count) { throw 'Missing ranked methods.' }
        $expected=1+3*$count
    }
} elseif ($OtherCourses) {
    $arguments=@("$test\other-playback.tsv",'--other-courses')
    $expected=1+3*$extraCount
}
# The three long replays can also be run once per language with isolated profiles.
if ($AuditLanguage) {
    if (!($CodeTop -or $OtherCourses -or $SampleSteps)) { throw 'Use -AuditLanguage with -CodeTop, -OtherCourses or -SampleSteps.' }
    $flags+="-Dalgostudio.audit.language=$($AuditLanguage.ToUpperInvariant())"
    $expected=[int](($expected-1)/3)+1
}
if ($RepeatGaps) { $flags+='-Dalgostudio.audit.repeatGaps=true' }
if ($SqlJudge) {
    & $java @flags -Xmx360m "-XX:ActiveProcessorCount=2" "-Dalgostudio.cpp.home=$app\cpp" -cp "$test;$cp" $entry @arguments
    if ($LASTEXITCODE -ne 0 -or @(Get-Content -LiteralPath $arguments[0] -Encoding UTF8).Count -ne $expected) { throw 'SQL judge audit failed.' }
    Write-Host "SQL judge checks passed. Report: $($arguments[0])"
    return
}
# Use a reproducible renderer by default. The optional desktop run lets JavaFX
# pick the local graphics pipeline, as it does when started from the shortcut.
$flags+='-Dprism.verbose=true'
if (!$SystemGraphics) { $flags+='-Dprism.order=sw' }
# Prism also logs failed attempts. Only its successful initialization line identifies the renderer.
$initialized=[System.Collections.Generic.List[string]]::new()
& $java @flags -Xmx840m "-XX:ActiveProcessorCount=4" "-Dalgostudio.cpp.home=$app\cpp" "-Dalgostudio.cpp.runner=$runner" -cp "$test;$cp" $entry @arguments |
    ForEach-Object {
        if ($_ -cmatch '^Initialized prism pipeline: (com\.sun\.prism\.[A-Za-z0-9]+\.[A-Za-z0-9]+Pipeline)$') {
            $initialized.Add($Matches[1])
        }
        Write-Host $_
    }
if($LASTEXITCODE -ne 0){throw 'UI test failed.'}
if ($initialized.Count -ne 1) { throw 'Missing or ambiguous Prism initialization.' }
$setting=if ($SystemGraphics) { 'system' } else { 'software' }
if (!$SystemGraphics -and $initialized[0] -cne 'com.sun.prism.sw.SWPipeline') { throw 'Expected software rendering.' }
$report=[IO.Path]::GetFileNameWithoutExtension($arguments[0])
@("report`tsetting`tpipeline", "$report`t$setting`t$($initialized[0])") |
    Set-Content -LiteralPath "$test\graphics.tsv" -Encoding utf8
$rows=Get-Content -Encoding UTF8 -LiteralPath $arguments[0]
if($rows.Count -ne $expected){throw 'Missing UI test results.'}
if ($RepeatGaps -or $RepeatFrom) {
    $primary=if ($RepeatFrom) { $RepeatFrom } else { $arguments[0] }
    $options=@()
    if ($RepeatFrom) { $options+='--historical' }
    python -X utf8 -B "$PSScriptRoot\verify-replays.py" $primary "$test\repeated-playback.tsv" --confirm "$test\wrap-verification.tsv" @options
    if ($LASTEXITCODE -ne 0) { throw 'Invalid playback repeat evidence.' }
}
if ($RankSearch) {
    $extra=Get-Content -Encoding UTF8 -LiteralPath "$test\extra-rank-ui.tsv"
    if ($extra.Count -ne (1+9*$extraCount)) { throw 'Missing extended CodeTop checks.' }
    Write-Host "Rank and search checks passed. Report: $($arguments[0])"
}
elseif ($RankScopes) { Write-Host "Rank scope and grouping checks passed. Report: $($arguments[0])" }
elseif ($Interview) { Write-Host "Interview walkthrough checks passed. Report: $($arguments[0])" }
elseif ($InterviewMotion) { Write-Host "Interview motion checks passed. Report: $($arguments[0])" }
elseif ($SqlPractice) { Write-Host "SQL practice checks passed. Report: $($arguments[0])" }
else { Write-Host "Playback checks passed. Report: $($arguments[0])" }
