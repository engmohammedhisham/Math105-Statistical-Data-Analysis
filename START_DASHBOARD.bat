@echo off
setlocal
cd /d "%~dp0"

echo Starting Math 105 Integrated Dashboard V3...
echo.

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "import joblib, pandas, sklearn" >nul 2>&1
    if not errorlevel 1 (
        ".venv\Scripts\python.exe" scripts\dashboard_server.py
        goto :end
    )
)

py -3.13 scripts\dashboard_server.py

:end
pause
