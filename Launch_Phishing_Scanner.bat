@echo off
title Launch ML Phishing URL & Email Scanner
echo ==========================================================================
echo  LAUNCHING ML PHISHING SCANNER
echo ==========================================================================
cd /d "%~dp0python-phishing-url-detection-master\python-phishing-url-detection-master"
echo Starting Phishing Scanner on http://127.0.0.1:5001 ...
python app.py
pause
