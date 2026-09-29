@echo off
title Zyphuel Autonomous Watchdog Status
echo ==============================================================
echo        ZYPHUEL AUTONOMOUS WATCHDOG STATUS CHECKER
echo ==============================================================
echo.

schtasks /query /tn "ZyphuelAutonomousWatchdog" /fo LIST /v 2>nul
if %ERRORLEVEL% neq 0 (
    echo [!] Scheduled task "ZyphuelAutonomousWatchdog" is NOT currently registered.
    echo [i] Run setup_windows_service.bat to register it.
)

echo.
echo ==============================================================
echo Recent Monitor State:
echo ==============================================================
if exist "%~dp0monitor_state.json" (
    type "%~dp0monitor_state.json"
) else (
    echo No state file found yet.
)

echo.
echo.
pause
