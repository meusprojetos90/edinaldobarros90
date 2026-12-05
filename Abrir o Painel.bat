@echo off
cd /d "%~dp0"
python ferramentas\painel.py --abrir
if errorlevel 1 pause
