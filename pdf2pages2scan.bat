@echo off
chcp 65001 >nul
setlocal

rem Simple launcher for pdf2imagetext.py in .venv_pdfextract
rem Usage: pdf2imagetext.bat "C:\full\path\file.pdf"

set "SCRIPT_DIR=%~dp0"
set "PYTHON=%SCRIPT_DIR%.venv_pdfextract\Scripts\python.exe"
set "PY_SCRIPT=%SCRIPT_DIR%pdf2imagetext.py"

set "PY_FLAGS=--no-embedded --no-text --pages_scan2foto"

echo PYTHON    =%PYTHON%
echo PY_SCRIPT =%PY_SCRIPT%
echo [INFO] PY_FLAGS: [%PY_FLAGS%]

if not exist "%PYTHON%" (
    echo [ERROR] Python not found: "%PYTHON%"
    pause
    exit /b 1
)

if not exist "%PY_SCRIPT%" (
    echo [ERROR] Script not found: "%PY_SCRIPT%"
    pause
    exit /b 1
)

if "%~1"=="" (
    echo Usage: %~nx0 "path\to\file.pdf"
    pause
    exit /b 1
)

set "PY_CMD="%PY_SCRIPT%" "%~1" %PY_FLAGS%"
echo [INFO] PY_CMD: [%PY_CMD%]
echo [INFO] Processing "%~1"

@REM "%PYTHON%" "%PY_SCRIPT%" "%~1" %PY_FLAGS% %*
"%PYTHON%" %PY_CMD%

set "EXIT_CODE=%ERRORLEVEL%"
echo.
pause
exit /b %EXIT_CODE%
