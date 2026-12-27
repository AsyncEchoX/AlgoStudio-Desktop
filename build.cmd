@echo off
setlocal
cd /d "%~dp0"
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\package.ps1" %*
if errorlevel 1 (
  echo Build failed. See the diagnostic above.
  pause
  exit /b 1
)
echo Done. See dist\AlgoStudio and dist\AlgoStudio-Windows-x64.zip
pause
