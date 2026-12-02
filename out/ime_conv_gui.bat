@echo off
rem Launch the word-list editor from this folder without a console window.
setlocal
where pythonw >nul 2>nul
if %errorlevel%==0 (
  start "" pythonw "%~dp0ime_conv_gui.py"
  exit /b 0
)
python "%~dp0ime_conv_gui.py"
echo.
echo the program ended with code %errorlevel%
pause
