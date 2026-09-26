@echo off
:: ==============================================================================
:: Register Zyphuel Watchdog in Windows Task Scheduler
:: Runs automatically in background every 18 minutes (80 times/day) when PC is on
:: ==============================================================================
echo [i] Registering Zyphuel Watchdog Task...

set TASK_NAME=ZyphuelAutonomousWatchdog
set SCRIPT_DIR=%~dp0
set PYTHON_EXE=python.exe

powershell -NoProfile -ExecutionPolicy Bypass -Command "$action = New-ScheduledTaskAction -Execute 'python.exe' -Argument 'zyphuel_auto_monitor.py --single-run' -WorkingDirectory '%SCRIPT_DIR%'; $trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 18); $settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -MultipleInstances IgnoreNew; Register-ScheduledTask -TaskName '%TASK_NAME%' -Action $action -Trigger $trigger -Settings $settings -Force"

if %ERRORLEVEL% equ 0 (
    echo [OK] Windows Scheduled Task successfully registered!
    echo [i] Task Name : %TASK_NAME%
    echo [i] Schedule  : Runs every 18 minutes (80x / day)
    echo [i] To delete : schtasks /delete /tn "%TASK_NAME%" /f
) else (
    echo [!] Failed to register task. Make sure you run this script as Administrator.
)

pause
