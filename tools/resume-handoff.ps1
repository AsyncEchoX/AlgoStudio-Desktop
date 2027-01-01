[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateSet('exercises','python-lab','java','cpp','python','extra','upgrade','installer','native','teaching','rank',
        'samples-java','samples-cpp','samples-python','switches','system-switches','controls','system-controls',
        'lab-1','lab-2','lab-3','lab-4','lab-5','lab-6',
        'history-1','history-2','history-3','history-4','history-5','history-6','history-7','history-8','history-final',
        'play-java-1','play-java-2','play-java-3','play-java-4','play-java-5','play-java-6','play-java-7','play-java-8',
        'play-cpp-1','play-cpp-2','play-cpp-3','play-cpp-4','play-cpp-5','play-cpp-6','play-cpp-7','play-cpp-8',
        'play-python-1','play-python-2','play-python-3','play-python-4','play-python-5','play-python-6','play-python-7','play-python-8',
        'viewport','study','live','listings','prior-gaps','recheck-java','recheck-cpp','recheck-python')][string]$Mode,
    [string]$Ranks,
    [ValidateSet('1.3.0','1.3.1')][string]$PackageVersion='1.3.1'
)
# The caller supplies one verified CI artifact from this exact checkout.
$ErrorActionPreference='Stop'
$project=(Resolve-Path -LiteralPath (Split-Path -Parent $PSScriptRoot)).Path
Set-Location -LiteralPath $project
if (Test-Path -LiteralPath 'dist/AlgoStudio') { throw 'Use a clean workspace without a previous image.' }
$sha=@{}
foreach ($line in Get-Content -LiteralPath 'dist/SHA256SUMS.txt' -Encoding utf8) {
    if ($line -cnotmatch '^([a-f0-9]{64})  ([a-zA-Z0-9._-]+)$' -or $sha.ContainsKey($Matches[2])) {
        throw 'Invalid or duplicate SHA-256 entry.'
    }
    $sha[$Matches[2]]=$Matches[1]
}
$setupName="AlgoStudio-Setup-$PackageVersion-x64.exe"
foreach ($name in 'AlgoStudio-Windows-x64.zip','AlgoStudio-Exercises.zip',$setupName) {
    if ($sha.Count -ne 3 -or (Get-FileHash -Algorithm SHA256 -LiteralPath "dist/$name").Hash -ne $sha[$name]) {
        throw "Checksum mismatch for $name"
    }
}
function Expand-CheckedImage([string]$Archive,[string]$Destination) {
    & tar.exe -xf $Archive -C $Destination
    if ($LASTEXITCODE -ne 0) { throw 'Cannot extract the verified image.' }
}
if ($Mode -like 'history-*') {
    [void](New-Item -ItemType Directory -Path 'build' -Force)
    python -X utf8 -B tools/playback-history.py ($Mode.Substring(8)) dist 'build/earlier.tsv'
    if ($LASTEXITCODE -ne 0) { throw 'Cannot verify previous build or select historical reports.' }
}
Expand-CheckedImage 'dist/AlgoStudio-Windows-x64.zip' 'dist'
if ($Mode -like 'history-*') {
    & "$PSScriptRoot/continuity.ps1" -RepeatFrom 'build/earlier.tsv'
    return
}
$baseline='docs/reports/handoff'
$resources='algo-library/src/main/resources'
$methods=Get-Content -LiteralPath "$resources/solutions.tsv" -Encoding utf8
$first=501
$last=[int]($methods[-1].Split([char]9)[0])
if ($Mode -match '^play-(java|cpp|python)-([1-8])$') {
    # The delta interval is only for incremental jobs. Each full replay uses
    # contiguous ranks, so every method menu is visited in its usual order.
    $language=$Matches[1]
    $part=[int]$Matches[2]
    $first=1+[int][Math]::Floor(($part-1)*$last/8)
    $end=[int][Math]::Floor($part*$last/8)
    if ($first -gt $end) { throw 'Empty playback group.' }
    Write-Host "Whole catalogue $language part $part, ranks $first-$end of $last."
    & "$PSScriptRoot/continuity.ps1" -CodeTop -AuditLanguage $language -Ranks "$first-$end" -RepeatGaps
    return
}
if ($Ranks) {
    if ($Ranks -cnotmatch '^([1-9][0-9]{0,3})-([1-9][0-9]{0,3})$') { throw 'Invalid rank interval.' }
    $first=[int]$Matches[1]
    $end=[int]$Matches[2]
    if ($first -gt $end -or $end -gt $last) { throw "Choose ascending ranks between 1 and $last." }
    $last=$end
}
$added=@($methods | ForEach-Object {
    $fields=$_.Split([char]9)
    if ([int]$fields[0] -ge $first -and [int]$fields[0] -le $last) { $fields[1] }
})
if ($added.Count -lt 2*($last-$first+1)) { throw 'Missing methods in the selected interval.' }
[void](New-Item -ItemType Directory -Path 'build' -Force)
$added | Set-Content -LiteralPath 'build/selected.txt' -Encoding ascii
Write-Host "Scope: $Mode, ranks $first-$last, $($added.Count) methods."
switch ($Mode) {
    'exercises' {
        $scope=if ($Ranks) { @('--lesson-ids','build/selected.txt') } else { @('--reuse',"$baseline/exercise-checkpoint.tsv") }
        python -X utf8 -B -u tools/check-exercises.py --all-files --jobs 1 @scope
        if ($LASTEXITCODE -ne 0) { throw 'Failed standalone verification.' }
    }
    { $_ -like 'lab-*' } {
        # Use the immutable question index order, independent of the current rank interval.
        $index = [int]($Mode.Substring(4)) - 1
        $catalog = Get-Content -LiteralPath 'tools/installer/catalog.properties' -Raw | ConvertFrom-StringData
        $ids = @(Get-Content -LiteralPath "$resources/questions.tsv" -Encoding utf8 | ForEach-Object {
            $id = $_.Split([char]9)[0]
            if ($id -cnotmatch '^[a-z0-9][a-z0-9-]*$') { throw 'Invalid lesson identifier.' }
            $id
        })
        if ($ids.Count -ne [int]$catalog.lessons -or ($ids | Sort-Object -Unique).Count -ne $ids.Count) {
            throw 'Incomplete or duplicate question index.'
        }
        $part = @(for ($i=$index; $i -lt $ids.Count; $i+=6) { $ids[$i] })
        Write-Host "Full laboratory audit $Mode, $($part.Count) of $($ids.Count) lessons."
        & "$PSScriptRoot/python-audit/run.ps1" -Mode All -Lesson ($part -join ',')
    }
    'python-lab' {
        if ($Ranks) { & "$PSScriptRoot/python-audit/run.ps1" -Mode All -Lesson ($added -join ',') }
        else { & "$PSScriptRoot/python-audit/run.ps1" -Mode All -ChangedSince "$baseline/python-lab.tsv" }
    }
    { $_ -in 'java','cpp','python' } {
        if ($Ranks) { & "$PSScriptRoot/continuity.ps1" -CodeTop -AuditLanguage $Mode -Ranks $Ranks -RepeatGaps }
        elseif ($Mode -eq 'python') { & "$PSScriptRoot/continuity.ps1" -CodeTop -AuditLanguage PYTHON }
        else {
            $pending=@(Get-Content -LiteralPath "$baseline/$Mode-pending.txt" -Encoding utf8) + $added
            $pending | Set-Content -LiteralPath 'build/pending.txt' -Encoding ascii
            & "$PSScriptRoot/continuity.ps1" -CodeTop -AuditLanguage $Mode -LessonIds 'build/pending.txt'
        }
    }
    { $_ -like 'samples-*' } {
        & "$PSScriptRoot/continuity.ps1" -SampleSteps -AuditLanguage ($Mode.Substring(8))
    }
    { $_ -in 'switches','system-switches' } {
        & "$PSScriptRoot/continuity.ps1" -LanguageSwitches -SystemGraphics:($Mode -eq 'system-switches')
    }
    { $_ -in 'controls','system-controls' } {
        $system=$Mode -eq 'system-controls'
        & "$PSScriptRoot/continuity.ps1" -SystemGraphics:$system
        & "$PSScriptRoot/continuity.ps1" -SpeedChanges -SystemGraphics:$system
        & "$PSScriptRoot/continuity.ps1" -Slides -SystemGraphics:$system
        & "$PSScriptRoot/continuity.ps1" -RapidSteps -SystemGraphics:$system
    }
    'live' { & "$PSScriptRoot/continuity.ps1" -LiveSwitches -SystemGraphics }
    'listings' { & "$PSScriptRoot/continuity.ps1" -Listings -SystemGraphics }
    'study' { & "$PSScriptRoot/continuity.ps1" -StudySpeed -SystemGraphics }
    'viewport' { & "$PSScriptRoot/viewport-audit/audit.ps1" -Mode All }
    'extra' { & "$PSScriptRoot/continuity.ps1" -OtherCourses -RepeatGaps }
    'rank' {
        & "$PSScriptRoot/continuity.ps1" -RankSearch
        & "$PSScriptRoot/continuity.ps1" -Groups
    }
    { $_ -like 'recheck-*' } {
        python -X utf8 -B tools/select-replays.py ($Mode.Substring(8)) 'build/earlier.tsv'
        if ($LASTEXITCODE -ne 0) { throw 'Failed to select earlier Windows playbacks.' }
        & "$PSScriptRoot/continuity.ps1" -RepeatFrom 'build/earlier.tsv'
    }
    'prior-gaps' {
        $original=@(Get-Content -LiteralPath "$baseline/playback.tsv" -Encoding utf8)
        $extra=@(Get-Content -LiteralPath 'docs/reports/windows/520/other-playback.tsv' -Encoding utf8)
        if ($original.Count -ne 1302 -or $extra.Count -ne 118 -or $original[0] -cne $extra[0]) {
            throw 'Incorrect playback checkpoints.'
        }
        $original + $extra[1..($extra.Count-1)] | Set-Content -LiteralPath 'build/earlier.tsv' -Encoding utf8NoBOM
        & "$PSScriptRoot/continuity.ps1" -RepeatFrom 'build/earlier.tsv'
    }
    { $_ -in 'native','teaching' } {
        if ($Mode -eq 'teaching') {
            # Retest the changed actions with all three languages, apart from new ranks.
            $scope="$PSScriptRoot/native-audit/teaching.txt"
            $added=@(Get-Content -Encoding ascii -LiteralPath $scope)
            Write-Host "Rechecking updated lessons: $($added -join ',')"
            & "$PSScriptRoot/continuity.ps1" -CodeTop -LessonIds $scope -RepeatGaps
        }
        foreach ($lang in 'java','cpp','python') {
            $work="build/trace-$lang"
            python -X utf8 -B -u tools/native-audit/native-lines.py --language $lang --only ($added -join ',') --work $work
            if ($LASTEXITCODE -ne 0) { throw "Failed debugger audit for $lang." }
        }
    }
    'installer' {
        & "$PSScriptRoot/installer/hosted-check.ps1" -SetupDigest $sha[$setupName] -PackageVersion $PackageVersion
    }
    'upgrade' {
        # Pin the public 1.2.0 portable ZIP to its published SHA256SUMS.txt.
        $old='build/previous'
        [void](New-Item -ItemType Directory -Path $old)
        $zip='build/previous.zip'
        $url='https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.2.0/AlgoStudio-Windows-x64.zip'
        & curl.exe -fL --retry 3 --max-time 600 $url -o $zip
        if ($LASTEXITCODE -ne 0 -or (Get-FileHash -Algorithm SHA256 -LiteralPath $zip).Hash -ne
                '6d7d97c60d78756989360d27054aff9c059a3e8043b6f52c16242a68372400a3') {
            throw 'Unexpected previous release archive.'
        }
        Expand-CheckedImage $zip $old
        & "$PSScriptRoot/verify-upgrade.ps1" -PreviousDir "$old/AlgoStudio"
    }
}
