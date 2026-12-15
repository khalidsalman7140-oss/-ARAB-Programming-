@echo off
chcp 65001 >nul
python "%~dp0tools\build_runtime.py" %*
exit /b %errorlevel%
