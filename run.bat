
@echo off
title Sort to Sell Mudae Characters

echo ================================
echo   Sort to Sell Mudae Characters
echo ================================
echo.

set "PYTHON="

where python >nul 2>nul
if %errorlevel% equ 0 (
    set "PYTHON=python"
) else (
    where py >nul 2>nul
    if %errorlevel% equ 0 (
        set "PYTHON=py"
    )
)

if not defined PYTHON (
    echo Python is not installed!
    echo Download it from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Using %PYTHON%
echo.
echo Checking dependencies...

%PYTHON% -m pip install selenium pillow requests

if %errorlevel% neq 0 (
    echo.
    echo Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo Starting script...
echo.

%PYTHON% main.py

echo.
echo Script finished.
pause
