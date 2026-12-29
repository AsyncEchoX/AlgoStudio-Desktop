[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateSet('exercises','python-lab','java','cpp','python','extra','upgrade','native','rank')][string]$Mode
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
foreach ($name in 'AlgoStudio-Windows-x64.zip','AlgoStudio-Exercises.zip','AlgoStudio-Setup-1.3.0-x64.exe') {
    if ($sha.Count -ne 3 -or (Get-FileHash -Algorithm SHA256 -LiteralPath "dist/$name").Hash -ne $sha[$name]) {
        throw "Checksum mismatch for $name"
    }
}
function Expand-CheckedImage([string]$Archive,[string]$Destination) {
    & tar.exe -xf $Archive -C $Destination
    if ($LASTEXITCODE -ne 0) { throw 'Cannot extract the verified image.' }
}
Expand-CheckedImage 'dist/AlgoStudio-Windows-x64.zip' 'dist'
$baseline='docs/reports/handoff'
$resources='algo-library/src/main/resources'
$methods=Get-Content -LiteralPath "$resources/solutions.tsv" -Encoding utf8
$added=@($methods | ForEach-Object {
    $fields=$_.Split([char]9)
    if ([int]$fields[0] -gt 500) { $fields[1] }
})
switch ($Mode) {
    'exercises' {
        python -X utf8 -B -u tools/check-exercises.py --all-files --jobs 1 --reuse "$baseline/exercise-checkpoint.tsv"
        if ($LASTEXITCODE -ne 0) { throw 'Failed standalone verification.' }
    }
    'python-lab' { & "$PSScriptRoot/python-audit/run.ps1" -Mode All -ChangedSince "$baseline/python-lab.tsv" }
    'python' { & "$PSScriptRoot/continuity.ps1" -CodeTop -AuditLanguage PYTHON }
    { $_ -in 'java','cpp' } {
        $pending=@(Get-Content -LiteralPath "$baseline/$Mode-pending.txt" -Encoding utf8) + $added
        [void](New-Item -ItemType Directory -Path 'build' -Force)
        $pending | Set-Content -LiteralPath 'build/pending.txt' -Encoding ascii
        & "$PSScriptRoot/continuity.ps1" -CodeTop -AuditLanguage ($Mode.ToUpperInvariant()) -LessonIds 'build/pending.txt'
    }
    'extra' { & "$PSScriptRoot/continuity.ps1" -OtherCourses }
    'rank' {
        & "$PSScriptRoot/continuity.ps1" -RankSearch
        & "$PSScriptRoot/continuity.ps1" -Groups
    }
    'native' {
        foreach ($lang in 'java','cpp','python') {
            $work="build/trace-$lang"
            python -X utf8 -B -u tools/native-audit/native-lines.py --language $lang --only ($added -join ',') --work $work
            if ($LASTEXITCODE -ne 0) { throw "Failed debugger audit for $lang." }
        }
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
