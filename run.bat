@echo off
setlocal
if exist "%~dp0.venv\Scripts\python.exe" (
  "%~dp0.venv\Scripts\python.exe" "%~dp0uvm.py" %*
) else (
  python "%~dp0uvm.py" %*
)
exit /b %errorlevel%
