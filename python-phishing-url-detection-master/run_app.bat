@echo off
title Launching python-phishing-url-detection-master
echo ==========================================================================
echo  AUTO-INSTALLER AND LAUNCHER: python-phishing-url-detection-master
echo ==========================================================================
cd /d "%~dp0"
echo.
echo [1/2] Checking and Installing Dependencies...
if exist requirements.txt (
    echo Installing Python packages from requirements.txt...
    python -m pip install -r requirements.txt --quiet --no-warn-script-location
)
echo.
echo [2/2] Launching Application...
echo ==========================================================================
python app.py
pause
