@echo off
title Zyphuel 86,400 Searches AND Watchdog Status
echo ==============================================================
echo        ZYPHUEL 86,400 SEARCHES AND WATCHDOG STATUS CHECKER
echo ==============================================================
echo.

echo [1/2] Checking Watchdog Task (12 Emails/Day Schedule):
schtasks /query /tn "ZyphuelAutonomousWatchdog" /fo LIST /v 2>nul
if %ERRORLEVEL% neq 0 (
    echo [!] Scheduled task "ZyphuelAutonomousWatchdog" is NOT registered.
    echo [i] Run setup_windows_service.bat to register it.
)

echo.
echo [2/2] Checking 86,400 Non-Stop Search Engine Task:
schtasks /query /tn "Zyphuel86400SearchEngine" /fo LIST /v 2>nul
if %ERRORLEVEL% neq 0 (
    echo [!] Scheduled task "Zyphuel86400SearchEngine" is NOT registered.
    echo [i] Run setup_windows_service.bat to register it.
)

echo.
echo ==============================================================
echo Live Monitor State (monitor_state.json):
echo ==============================================================
if exist "%~dp0monitor_state.json" (
    type "%~dp0monitor_state.json"
) else (
    echo No state file found yet.
)

echo.
echo.
pause

