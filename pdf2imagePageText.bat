@echo off
chcp 65001 >nul
setlocal

rem Simple launcher for pdf2imagetext.py in .venv_pdfextract
rem Usage: pdf2imagetext.bat "C:\full\path\file.pdf"

set "SCRIPT_DIR=%~dp0"
set "PYTHON=%SCRIPT_DIR%.venv_pdfextract\Scripts\python.exe"
set "PY_SCRIPT=%SCRIPT_DIR%pdf2imagetext.py"

echo PYTHON    =%PYTHON%
echo PY_SCRIPT =%PY_SCRIPT%

if not exist "%PYTHON%" (
    echo [ERR] Python not found: "%PYTHON%"
    pause
    exit /b 1
)

if not exist "%PY_SCRIPT%" (
    echo [ERR] Script not found: "%PY_SCRIPT%"
    pause
    exit /b 1
)

if "%~1"=="" (
    echo Usage: %~nx0 "path\to\file.pdf"
    pause
    exit /b 1
)

echo [INFO] Processing "%~1"
"%PYTHON%" "%PY_SCRIPT%" "%~1"
set "EXIT_CODE=%ERRORLEVEL%"
echo.
pause
exit /b %EXIT_CODE%
