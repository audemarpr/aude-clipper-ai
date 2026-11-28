@echo off
cd /d "%~dp0"
where py >nul 2>&1 || winget install -e --id Python.Python.3.11 --accept-package-agreements --accept-source-agreements
where ffmpeg >nul 2>&1 || winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements
py -3.11 -m venv .venv || goto fail
.venv\Scripts\python.exe -m pip install flask faster-whisper || goto fail
echo Installation complete. Open START.bat.
pause
exit /b 0
:fail
echo Installation failed. Send a screenshot.
pause
