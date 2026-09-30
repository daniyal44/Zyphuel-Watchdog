# 🖥️ Windows Automation, Task Scheduler & Batch Scripts

## 1. Overview
The system runs natively on Windows 11 as a resilient background service. It uses the Windows Task Scheduler (`schtasks.exe`) and silent execution via `pythonw.exe` to run 24/7 without terminal windows popping up.

---

## 2. Windows Scheduled Tasks

The system registers two synchronized tasks via [`setup_windows_service.bat`](file:///d:/Games/New%20folder-web/work/setup_windows_service.bat):

### Task 1: `\ZyphuelAutonomousWatchdog`
* **Trigger**: Every 120 minutes (2 hours).
* **Action**: `"C:\Python314\pythonw.exe" "d:\Games\New folder-web\work\zyphuel_auto_monitor.py" --single-run`
* **Purpose**: Performs the full visual site inspection, captures fresh proof screenshots/videos, and dispatches the milestone email report.
* **Output**: Exactly 12 emails per day ($24\text{ hours} \div 2\text{ hours} = 12$).

### Task 2: `\Zyphuel86400SearchEngine`
* **Trigger**: Starts on user logon (`ONLOGON`) or on boot.
* **Action**: `"C:\Python314\pythonw.exe" "d:\Games\New folder-web\work\zyphuel_auto_monitor.py" --search-only`
* **Purpose**: Runs the 24/7 non-stop 86,400 daily search loop (1 search/sec for `'Zyphuel'`).
* **Self-Contained Trigger**: Detects every 7,200 searches completed and triggers state updates and milestone email dispatch.

---

## 3. Batch Script Inventory

| Batch Script | Description & Usage |
|---|---|
| [`check_watchdog_status.bat`](file:///d:/Games/New%20folder-web/work/check_watchdog_status.bat) | Queries Windows Task Scheduler for both tasks, displays their Next Run Time and Last Result, and dumps the current [`monitor_state.json`](file:///d:/Games/New%20folder-web/work/monitor_state.json) file. |
| [`start_zyphuel_247_nonstop.bat`](file:///d:/Games/New%20folder-web/work/start_zyphuel_247_nonstop.bat) | Interactive console menu offering 3 launch modes: (1) Full 24/7 Daemon, (2) Non-stop Search Engine only, (3) Single inspection cycle with immediate email proof. |
| [`setup_windows_service.bat`](file:///d:/Games/New%20folder-web/work/setup_windows_service.bat) | Registers both `\ZyphuelAutonomousWatchdog` and `\Zyphuel86400SearchEngine` into Windows Task Scheduler with correct parameters. |
| [`github.bat`](file:///d:/Games/New%20folder-web/work/github.bat) | 1-Click Git synchronization script: stages all changes (`git add -A`), creates an automated commit, and pushes to `origin/main`. |

---

## 4. Useful Management Commands

### Query Status
```cmd
schtasks /query /tn "ZyphuelAutonomousWatchdog" /fo LIST /v
schtasks /query /tn "Zyphuel86400SearchEngine" /fo LIST /v
```

### Manually Trigger a Run
```cmd
schtasks /run /tn "ZyphuelAutonomousWatchdog"
schtasks /run /tn "Zyphuel86400SearchEngine"
```

### Stop Running Tasks
```cmd
schtasks /end /tn "ZyphuelAutonomousWatchdog"
schtasks /end /tn "Zyphuel86400SearchEngine"
```
