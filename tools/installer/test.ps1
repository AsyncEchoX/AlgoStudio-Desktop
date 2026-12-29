# Run the shipping installer logic in an isolated user scope with a tiny synthetic archive.
[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$root=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..\..')).Path
$id=[Guid]::NewGuid().ToString('N')
$work=Join-Path $root "build\setup-qa-$id"
$tools=Join-Path $work 'tools\installer'
$programs=Join-Path $work ('User '+[char]0x6D4B+[char]0x8BD5)
$dest=Join-Path $programs 'AlgoStudio'
$state=Join-Path $work 'learning.fixture'
$regBase="Software\AlgoStudioQA-$id"
$reg="HKCU:\$regBase\Product"
$sample=Join-Path $work 'fixture\AlgoStudio'
$zip=Join-Path $work 'fixture.zip'
$exe=Join-Path $work 'AlgoStudio-Setup-1.3.0-x64.exe'
$utf8=[Text.UTF8Encoding]::new($false)
function Assert-Condition([bool]$Ok,[string]$Text) { if(!$Ok){throw $Text} }
function Write-Fixture([string]$File,[string]$Text) {
    [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($File))
    [IO.File]::WriteAllText($File,$Text,$utf8)
}
function Invoke-Fixture([string]$Phase,[string]$Executable,[int]$Expected) {
    Write-Host "Checking installer fixture $Phase."
    $stderr=Join-Path $work "$Phase.stderr"
    $p=Start-Process -FilePath $Executable -WorkingDirectory $work -ArgumentList '--quiet' -WindowStyle Hidden -Wait -PassThru -RedirectStandardError $stderr
    if ($p.ExitCode -ne $Expected) {
        $reason=([IO.File]::ReadAllText($stderr)).Trim().Replace($work,'<fixture>')
        Write-Host $reason
        throw "Installer fixture $Phase returned $($p.ExitCode), expected $Expected."
    }
}
[void][IO.Directory]::CreateDirectory($tools)
foreach($n in @('Product.cs','ShortcutFile.cs','Uninstall.cs','Setup.cs','installer.manifest','build.ps1')){
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $n) -Destination $tools
}
# Keep diagnostics confined to the synthetic binaries. Include the failing operation
# and its line number in the fixture log without exposing paths in shipped binaries.
foreach ($n in 'Setup.cs','Uninstall.cs') {
    $file=Join-Path $tools $n
    $code=[IO.File]::ReadAllText($file)
    Write-Fixture $file ($code.Replace('Console.Error.WriteLine(ex.Message);','Console.Error.WriteLine(ex);'))
}
$file=Join-Path $tools 'build.ps1'
$code=[IO.File]::ReadAllText($file)
Write-Fixture $file ($code.Replace("'/optimize+'","'/optimize+','/debug:pdbonly'"))
Copy-Item -LiteralPath (Join-Path $root 'tools\AlgoStudio.ico') -Destination (Join-Path $work 'tools')
Assert-Condition (!(Test-Path -LiteralPath "HKCU:\$regBase")) 'Unexpected existing test key.'
$testScope=@"
internal static class Scope {
    internal const string MutexName = @"Local\AlgoStudio-QA-$id";
    internal const string RegBase = @"$regBase";
    internal const string RegName = "Product";
    internal static readonly string Programs = @"$programs";
    internal static string[] LinkDirectories(){return new [] { @"$work\desktop",@"$work\menu" };}
}
"@
Write-Fixture (Join-Path $tools 'Scope.cs') $testScope
Write-Fixture $state 'simulated user data'
Write-Fixture "$sample\app\AlgoStudio.cfg" 'app.mainclass=cn.algostudio.desktop.Launcher'
foreach($n in @('AlgoStudio.exe','runtime\bin\java.exe','app\algo-desktop-1.3.0.jar','cpp\bin\g++.exe','cpp\bin\gdb.exe','cpp\bin\python.exe','cpp\algostudio-lessons.exe','guide.txt')){
    Write-Fixture (Join-Path $sample $n) 'fixture'
}
& tar.exe -a -cf $zip -C (Join-Path $work 'fixture') AlgoStudio
Assert-Condition ($LASTEXITCODE -eq 0) 'Could not create QA zip.'
& (Join-Path $tools 'build.ps1') -Zip $zip -Version '1.3.0'
foreach($n in @('desktop','menu')){[void][IO.Directory]::CreateDirectory((Join-Path $work $n))}
Invoke-Fixture fresh-install $exe 0
Assert-Condition (Test-Path -LiteralPath "$dest\Uninstall.exe") 'Fresh install failed.'
# Inspect shortcuts independently of the production IShellLinkW writer.
$actualLinks=@(Get-ChildItem -Path "$work\desktop\*.lnk","$work\menu\*.lnk")
Assert-Condition ($actualLinks.Count -eq 2) 'Missing fixture links.'
$shell=New-Object -ComObject WScript.Shell
try {
    foreach ($file in $actualLinks) {
        Assert-Condition ($file.Name -ceq 'AlgoStudio 算法实验室.lnk') 'Incorrect localized filename.'
        $read=$shell.CreateShortcut($file.FullName)
        try {
            Assert-Condition ($read.TargetPath -eq "$dest\AlgoStudio.exe" -and $read.WorkingDirectory -eq $dest -and !$read.Arguments) 'Shortcut lost its Unicode target or working directory.'
        } finally { [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($read) }
    }
    $other=$shell.CreateShortcut("$work\foreign.lnk")
    try {
        $other.TargetPath="$sample\AlgoStudio.exe"
        $other.Save()
    } finally { [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($other) }
} finally { [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($shell) }
Invoke-Fixture fresh-uninstall "$dest\Uninstall.exe" 0
Assert-Condition (!(Test-Path -LiteralPath $dest)) 'Fresh uninstall left original files behind.'
Assert-Condition (!(Test-Path -LiteralPath $reg)) 'Fresh uninstall left registration behind.'
# An unrelated shortcut at our exact display path must survive install and removal byte for byte.
$foreign=Join-Path "$work\desktop" $actualLinks[0].Name
[IO.File]::Move("$work\foreign.lnk",$foreign)
$digest=(Get-FileHash -LiteralPath $foreign -Algorithm SHA256).Hash
Invoke-Fixture protect-shortcut $exe 0
Assert-Condition ((Get-FileHash -LiteralPath $foreign -Algorithm SHA256).Hash -eq $digest) 'Other shortcut overwritten.'
Invoke-Fixture retain-shortcut "$dest\Uninstall.exe" 0
Assert-Condition ((Get-FileHash -LiteralPath $foreign -Algorithm SHA256).Hash -eq $digest) 'Other shortcut removed.'
[IO.File]::Delete($foreign)
foreach($n in @('menu')){
    $source=(Resolve-Path -LiteralPath (Join-Path $work $n)).Path
    Assert-Condition ($source -eq (Join-Path $work $n)) 'Unexpected link fixture path.'
    [IO.Directory]::Delete($source,$false)
}
Write-Fixture "$dest\user-file.txt" 'preserve me'
Invoke-Fixture protect-unrelated $exe 1
Assert-Condition ([IO.File]::ReadAllText("$dest\user-file.txt") -eq 'preserve me') 'Unrelated folder changed.'
Write-Fixture "$dest\AlgoStudio.exe" 'previous'
Write-Fixture "$dest\app\AlgoStudio.cfg" 'app.mainclass=cn.algostudio.desktop.Launcher'
# A missing menu forces rollback after the first link has already been written.
Invoke-Fixture verify-rollback $exe 1
Assert-Condition (!(Test-Path -LiteralPath $foreign)) 'Rollback left a desktop shortcut.'
Assert-Condition ([IO.File]::ReadAllText("$dest\AlgoStudio.exe") -eq 'previous') 'Upgrade rollback failed.'
Assert-Condition (!(Test-Path -LiteralPath $reg)) 'Test key should not exist.'
foreach($n in @('desktop','menu')){[void][IO.Directory]::CreateDirectory((Join-Path $work $n))}
Invoke-Fixture upgrade $exe 0
Assert-Condition ((Get-ItemProperty -LiteralPath $reg).DisplayVersion -eq '1.3.0') 'No version in registry.'
$backup=@(Get-ChildItem -LiteralPath $programs -Directory -Filter 'AlgoStudio.previous-*')
Assert-Condition ($backup.Count -eq 1) 'Missing previous installation.'
Assert-Condition ([IO.File]::ReadAllText((Join-Path $backup[0].FullName 'user-file.txt')) -eq 'preserve me') 'Backup lost a file.'
Assert-Condition ([IO.File]::ReadAllText("$dest\AlgoStudio.exe") -eq 'fixture') 'Upgrade failed.'
Assert-Condition ((Get-ChildItem -Path "$work\desktop\*.lnk","$work\menu\*.lnk"|Measure-Object).Count -eq 2) 'Missing shortcut.'
Write-Fixture "$dest\guide.txt" 'modified'
Write-Fixture "$dest\custom.txt" 'unknown'
Invoke-Fixture preserve-changes "$dest\Uninstall.exe" 0
Assert-Condition (!(Test-Path -LiteralPath $reg)) 'Registry entry not removed.'
Assert-Condition (!(Test-Path -LiteralPath "$dest\AlgoStudio.exe")) 'Uninstall failed.'
Assert-Condition ((Get-ChildItem -Path "$work\desktop\*.lnk","$work\menu\*.lnk"|Measure-Object).Count -eq 0) 'Shortcuts not removed.'
Assert-Condition ([IO.File]::ReadAllText("$dest\guide.txt") -eq 'modified') 'Modified file lost.'
Assert-Condition ([IO.File]::ReadAllText("$dest\custom.txt") -eq 'unknown') 'Unknown file lost.'
Assert-Condition ([IO.File]::ReadAllText($state) -eq 'simulated user data') 'Data changed.'
Assert-Condition ((Get-ChildItem -LiteralPath $programs -Filter '.AlgoStudio-stage-*' -Force|Measure-Object).Count -eq 0) 'Stage directory left behind.'
# The key and directory names contain a fresh GUID for this invocation.
[Microsoft.Win32.Registry]::CurrentUser.DeleteSubKey($regBase,$false)
Write-Host 'PASS: integrity, fresh install, collision, rollback, upgrade, previous copy, registration, shortcuts, uninstall and user files.'
