$ErrorActionPreference = 'Stop'
$possible = @()
if ($env:JAVA_HOME) { $possible += $env:JAVA_HOME }
if ($env:JAVA_HOME_21_X64) { $possible += $env:JAVA_HOME_21_X64 }
if ($env:JAVA_HOME -and (Test-Path -LiteralPath $env:JAVA_HOME)) {
    $possible += Get-ChildItem -LiteralPath (Split-Path -Parent $env:JAVA_HOME) -Directory -Filter '*21*' -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName
}
foreach ($folder in @("$env:USERPROFILE\.jdks","$env:ProgramFiles\Java","$env:ProgramFiles\Microsoft","$env:ProgramFiles\Eclipse Adoptium")) {
    if (Test-Path -LiteralPath $folder) {
        $possible += Get-ChildItem -LiteralPath $folder -Directory -Filter '*21*' | Select-Object -ExpandProperty FullName
    }
}
$javac = Get-Command javac.exe -ErrorAction SilentlyContinue
if ($javac) { $possible += Split-Path -Parent (Split-Path -Parent $javac.Source) }
$selected = $null
foreach ($homeDir in ($possible | Select-Object -Unique)) {
    $release = Join-Path $homeDir 'release'
    if ((Test-Path -LiteralPath $release) -and (Test-Path -LiteralPath (Join-Path $homeDir 'bin\jlink.exe')) -and
        (Test-Path -LiteralPath (Join-Path $homeDir 'bin\jpackage.exe')) -and
        (Select-String -Path $release -Pattern '^JAVA_VERSION="21[."]' -Quiet) -and
        (Select-String -Path $release -Pattern '^OS_ARCH="(x86_64|amd64)"' -Quiet)) { $selected=$homeDir; break }
}
if (!$selected) { throw "A Windows x64 JDK 21 is required for development. Set JAVA_HOME and try again." }
$env:JAVA_HOME = $selected
$env:Path = "$selected\bin;$env:Path"
Write-Host "JDK 21: $selected"
