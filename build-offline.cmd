@echo off
setlocal
cd /d "%~dp0"
if not exist "%~dp0..\AlgoStudio-BuildKit\buildkit.sha256" (
  echo Extract AlgoStudio-BuildKit.zip next to the AlgoStudio source directory.
  pause
  exit /b 1
)
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\package.ps1" -BuildKit "%~dp0..\AlgoStudio-BuildKit" %*
if errorlevel 1 (
  echo Offline build failed. See the diagnostic above.
  pause
  exit /b 1
)
echo Done. See dist\AlgoStudio and dist\AlgoStudio-Windows-x64.zip
pause
