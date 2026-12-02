@echo off
title Launch CyberSentinel SOC
echo ==========================================================================
echo  LAUNCHING CYBERSENTINEL SOC (UNIFIED DEFENSE COMMAND)
echo ==========================================================================
cd /d "%~dp0CyberSentinel-SOC"
echo Starting Security Operations Center on http://localhost:8501 ...
python -m streamlit run app.py --server.port 8501
pause
