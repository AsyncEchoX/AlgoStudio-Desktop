# Read-only. Compare a download to the reviewed build recorded in this checkout.
# No network access, extraction, installer invocation or administrator rights.
[CmdletBinding()]
param([Parameter(Mandatory, Position=0)][string]$Path)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$catalog = Join-Path $PSScriptRoot 'installer/catalog.properties'
$rank = @(Get-Content -LiteralPath $catalog -Encoding UTF8 | Where-Object { $_ -cmatch '^ranks=[0-9]+$' })
if ($rank.Count -ne 1) { throw 'Missing or ambiguous catalogue size.' }
$table = Join-Path $root ('docs/reports/windows/' + $rank[0].Substring(6) + '/installer/package.tsv')
$rows = @(Import-Csv -LiteralPath $table -Delimiter ([char]9) -Encoding UTF8)
$files = @('AlgoStudio-Windows-x64.zip','AlgoStudio-Exercises.zip','AlgoStudio-Setup-1.3.0-x64.exe','SHA256SUMS.txt')
$archive = @($rows | Where-Object { $_.file -cmatch '^artifact-[0-9]+\.zip$' })
if ($rows.Count -ne 5 -or $archive.Count -ne 1) { throw 'Incomplete build record.' }
$expected = @{}
foreach ($row in $rows) {
    if ($row.commit -cnotmatch '^[0-9a-f]{40}$' -or $row.run -cnotmatch '^[0-9]+$' -or
        $row.job -cnotmatch '^[0-9]+$' -or
        $row.commit -cne $archive[0].commit -or $row.run -cne $archive[0].run -or
        $row.job -cne $archive[0].job -or $row.sha256 -cnotmatch '^[0-9a-f]{64}$' -or
        $row.bytes -cnotmatch '^[1-9][0-9]*$' -or $expected.ContainsKey($row.file) -or
        ($row.file -cnotin $files -and $row.file -cne $archive[0].file)) {
        throw 'Inconsistent build record.'
    }
    $expected[$row.file] = $row
}

# Earlier full-catalogue packages exist for desktop comparisons. Only accept the
# specific rebuild whose installer was exercised on the disposable Windows host.
$evidence = Join-Path $root 'docs/reports/installer-evidence.tsv'
$checks = @(Import-Csv -LiteralPath $evidence -Delimiter ([char]9) -Encoding UTF8)
if ($checks.Count -ne 1 -or $checks[0].artifact -cne 'handoff-installer' -or
        $checks[0].package_run -cne $archive[0].run -or
        $checks[0].setup_sha256 -cne $expected['AlgoStudio-Setup-1.3.0-x64.exe'].sha256) {
    throw 'The selected package does not match the installer test.'
}

function Confirm-DownloadStream([IO.Stream]$Stream, [long]$Length, [string]$Name) {
    $record = $expected[$Name]
    if ($Length -ne [long]$record.bytes -or
        (Get-FileHash -Algorithm SHA256 -InputStream $Stream).Hash -ne $record.sha256) {
        throw "Size or SHA-256 mismatch for $Name. Do not run this download."
    }
    Write-Output "OK  $Name  $($record.sha256)"
}

$item = Get-Item -LiteralPath $Path
if ($item -isnot [IO.FileInfo]) { throw 'Provide the path of one downloaded file.' }
$inputFile = [IO.File]::OpenRead($item.FullName)
try {
    # The outer GitHub ZIP and the inner portable ZIP normally share a file name.
    # A renamed outer ZIP is also accepted. Never parse it until its digest matches.
    if ($inputFile.Length -eq [long]$archive[0].bytes) {
        Confirm-DownloadStream $inputFile $inputFile.Length $archive[0].file
        $inputFile.Position = 0
        Add-Type -AssemblyName System.IO.Compression
        $zip = [IO.Compression.ZipArchive]::new($inputFile, [IO.Compression.ZipArchiveMode]::Read, $true)
        try {
            if ($zip.Entries.Count -ne $files.Count) { throw 'Unexpected archive file count.' }
            foreach ($name in $files) {
                $member = $zip.GetEntry($name)
                if ($null -eq $member) { throw "Missing archive member $name" }
                $stream = $member.Open()
                try { Confirm-DownloadStream $stream $member.Length $name } finally { $stream.Dispose() }
            }
        } finally { $zip.Dispose() }
    } elseif ($item.Name -cin $files) {
        Confirm-DownloadStream $inputFile $inputFile.Length $item.Name
    } else {
        throw 'Expected the GitHub ZIP or an original file from that build.'
    }
} finally { $inputFile.Dispose() }
Write-Output "PASS  GitHub Actions run $($archive[0].run)  commit $($archive[0].commit)"
