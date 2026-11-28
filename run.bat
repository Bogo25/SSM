@echo off
title Sort to Sell Mudae Characters

echo ================================
echo   Sort to Sell Mudae Characters
echo ================================
echo.

REM Find Python executable
for /f "delims=" %%i in ('py -c "import sys; print(sys.executable)"') do set "PYTHON=%%i"

if not defined PYTHON (
    echo Could not locate Python!
    pause
    exit /b 1
)

echo Using: %PYTHON%
echo.

echo Installing dependencies...
"%PYTHON%" -m pip install selenium pillow requests

if errorlevel 1 (
    echo Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo Starting script...
echo.
clc


"%PYTHON%" main.py

echo.
echo Script finished.
pause
