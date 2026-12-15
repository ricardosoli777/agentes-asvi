@echo off
title Agentes ASVI - Worker Local (porta 8765)
cd /d "%~dp0"
echo ========================================================
echo   AGENTES ASVI - WORKER LOCAL (http://localhost:8765)
echo   Mantenha esta janela aberta (pode minimizar).
echo ========================================================
python "%~dp0worker\server.py"
echo.
echo [AVISO] O worker parou. Pressione qualquer tecla para fechar...
pause
