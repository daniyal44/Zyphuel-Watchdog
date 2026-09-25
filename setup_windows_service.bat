@echo off
:: ==============================================================================
:: Register Zyphuel Watchdog in Windows Task Scheduler
:: Runs automatically in background every 18 minutes (80 times/day) when PC is on
:: ==============================================================================
echo [i] Registering Zyphuel Watchdog Task...

set TASK_NAME=ZyphuelAutonomousWatchdog
set SCRIPT_DIR=%~dp0
set PYTHON_EXE=python.exe

schtasks /create /tn "%TASK_NAME%" /tr "\"%PYTHON_EXE%\" \"%SCRIPT_DIR%zyphuel_auto_monitor.py\" --single-run" /sc minute /mo 18 /f

if %ERRORLEVEL% equ 0 (
    echo [OK] Windows Scheduled Task successfully registered!
    echo [i] Task Name : %TASK_NAME%
    echo [i] Schedule  : Runs every 18 minutes (80x / day)
    echo [i] To delete : schtasks /delete /tn "%TASK_NAME%" /f
) else (
    echo [!] Failed to register task. Make sure you run this script as Administrator.
)

pause
