@echo off
:: ==============================================================================
:: Register Zyphuel Watchdog in Windows Task Scheduler
:: Runs automatically in background every 18 minutes (80 times/day) when PC is on
:: Runs silently via pythonw.exe without any annoying console popups
:: ==============================================================================
echo [i] Registering Zyphuel Autonomous Watchdog Task...

set TASK_NAME=ZyphuelAutonomousWatchdog
set PYTHONW_EXE=C:\Python314\pythonw.exe
set SCRIPT_PATH=%~dp0zyphuel_auto_monitor.py

schtasks /create /sc MINUTE /mo 18 /tn "%TASK_NAME%" /tr "\"%PYTHONW_EXE%\" \"%SCRIPT_PATH%\" --single-run" /f

if %ERRORLEVEL% equ 0 (
    echo.
    echo ==============================================================
    echo  [OK] Windows Scheduled Task successfully registered!
    echo ==============================================================
    echo [i] Task Name : %TASK_NAME%
    echo [i] Schedule  : Runs every 18 minutes (80x / day)
    echo [i] Mode      : 100%% Silent in background (pythonw.exe)
    echo [i] Check     : schtasks /query /tn "%TASK_NAME%"
    echo [i] To delete : schtasks /delete /tn "%TASK_NAME%" /f
    echo.
) else (
    echo.
    echo [!] Failed to register task. Please verify pythonw path.
)

pause
