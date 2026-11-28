
@echo off
title Sort to Sell Mudae Characters

echo ================================
echo   Sort to Sell Mudae Characters
echo ================================
echo.

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Python is not installed!
    echo Download it from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Checking dependencies...

python -m pip install selenium pillow requests

if %errorlevel% neq 0 (
    echo.
    echo Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo Starting script...
echo.

python main.py

echo.
echo Script finished.
pause
