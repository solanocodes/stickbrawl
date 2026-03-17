@echo off
title Stick Brawl
cd /d "%~dp0"

python --version >nul 2>nul
if %errorlevel% neq 0 (
    echo Python not found! Download from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during install!
    pause & exit /b 1
)

python -c "import pygame" >nul 2>nul
if %errorlevel% neq 0 (
    echo Installing pygame...
    python -m pip install pygame websockets
)

python game.py
if %errorlevel% neq 0 ( pause )
