# Manual command for the owner of this repository. Never execute downloaded code.
# The attachment step has no endpoint for creating a release, changing tags or publishing.
[CmdletBinding()]
param([Parameter(Mandatory)][ValidateSet('Receive','Attach')][string]$Mode)
$ErrorActionPreference='Stop'
$ProgressPreference='SilentlyContinue'
$repo='AsyncEchoX/AlgoStudio-Desktop'
if($env:GITHUB_REPOSITORY -cne $repo -or $env:GITHUB_REF -cne 'refs/heads/main' -or
   $env:GITHUB_EVENT_NAME -cne 'workflow_dispatch' -or $env:GITHUB_ACTOR -cne 'AsyncEchoX' -or
   $env:GITHUB_TRIGGERING_ACTOR -cne 'AsyncEchoX' -or !$env:RELEASE_JOB_TOKEN){
    throw 'Only the owner may attach an artifact from a manual main-branch run.'
}
if($env:RELEASE_ARTIFACT -notmatch '^([0-9]{1,20}):([0-9a-f]{64})$'){
    throw 'Enter the numeric artifact ID, a colon and the 64-digit SHA-256.'
}
$artifactId=$Matches[1]
$expected=$Matches[2].ToLowerInvariant()
$version=$env:RELEASE_VERSION
if($version -notmatch '^\d+\.\d+\.\d+$'){throw 'Invalid version.'}
$base="https://api.github.com/repos/$repo"
$headers=@{
    Authorization=('Bearer '+$env:RELEASE_JOB_TOKEN)
    Accept='application/vnd.github+json'
    'User-Agent'='AlgoStudio-Manual-Release'
}
$folder=Join-Path $env:RUNNER_TEMP 'draft-files'
$bundle=Join-Path $env:RUNNER_TEMP 'verified-build.zip'
$receipt=Join-Path $env:RUNNER_TEMP 'verified-build.json'
$names=@("AlgoStudio-Setup-$version-x64.exe",'AlgoStudio-Windows-x64.zip','AlgoStudio-Exercises.zip','SHA256SUMS.txt')
function Read-ReleaseMetadata([string]$Route){
    Invoke-RestMethod -Method Get -Uri "$base/$Route" -Headers $headers -TimeoutSec 60 -MaximumRedirection 0
}
function Get-FileSha([string]$Path) {
    (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Assert-SameRevision {
    $tip=Read-ReleaseMetadata 'git/ref/heads/main'
    if($tip.object.sha -cne $env:GITHUB_SHA){throw 'main advanced. Check the latest build before attaching.'}
}
Assert-SameRevision
if($Mode -eq 'Receive'){
    $meta=Read-ReleaseMetadata "actions/artifacts/$artifactId"
    if($meta.expired -or $meta.name -cne 'AlgoStudio-Windows-x64' -or $meta.digest -cne "sha256:$expected" -or
       $meta.workflow_run.head_sha -cne $env:GITHUB_SHA -or $meta.workflow_run.head_branch -cne 'main' -or
       $meta.workflow_run.head_repository_id -ne $meta.workflow_run.repository_id){
        throw 'The artifact must be the selected immutable build of the current main revision.'
    }
    $build=Read-ReleaseMetadata "actions/runs/$($meta.workflow_run.id)"
    if($build.conclusion -cne 'success' -or $build.event -notin @('push','workflow_dispatch') -or
       $build.head_sha -cne $env:GITHUB_SHA -or $build.path -cne '.github/workflows/windows.yml'){
        throw 'Only a successful Windows build from this workflow is eligible.'
    }
    if((Test-Path -LiteralPath $bundle) -or (Test-Path -LiteralPath $folder)){throw 'Use a clean runner.'}
    # The GitHub API authorizes the first request. PowerShell strips Authorization on redirect.
    try {
        Invoke-WebRequest -Uri "$base/actions/artifacts/$artifactId/zip" -Headers $headers -OutFile $bundle -TimeoutSec 600
    } catch {throw 'Unable to download the selected build archive.'}
    if((Get-FileSha $bundle) -cne $expected){throw 'Artifact digest mismatch.'}
    [void][IO.Directory]::CreateDirectory($folder)
    $archive=[IO.Compression.ZipFile]::OpenRead($bundle)
    $sums=@{}
    try {
        if($archive.Entries.Count -ne $names.Count){throw 'The build archive must contain only the four release files.'}
        foreach($name in $names){
            $entries=@($archive.Entries | Where-Object { $_.FullName -ceq $name })
            if($entries.Count -ne 1 -or $entries[0].Length -gt 1GB){throw "Missing or invalid file: $name"}
            $path=Join-Path $folder $name
            [IO.Compression.ZipFileExtensions]::ExtractToFile($entries[0],$path,$false)
            $sums[$name]=Get-FileSha $path
        }
    } finally {$archive.Dispose()}
    [IO.File]::WriteAllText($receipt,($sums|ConvertTo-Json))
    Write-Host "Verified artifact $artifactId for $env:GITHUB_SHA"
    return
}
$sums=Get-Content -LiteralPath $receipt -Raw | ConvertFrom-Json -AsHashtable
foreach($name in $names){
    $path=Join-Path $folder $name
    if((Get-FileSha $path) -cne $sums[$name]){throw "File changed after receipt: $name"}
}
$releases=Read-ReleaseMetadata 'releases?per_page=100'
function Test-DraftIdentity($Item){
    return ($Item.draft -eq $true -and ([string]$Item.name).StartsWith("AlgoStudio $version ") -and
        $Item.target_commitish -cin @('main',$env:GITHUB_SHA) -and
        (!$Item.tag_name -or $Item.tag_name -ceq "v$version" -or $Item.tag_name -clike 'untagged-*'))
}
$matchesDraft=@($releases|Where-Object { Test-DraftIdentity $_ })
if($matchesDraft.Count -ne 1){throw 'Expected exactly one matching unpublished draft on main.'}
$releaseId=$matchesDraft[0].id
$upload=$matchesDraft[0].upload_url.Split('{')[0]
if($upload -cne "https://uploads.github.com/repos/$repo/releases/$releaseId/assets"){throw 'Unexpected upload destination.'}
foreach($name in $names) {
    Assert-SameRevision
    $draft=Read-ReleaseMetadata "releases/$releaseId"
    if(!(Test-DraftIdentity $draft) -or $draft.name -cne $matchesDraft[0].name){throw 'Draft changed. Stopping.'}
    if(@($draft.assets|Where-Object { $_.name -cnotin $names }).Count -ne 0){throw 'Unexpected existing draft attachments.'}
    $same=@($draft.assets|Where-Object { $_.name -ceq $name })
    if($same.Count -gt 0){
        if($same.Count -eq 1 -and $same[0].state -ceq 'uploaded' -and $same[0].digest -ceq "sha256:$($sums[$name])" -and
           $same[0].size -eq (Get-Item -LiteralPath (Join-Path $folder $name)).Length){
            Write-Host "Already verified $name"
            continue
        }
        throw "Will not replace an existing attachment: $name"
    }
    $path=Join-Path $folder $name
    $type=switch ([IO.Path]::GetExtension($name)) {
        '.txt' { 'text/plain' }
        '.zip' { 'application/zip' }
        default { 'application/octet-stream' }
    }
    $uri=$upload+'?name='+[Uri]::EscapeDataString($name)
    $asset=Invoke-RestMethod -Method Post -Uri $uri -Headers $headers -InFile $path -ContentType $type -TimeoutSec 600 -MaximumRedirection 0
    if($asset.state -cne 'uploaded' -or $asset.size -ne (Get-Item -LiteralPath $path).Length -or
       $asset.digest -cne "sha256:$($sums[$name])"){throw "Attachment verification failed: $name"}
    Write-Host "Verified $name ($($asset.size) bytes) $($asset.digest)"
}
Assert-SameRevision
$done=Read-ReleaseMetadata "releases/$releaseId"
if(!(Test-DraftIdentity $done) -or $done.name -cne $matchesDraft[0].name -or @($done.assets).Count -ne $names.Count){
    throw 'Check draft status and attachments.'
}
foreach($name in $names){
    $found=@($done.assets|Where-Object { $_.name -ceq $name })
    if($found.Count -ne 1 -or $found[0].state -cne 'uploaded' -or $found[0].digest -cne "sha256:$($sums[$name])" -or
       $found[0].size -ne (Get-Item -LiteralPath (Join-Path $folder $name)).Length){
        throw "Final attachment check failed: $name"
    }
}
Write-Host 'The draft contains all four verified assets. No publication or tag change was made.'
