@echo off
rem Opens CleanView's setup window; this black window closes by itself.
rem conhost: Windows Terminal ignores -WindowStyle Hidden, the old console host doesn't.
if not exist "%~dp0install.ps1" goto notready
if not exist "%~dp0app\CleanView.pyw" goto notready
start "" "%SystemRoot%\System32\conhost.exe" powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "%~dp0install.ps1"
exit /b
:notready
echo.
echo  The setup files aren't all here.
echo  Right-click the zip, choose "Extract All", then open the extracted folder
echo  and double-click "Install CleanView Play.bat" there.
echo.
pause
