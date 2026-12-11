@echo off
rem Build the add-in and drop it next to the sources, on the calculator too
rem when one is mounted.  Writing to a drive that is not ready can block for a
rem long time, so the copy is guarded by "if exist" instead of being attempted
rem blindly.
setlocal
set ROOT=%~dp0..
set SDK=%ROOT%\ref\pkg3\FxStudio-0.2.0-win-x64\sdk\native
set PROJ=%ROOT%\work\fxtxt
set OUT=%ROOT%\out
set TMPD=%ROOT%\.tmp
set TMP=%TMPD%
set TEMP=%TMPD%
rem Keep the staged sources and objects next to the project instead of filling
rem the system drive; build-native.py honours this variable.
set FXIDE_NATIVE_WORK=%TMPD%\native-work

python "%SDK%\service\build-native.py" "%SDK%" "%PROJ%" "%PROJ%\out" Release
if errorlevel 1 goto fail

copy /Y "%PROJ%\out\artifacts\addin.g1a" "%OUT%\FXTXT.G1A" >nul
if errorlevel 1 goto fail

if exist G:\ (
  copy /Y "%OUT%\FXTXT.G1A" "G:\FXTXT.G1A" >nul
  echo [build] copied to G:\FXTXT.G1A
  goto done
)
if exist H:\ (
  copy /Y "%OUT%\FXTXT.G1A" "H:\FXTXT.G1A" >nul
  echo [build] copied to H:\FXTXT.G1A
  goto done
)
echo [build] calculator not mounted, skipped

:done
for %%A in ("%OUT%\FXTXT.G1A") do echo [build] ok, %%~zA bytes
exit /b 0

:fail
echo [build] failed
exit /b 1
