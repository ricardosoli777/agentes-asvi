@echo off
cd /d "%~dp0"
start "" /B pythonw.exe "%~dp0worker\server.py"
echo Agentes ASVI worker iniciado em http://localhost:8765 (IPv4+IPv6)
