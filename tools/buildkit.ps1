. "$PSScriptRoot\digest.ps1"
# Validate just the public artifacts named in the source tree's lock file.
# Never copy an existing Gradle cache, credentials, user settings or daemon logs.
function Initialize-BuildKit {
    [CmdletBinding()]
    param([Parameter(Mandatory)][string]$ProjectRoot,[Parameter(Mandatory)][string]$Kit)
    $kitDir=(Resolve-Path -LiteralPath $Kit).Path
    $build=Join-Path $ProjectRoot 'build'
    $local=Join-Path $build 'offline'
    $lockFile=Join-Path $PSScriptRoot 'buildkit.sha256'
    $rows=@(Get-Content -LiteralPath $lockFile -Encoding ASCII)
    $count=0
    foreach($row in $rows) {
        $parts=$row.Split([char]9)
        if ($parts.Length -ne 2 -or $parts[0] -notmatch '^[a-f0-9]{64}$' -or
            $parts[1] -notmatch '^[a-z0-9][a-z0-9+._/-]+$' -or $parts[1].Contains('..')) { throw 'Invalid BuildKit lock file.' }
        $digest,$relative=$parts
        $source=Join-Path $kitDir $relative
        if (!(Test-Path -LiteralPath $source -PathType Leaf) -or
            (Get-AlgoFileDigest $source) -ne $digest) { throw "Missing or corrupt BuildKit component: $relative" }
        if ($relative -like 'packages/*') { $dest=Join-Path "$build\toolchain" $relative }
        elseif ($relative -eq 'javafx-jmods-21.0.8.zip') { $dest=Join-Path $build $relative }
        elseif ($relative -like 'maven/*' -or $relative -eq 'gradle-9.8.2-bin.zip') { $dest=Join-Path $local $relative }
        else { throw "Unexpected BuildKit component: $relative" }
        if (!(Test-Path -LiteralPath $dest)) {
            [void][IO.Directory]::CreateDirectory((Split-Path -Parent $dest))
            Copy-Item -LiteralPath $source -Destination $dest
        }
        if ((Get-AlgoFileDigest $dest) -ne $digest) { throw "Conflicting cached component: $dest. Build in a fresh source folder." }
        $count++
    }
    Write-Host "Verified $count offline inputs from the project lock file."
    $env:GRADLE_USER_HOME=Join-Path $build 'offline-home'
    $wrapper=Join-Path $local 'gradle\wrapper'
    [void][IO.Directory]::CreateDirectory($wrapper)
    Copy-Item -LiteralPath "$ProjectRoot\gradle\wrapper\gradle-wrapper.jar" -Destination $wrapper -Force
    $config=[IO.File]::ReadAllText("$ProjectRoot\gradle\wrapper\gradle-wrapper.properties")
    $url=[Uri]::new((Join-Path $local 'gradle-9.8.2-bin.zip')).AbsoluteUri
    $config=[regex]::Replace($config,'(?m)^distributionUrl=.*$', [Text.RegularExpressions.MatchEvaluator]{param($m) "distributionUrl=$url"})
    if(!$config.Contains("distributionUrl=file:/")) { throw 'Offline Gradle URL expected.' }
    [IO.File]::WriteAllText("$wrapper\gradle-wrapper.properties",$config,[Text.Encoding]::ASCII)
    return $local
}
