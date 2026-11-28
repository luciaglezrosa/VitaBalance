@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe py -m venv .venv
if errorlevel 1 goto error
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto error
if not exist .env copy .env.example .env
notepad .env
.venv\Scripts\python.exe -m app.ingesta
if errorlevel 1 goto error
echo Abre http://127.0.0.1:8000 en el navegador.
.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
:error
pause
