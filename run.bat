
@echo off
title Sort to Sell Mudae Characters

echo ================================
echo   Sort to Sell Mudae Characters
echo ================================
echo.

REM Check Python Launcher
py --version >nul 2>&1

if errorlevel 1 (
    echo Python is not installed!
    echo Download it from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Python detected:
py --version

echo.
echo Installing dependencies...

py -m pip install selenium pillow requests

if errorlevel 1 (
    echo.
    echo Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo Starting script...
echo.

py main.py

echo.
echo Script finished.
pause
