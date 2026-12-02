@echo off
rem Launch the word-list editor without a console window.  If it still fails,
rem run the console variant below; the message stays on screen long enough to
rem be read (double-clicking the .py itself only flashes a window).
setlocal
cd /d "%~dp0.."
where pythonw >nul 2>nul
if %errorlevel%==0 (
  start "" pythonw "%~dp0ime_conv_gui.py"
  exit /b 0
)
echo pythonw was not found, falling back to python.
python "%~dp0ime_conv_gui.py"
echo.
echo the program ended with code %errorlevel%
pause
