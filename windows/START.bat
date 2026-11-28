@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (echo Run INSTALL.bat first. & pause & exit /b 1)
where ffmpeg >nul 2>&1 || (echo FFmpeg not found. Restart Windows or install FFmpeg. & pause & exit /b 1)
echo Checking GitHub for updates...
.venv\Scripts\python.exe windows\updater.py
start "" http://127.0.0.1:8080
.venv\Scripts\python.exe app.py
pause
