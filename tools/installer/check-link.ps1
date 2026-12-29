# Read a link through the Windows Shell. Never resolve, invoke or edit its target.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Path,
    [Parameter(Mandatory)][string]$ExpectedProgram,
    [Parameter(Mandatory)][string]$ExpectedDirectory
)
$ErrorActionPreference='Stop'
$file=Get-Item -LiteralPath $Path
$folder=$item=$link=$null
$shell=New-Object -ComObject Shell.Application
try {
    $folder=$shell.NameSpace($file.DirectoryName)
    $item=$folder.ParseName($file.Name)
    if (!$item.IsLink) { throw 'Expected a Shell Link.' }
    $link=$item.GetLink
    if (!$link -or $link.Path -ne $ExpectedProgram) { throw 'Wrong shortcut target.' }
    if ($link.WorkingDirectory -ne $ExpectedDirectory) { throw 'Wrong shortcut working directory.' }
    if ($link.Arguments) { throw 'Unexpected shortcut arguments.' }
} finally {
    foreach ($object in $link,$item,$folder,$shell) {
        if ($null -ne $object) { [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($object) }
    }
}
