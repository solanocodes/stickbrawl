@echo off
title Stick Brawl - Build EXE
cd /d "%~dp0"
echo Running build script...
py -3.12 build.py
if %errorlevel% neq 0 python build.py
pause
