@echo off
setlocal
cd /d "%~dp0"
if exist "%~dp0dist\AlgoStudio\AlgoStudio.exe" (
  start "" "%~dp0dist\AlgoStudio\AlgoStudio.exe"
  exit /b 0
)
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\run.ps1"
if errorlevel 1 pause
