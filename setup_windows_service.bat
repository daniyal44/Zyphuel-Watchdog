@echo off
:: ==============================================================================
:: Register Zyphuel Watchdog and 86,400 Search Engine in Windows Task Scheduler
:: 1. Watchdog Inspection: Runs every 120 minutes (12 times/day) -> Strictly 10-15 emails/day
:: 2. 86,400 Search Engine: Runs continuously non-stop (1 search/sec for Zyphuel)
:: Runs 100% silently via pythonw.exe in background
:: ==============================================================================
echo ==============================================================
echo  REGISTERING ZYPHUEL 86,400 SEARCHES AND WATCHDOG TASKS
echo ==============================================================
echo.

set WATCHDOG_TASK=ZyphuelAutonomousWatchdog
set SEARCH_TASK=Zyphuel86400SearchEngine
set PYTHONW_EXE=C:\Python314\pythonw.exe
set SCRIPT_DIR=%~dp0

:: 1. Register 120-minute inspection task (12 emails per day, strictly within 10-15 limit)
echo [1/2] Registering Watchdog Inspection (every 2 hours = 12 emails/day)...
schtasks /create /sc MINUTE /mo 120 /tn "%WATCHDOG_TASK%" /tr "\"%PYTHONW_EXE%\" \"%SCRIPT_DIR%zyphuel_auto_monitor.py\" --single-run" /f

:: 2. Register continuous 86,400 search engine (starts on logon, runs 24/7 non-stop)
echo [2/2] Registering 24/7 Non-Stop 86,400 Search Engine (1 search/sec for Zyphuel)...
schtasks /create /sc ONLOGON /tn "%SEARCH_TASK%" /tr "\"%PYTHONW_EXE%\" \"%SCRIPT_DIR%zyphuel_auto_monitor.py\" --search-only" /f

if %ERRORLEVEL% equ 0 (
    echo.
    echo ==============================================================
    echo  [OK] Windows Scheduled Tasks successfully registered!
    echo ==============================================================
    echo [i] Watchdog Task : %WATCHDOG_TASK% (Runs every 120 mins = 12 emails/day)
    echo [i] Search Task   : %SEARCH_TASK% (Runs 24/7 non-stop: 86,400 searches/day)
    echo [i] Target Query  : STRICTLY 'Zyphuel'
    echo [i] Mode          : 100%% Silent in background (pythonw.exe)
    echo [i] Check Status  : schtasks /query /tn "%WATCHDOG_TASK%"
    echo.
) else (
    echo.
    echo [!] Failed to register tasks. Please verify permissions.
)

pause

