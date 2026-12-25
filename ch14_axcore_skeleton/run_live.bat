@echo off
setlocal
cd /d "%~dp0"
REM axcore live LLM check (Windows). Usage:
REM   run_live.bat                       default: openai:gpt-6-luna
REM   run_live.bat provider:model        pick another model

set "MODEL=%~1"
if "%MODEL%"=="" set "MODEL=openai:gpt-6-luna"

echo [1/4] Finding Python
set "PYEXE="
py -3 -c "import sys" >nul 2>&1 && set "PYEXE=py -3"
if not defined PYEXE python -c "import sys" >nul 2>&1 && set "PYEXE=python"
if not defined PYEXE (
  echo     Python not found. Install it from python.org or make sure "py" or "python" is on PATH.
  goto end
)
echo     Using: %PYEXE%

echo [2/4] Preparing virtual environment .venv_live
if not exist ".venv_live\Scripts\python.exe" %PYEXE% -m venv .venv_live
if not exist ".venv_live\Scripts\python.exe" (
  echo     Could not create .venv_live
  goto end
)
set "VPY=.venv_live\Scripts\python.exe"

echo [3/4] Checking axcore_proj
if exist "axcore_proj\axcore" goto have_proj
if not exist "axcore_skeleton.zip" (
  echo     axcore_skeleton.zip is missing in this folder.
  goto end
)
"%VPY%" -c "import zipfile; zipfile.ZipFile('axcore_skeleton.zip').extractall('.')"
if not exist "axcore_proj\axcore" (
  echo     Could not extract axcore_skeleton.zip
  goto end
)
:have_proj

echo [4/4] Installing packages and running %MODEL%
"%VPY%" -m pip install -q --upgrade pip
"%VPY%" -m pip install -q -r axcore_proj\requirements.txt
if errorlevel 1 (
  echo     pip install failed. Check the network and try again.
  goto end
)
set "PYTHONIOENCODING=utf-8"
"%VPY%" live_check.py %MODEL%

echo.
echo Done. Open live_report.md and live_report.json in this folder.

:end
endlocal
pause
