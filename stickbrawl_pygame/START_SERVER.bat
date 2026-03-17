@echo off
title Stick Brawl Server
cd /d "%~dp0server"
pip install websockets -q
echo.
echo  Stick Brawl Relay Server
echo  ========================
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /i "IPv4"') do (set "IP=%%a" & goto :show)
:show
set IP=%IP: =%
echo  Your IP: %IP%
echo  Port: 8765
echo  Players connect to: ws://%IP%:8765
echo.
python server/server.py
pause
