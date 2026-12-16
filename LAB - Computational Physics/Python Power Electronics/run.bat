@echo off
cd /d "%~dp0simulator_interface"
start "" /b cmd /c "timeout /t 4 >nul & start http://127.0.0.1:8000/"
..\.venv\Scripts\python manage.py runserver
pause
