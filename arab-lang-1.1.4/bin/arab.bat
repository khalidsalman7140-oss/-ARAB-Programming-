@echo off
setlocal
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "PYTHONUNBUFFERED=1"
if exist "%~dp0..\runtime\win32-x64\arab.exe" goto bundled
python -X utf8 -u "%~dp0..\arab.py" %*
exit /b %errorlevel%
:bundled
"%~dp0..\runtime\win32-x64\arab.exe" %*
exit /b %errorlevel%
