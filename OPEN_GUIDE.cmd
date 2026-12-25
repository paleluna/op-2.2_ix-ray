@echo off
setlocal
set "GUIDE=%~dp0guide\index.html"
if not exist "%GUIDE%" (
    echo Guide not found. Run python tools\build_guide.py first.
    pause
    exit /b 1
)
start "" "%GUIDE%"
exit /b 0
