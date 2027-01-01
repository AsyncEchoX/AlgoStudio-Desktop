# Exercise the built product in a disposable GitHub VM. Never run against an existing install.
[CmdletBinding()]
param([Parameter(Mandatory)][ValidatePattern('^[0-9a-f]{64}$')][string]$SetupDigest,
      [ValidateSet('1.3.0','1.3.1')][string]$PackageVersion='1.3.1')
$ErrorActionPreference='Stop'
if (!$IsWindows -or $env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted' -or
    $env:GITHUB_REPOSITORY -ne 'AsyncEchoX/AlgoStudio-Desktop' -or $env:GITHUB_EVENT_NAME -ne 'push' -or
    $env:GITHUB_ACTOR -ne $env:GITHUB_REPOSITORY_OWNER -or !$env:GITHUB_REPOSITORY_OWNER) {
    throw 'Installer tests require an owner push and a disposable GitHub-hosted Windows runner.'
}
$root=(Resolve-Path -LiteralPath "$PSScriptRoot\..\..").Path
$setup=Join-Path $root "dist\AlgoStudio-Setup-$PackageVersion-x64.exe"
$report=Join-Path $root 'build\installer-check'
$homeDir=[Environment]::GetFolderPath('LocalApplicationData')
if (!$homeDir -or $homeDir -ne $env:LOCALAPPDATA -or $root -ne $env:GITHUB_WORKSPACE) {
    throw 'Unexpected runner paths.'
}
$dest=Join-Path $homeDir 'Programs\AlgoStudio'
$profileDir=Join-Path $homeDir 'AlgoStudio'
$exe=Join-Path $dest 'AlgoStudio.exe'
$remove=Join-Path $dest 'Uninstall.exe'
$key='HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\AlgoStudio'
$name='AlgoStudio 算法实验室'
$links=@(foreach ($folder in 'DesktopDirectory','Programs') {
    $path=[Environment]::GetFolderPath($folder,'Create')
    if (!$path) { throw "Missing runner special folder $folder." }
    Join-Path $path ($name+'.lnk')
})
foreach ($path in @($dest,$key,$profileDir,$report)+$links) {
    if (Test-Path -LiteralPath $path) { throw 'Refusing to reuse an installation, shortcut, test report or learner profile.' }
}
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $setup).Hash -ne $SetupDigest) { throw 'Installer changed.' }
[void](New-Item -ItemType Directory -Path $report)
function Confirm-Check([string]$TestName,[bool]$Ok) {
    if (!$Ok) { throw "Installer check failed for $TestName." }
    $script:checks.Add($TestName)
}
$checks=[Collections.Generic.List[string]]::new()
# The tiny fixture tests rollback and collisions without touching the product's registry key.
& "$PSScriptRoot\test.ps1"
Confirm-Check 'fixture-install-collision-rollback-upgrade-uninstall' $true
$p=Start-Process -FilePath $setup -WorkingDirectory $root -ArgumentList '--quiet' -WindowStyle Hidden -Wait -PassThru
Confirm-Check 'fresh-install' ($p.ExitCode -eq 0 -and (Test-Path -LiteralPath $remove -PathType Leaf))
Confirm-Check 'executable-version' ((Get-Item -LiteralPath $exe).VersionInfo.ProductVersion -eq $PackageVersion)
$registration=Get-ItemProperty -LiteralPath $key
Confirm-Check 'registration' ($registration.InstallLocation -eq $dest -and $registration.DisplayVersion -eq $PackageVersion -and
    $registration.DisplayName -eq $name -and $registration.QuietUninstallString -eq ('"'+$remove+'" --quiet'))
if ($PackageVersion -eq '1.3.1') {
    foreach ($file in 'nowcoder-3000.xlsx','new38.png','ttl.png','sql-err.png','company.png','live.tsv','frequency.tsv') {
        $expected=(Get-FileHash -Algorithm SHA256 -LiteralPath "$root\docs\nowcoder\$file").Hash
        Confirm-Check "offline-$file" ((Get-FileHash -Algorithm SHA256 -LiteralPath "$dest\docs\nowcoder\$file").Hash -eq $expected)
    }
}
foreach ($path in $links) {
    & "$PSScriptRoot\check-link.ps1" -Path $path -ExpectedProgram $exe -ExpectedDirectory $dest
}
Confirm-Check 'desktop-and-start-menu' ($links.Count -eq 2 -and $links[0] -ne $links[1])
# The normal profile path is new in this VM. --self-test creates it atomically.
& "$PSScriptRoot\..\verify.ps1" -AppDir $dest -OutputDir $profileDir
Confirm-Check 'installed-self-test' ([IO.File]::ReadAllText("$profileDir\passed.txt") -eq 'OK')
$files=@("$profileDir\learning.db","$profileDir\backup.json")
$before=@(foreach ($file in $files) {
    if ((Get-Item -LiteralPath $file).Length -eq 0) { throw 'Empty synthetic profile.' }
    (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash
})
$log=[IO.File]::ReadAllLines("$profileDir\check.log")
Confirm-Check 'no-external-java-proxy-requests' ($log[-1] -ceq 'External Java proxy requests: 0 (loopback debugging allowed)')
# Only the uninstaller just installed by this job can be called. Leave all personal paths alone.
$p=Start-Process -FilePath $remove -WorkingDirectory $root -ArgumentList '--quiet' -WindowStyle Hidden -Wait -PassThru
Confirm-Check 'uninstall' ($p.ExitCode -eq 0 -and !(Test-Path -LiteralPath $exe) -and !(Test-Path -LiteralPath $remove))
Confirm-Check 'registration-removed' (!(Test-Path -LiteralPath $key))
Confirm-Check 'shortcuts-removed' (!(Test-Path -LiteralPath $links[0]) -and !(Test-Path -LiteralPath $links[1]))
for ($i=0;$i -lt $files.Count;$i++) {
    Confirm-Check ('preserved-'+[IO.Path]::GetFileName($files[$i])) ((Get-FileHash -LiteralPath $files[$i] -Algorithm SHA256).Hash -eq $before[$i])
}
# Archive only the self-test summary and check results. No user data, absolute paths or backups.
$utf8=[Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllLines("$report\installed-image-check.txt",$log,$utf8)
$tab=[char]9
$rows=@("check$($tab)setup_sha256$($tab)status") + @(foreach ($item in $checks) { "$item$($tab)$SetupDigest$($tab)PASS" })
[IO.File]::WriteAllLines("$report\installer-check.tsv",[string[]]$rows,$utf8)
Write-Host "Passed $($checks.Count) installer checks."
