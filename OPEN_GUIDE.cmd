@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "ROOT=%~dp0."
set "GUIDE=%ROOT%\guide\index.html"
set "LAUNCHER=%ROOT%\tools\guide_report_launcher.py"
set "SERVER=%ROOT%\tools\guide_report_server.py"
set "PY_EXE="
set "PY_MODE="
if not exist "%GUIDE%" (
    echo Guide not found. Run python tools\build_guide.py first.
    pause
    exit /b 1
)
if not exist "%LAUNCHER%" goto helper_missing
if not exist "%SERVER%" goto helper_missing

rem Prefer an installed Python launcher; search only PATH, not the current directory.
for /f "delims=" %%P in ('where.exe $PATH:py.exe 2^>nul') do call :probe_py "%%P"
for /f "delims=" %%P in ('where.exe $PATH:python.exe 2^>nul') do call :probe_python "%%P"
rem Existing project Python environment also works outside a developer terminal.
if not defined PY_EXE call :probe_python "%USERPROFILE%\graphify-op22-venv\Scripts\python.exe"
if not defined PY_EXE call :probe_python "%ROOT%\.venv\Scripts\python.exe"
if not defined PY_EXE goto python_missing

rem This short-lived process reuses or starts one hidden loopback helper.
"%PY_EXE%" %PY_MODE% -B "%LAUNCHER%" --repo-root "%ROOT%"
if errorlevel 1 goto helper_failed
exit /b 0

:probe_py
if defined PY_EXE exit /b 0
if not exist "%~1" exit /b 0
if /i "%~dp1"=="%LOCALAPPDATA%\Microsoft\WindowsApps\" exit /b 0
"%~1" -3 -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
if errorlevel 1 exit /b 0
set "PY_EXE=%~1"
set "PY_MODE=-3"
exit /b 0

:probe_python
if defined PY_EXE exit /b 0
if not exist "%~1" exit /b 0
if /i "%~dp1"=="%LOCALAPPDATA%\Microsoft\WindowsApps\" exit /b 0
"%~1" -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
if errorlevel 1 exit /b 0
set "PY_EXE=%~1"
set "PY_MODE="
exit /b 0

:python_missing
echo Python 3.10 or later was not found. Disk save is unavailable.
goto manual

:helper_missing
echo The local report helper is missing. Disk save is unavailable.
goto manual

:helper_failed
echo The local report helper did not start or could not open the browser.
echo See the error above. Disk save may be unavailable.
goto manual

:manual
echo.
echo You can open guide\index.html directly for offline browsing and manual export.
echo Exported reports must be copied to guide\user-reports\ yourself.
echo For old file-based reports, open that same file URL in the original browser profile and export.
echo.
choice /C YN /N /M "Open the offline guide now? [Y/N] "
if errorlevel 2 exit /b 1
if not errorlevel 1 exit /b 1
start "" "%GUIDE%"
exit /b 0
