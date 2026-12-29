[CmdletBinding()]
param([Parameter(Mandatory)][string]$Zip,
      [Parameter(Mandatory)][ValidatePattern('^\d+\.\d+\.\d+$')][string]$Version)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
Add-Type -AssemblyName System.IO.Compression
$root=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..\..')).Path
$archive=(Resolve-Path -LiteralPath $Zip).Path
$dest=Split-Path -Parent $archive
$output=Join-Path $dest "AlgoStudio-Setup-$Version-x64.exe"
$build=Join-Path $root 'build\installer'
[void][IO.Directory]::CreateDirectory($build)
$compiler=Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
if(!(Test-Path -LiteralPath $compiler)){throw 'Windows x64 .NET Framework compiler unavailable.'}
$utf8=[Text.UTF8Encoding]::new($false)
$manifest=Join-Path $build 'files.tsv'
$uninstaller=Join-Path $build 'Uninstall.exe'
$metadata=Join-Path $build 'Package.cs'
$sha=(Get-FileHash -Algorithm SHA256 -LiteralPath $archive).Hash.ToLowerInvariant()
$seen=[Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
$size=0L
Write-Host 'Verifying portable payload and writing installer manifest...'
$zipFile=[IO.Compression.ZipFile]::OpenRead($archive)
$writer=[IO.StreamWriter]::new($manifest,$false,$utf8)
$hash=[Security.Cryptography.SHA256]::Create()
try {
    foreach($entry in $zipFile.Entries) {
        if(!$entry.FullName.StartsWith('AlgoStudio/',[StringComparison]::Ordinal)) { throw 'Unexpected archive root.' }
        if(!$entry.Name) { continue }
        $name=$entry.FullName.Substring('AlgoStudio/'.Length)
        if($name -match '(^|/)(\.{1,2}|\.git|\.env[^/]*|__pycache__|id_(rsa|ed25519))(/|$)|[:\\\r\n\t]|\.(db|sqlite3?|pyc|key|p12|pfx|kdbx)$|^cpp/lib/python\d+\.\d+/test/') {
            throw "Forbidden path in payload: $name"
        }
        if(!$seen.Add($name)) { throw "Duplicate in payload: $name" }
        $size+=$entry.Length
        $stream=$entry.Open()
        try { $digest=[BitConverter]::ToString($hash.ComputeHash($stream)).Replace('-','').ToLowerInvariant() }
        finally { $stream.Dispose() }
        $writer.WriteLine($digest+[char]9+$name)
    }
} finally { $writer.Dispose(); $zipFile.Dispose(); $hash.Dispose() }
foreach($file in @('AlgoStudio.exe','app/AlgoStudio.cfg',"app/algo-desktop-$Version.jar",'runtime/bin/java.exe','cpp/bin/g++.exe','cpp/bin/gdb.exe','cpp/bin/python.exe','cpp/algostudio-lessons.exe')){
    if(!$seen.Contains($file)){throw "Missing required payload file: $file"}
}
Write-Host "Manifest contains $($seen.Count) files, $size bytes."
$common=@('/nologo','/target:winexe','/platform:x64','/optimize+','/warnaserror+','/codepage:65001',
    "/win32icon:$root\tools\AlgoStudio.ico","/win32manifest:$PSScriptRoot\installer.manifest",
    '/r:System.Core.dll','/r:Microsoft.CSharp.dll','/r:System.Drawing.dll','/r:System.Windows.Forms.dll',
    '/r:System.IO.Compression.dll',"/resource:$manifest,files.tsv")
$sources=@("$PSScriptRoot\Product.cs","$PSScriptRoot\ShortcutFile.cs","$PSScriptRoot\Scope.cs",$metadata)
$declarations='internal static class Package { internal const string Version="'+$Version+
    '"; internal const long Size='+$size+'L; internal const string Hash="'+$sha+'";'
[IO.File]::WriteAllText($metadata,($declarations+'}'),$utf8)
& $compiler @common "/out:$uninstaller" @sources "$PSScriptRoot\Uninstall.cs"
if($LASTEXITCODE -ne 0){throw 'Failed to build uninstaller.'}
$uninstallHash=(Get-FileHash -Algorithm SHA256 -LiteralPath $uninstaller).Hash.ToLowerInvariant()
[IO.File]::WriteAllText($metadata,($declarations+' internal const string UninstallHash="'+$uninstallHash+'";}'),$utf8)
& $compiler @common "/resource:$archive,payload.zip" "/resource:$uninstaller,uninstaller.exe" "/out:$output" @sources "$PSScriptRoot\Setup.cs"
if($LASTEXITCODE -ne 0){throw 'Failed to build installer.'}
$proc=Start-Process -FilePath $output -ArgumentList '--verify' -WindowStyle Hidden -Wait -PassThru
if($proc.ExitCode -ne 0){throw 'Installer integrity check failed.'}
$digest=(Get-FileHash -Algorithm SHA256 -LiteralPath $output).Hash.ToLowerInvariant()
$line=$digest+'  '+[IO.Path]::GetFileName($output)+[Environment]::NewLine
[IO.File]::WriteAllText("$output.sha256",$line,$utf8)
$sums=$line+$sha+'  '+[IO.Path]::GetFileName($archive)+[Environment]::NewLine
$exercises=Join-Path $dest 'AlgoStudio-Exercises.zip'
if(Test-Path -LiteralPath $exercises) {
    $sums+=(Get-FileHash -Algorithm SHA256 -LiteralPath $exercises).Hash.ToLowerInvariant()+'  AlgoStudio-Exercises.zip'+[Environment]::NewLine
}
[IO.File]::WriteAllText((Join-Path $dest 'SHA256SUMS.txt'),$sums,$utf8)
Write-Host "Verified installer: $output"
