@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
    echo Pierwsze uruchomienie - instaluje potrzebne rzeczy, chwile to potrwa...
    where py >nul 2>nul && (py -m venv .venv) || (python -m venv .venv)
)
if not exist .venv\Scripts\python.exe (
    echo.
    echo Nie znaleziono Pythona. Zainstaluj go z https://www.python.org/downloads/
    echo i przy instalacji zaznacz "Add python.exe to PATH". Potem uruchom start.bat jeszcze raz.
    pause
    exit /b 1
)
.venv\Scripts\python -m pip install -q -r requirements.txt
.venv\Scripts\python agent.py
pause
