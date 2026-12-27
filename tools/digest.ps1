# Works even when cmd.exe inherited a PowerShell 7-only PSModulePath.
function Get-AlgoFileDigest([string]$LiteralPath) {
    $stream=[IO.File]::OpenRead($LiteralPath)
    try {
        $sha=[Security.Cryptography.SHA256]::Create()
        try { return [BitConverter]::ToString($sha.ComputeHash($stream)).Replace('-','') }
        finally { $sha.Dispose() }
    } finally { $stream.Dispose() }
}
