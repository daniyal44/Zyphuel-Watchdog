@echo off
title Zyphuel 24/7 Non-Stop 86,400 Search Engine
color 0A

echo ==============================================================
echo   ⚡ ZYPHUEL 24/7 NON-STOP 86,400 SEARCH ENGINE LAUNCHER
echo ==============================================================
echo [i] Target Searches : 86,400 Searches / Day (1 per second non-stop)
echo [i] Search Query    : STRICTLY 'Zyphuel'
echo [i] Multi-Engine    : Google, Bing, DuckDuckGo, Yahoo, Ecosia, Brave, Startpage, Baidu, Yandex
echo [i] Multi-Browser   : Chrome, Edge, Firefox, Safari, Opera GX, Brave, Samsung Internet
echo [i] Email Budget    : STRICTLY 10-15 Emails Received Daily (every 2 hours)
echo ==============================================================
echo.

set SCRIPT_DIR=%~dp0
set PYTHON_EXE=C:\Python314\python.exe

if not exist "%PYTHON_EXE%" (
    set PYTHON_EXE=python
)

echo [1] Press 1 to run FULL 24/7 DAEMON (86,400 Searches/Day + Scheduled 12 Emails/Day)
echo [2] Press 2 to run ONLY the 86,400 Non-Stop Search Engine (Silent Searches Only)
echo [3] Press 3 to run a SINGLE Watchdog Inspection and Send Email Proof Now
echo.
set /p CHOICE="Select mode (1, 2, or 3) [Default 1]: "
if "%CHOICE%"=="" set CHOICE=1

if "%CHOICE%"=="1" (
    echo.
    echo [*] Starting Zyphuel 24/7 Full Daemon...
    "%PYTHON_EXE%" "%SCRIPT_DIR%zyphuel_auto_monitor.py" --daemon
) else if "%CHOICE%"=="2" (
    echo.
    echo [*] Starting Zyphuel 86,400 Search Engine (Non-Stop)...
    "%PYTHON_EXE%" "%SCRIPT_DIR%zyphuel_auto_monitor.py" --search-only
) else if "%CHOICE%"=="3" (
    echo.
    echo [*] Running Single Inspection Cycle with Email Proof...
    "%PYTHON_EXE%" "%SCRIPT_DIR%zyphuel_auto_monitor.py" --single-run
) else (
    echo [!] Invalid selection. Exiting.
)

pause
