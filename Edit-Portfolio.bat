@echo off
rem Double-click: starts the portfolio server and opens the editor login page.
cd /d "%~dp0"
if exist venv\Scripts\activate.bat call venv\Scripts\activate.bat
start "Portfolio server" /min cmd /c "python manage.py runserver"
timeout /t 3 >nul
start "" http://127.0.0.1:8000/login/
