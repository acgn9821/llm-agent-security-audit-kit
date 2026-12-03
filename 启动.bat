@echo off
chcp 65001 >nul
cd /d "%~dp0"
title LLM Agent Security Audit - Prompt Runner

rem Prefer a local Python install; fall back to python on PATH.
set "PYEXE=python"
if exist "D:\python.exe" set "PYEXE=D:\python.exe"
if not exist "D:\python.exe" if exist "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
if not exist "D:\python.exe" if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "D:\python.exe" if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"

"%PYEXE%" -c "import sys" >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python not found. Install Python 3.9+ and tick Add to PATH,
    echo         or edit PYEXE at the top of this .bat file.
    pause
    exit /b 1
)

"%PYEXE%" runner.py
echo.
pause
