
@echo off
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo No se encontro el entorno virtual.
    echo Ejecuta primero: python -m venv .venv
    pause
    exit /b 1
)

".venv\Scripts\python.exe" agente_basico.py

pause
