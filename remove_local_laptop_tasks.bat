@echo off
title Remove Zyphuel Tasks From Laptop (100% Cloud Mode)
echo ==============================================================
echo   REMOVING ZYPHUEL TASKS & SCRIPTS FROM LAPTOP
echo   (100%% Cloud Server Execution Mode Active)
echo ==============================================================
echo.

echo [*] Removing Scheduled Tasks from Windows Task Scheduler...
schtasks /delete /tn "ZyphuelAutonomousWatchdog" /f 2>nul
schtasks /delete /tn "Zyphuel86400SearchEngine" /f 2>nul

echo [*] Terminating any background Python watchdog processes on laptop...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*zyphuel*' -and $_.Name -like 'python*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force; Write-Host '  [OK] Stopped PID:' $_.ProcessId }"

echo.
echo ==============================================================
echo  [OK] Laptop is 100%% clean! Zero background tasks/scripts.
echo  Execution runs strictly on cloud servers (GitHub Actions / Render).
echo ==============================================================
echo.
pause
