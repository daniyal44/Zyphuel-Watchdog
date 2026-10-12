# 🖥️ Windows Automation, Task Scheduler & Batch Scripts

## 1. Overview
The system runs natively on Windows 11 as a resilient background service. It uses the Windows Task Scheduler and silent execution via `pythonw.exe` to run 24/7 without terminal windows popping up, even when on battery power or waking from sleep.

---

## 2. Windows Scheduled Tasks

The system registers two synchronized tasks via [`setup_windows_service.bat`](file:///d:/Games/New%20folder-web/work/setup_windows_service.bat):

### Task 1: `\ZyphuelAutonomousWatchdog`
* **Trigger**: Every **60 minutes (1 hour)** (`PT1H`).
* **Power & Sleep Policies**:
  - `DisallowStartIfOnBatteries = $false` (runs even on laptop battery power)
  - `StopIfGoingOnBatteries = $false` (does not stop if unplugged)
  - `StartWhenAvailable = $true` (runs immediately if a scheduled run was missed while asleep/off)
  - `WakeToRun = $true` (wakes computer to execute)
* **Action**: `"C:\Python314\pythonw.exe" "d:\Games\New folder-web\work\zyphuel_auto_monitor.py" --single-run`
* **Purpose**: Performs the live `'Zyphuel'` search session, captures fresh proof screenshots, generates the inline animated GIF and playable `.mp4` video, and dispatches the hourly milestone email report.
* **Output**: **Exactly 24 emails per day** ($24\text{ hours} \div 1\text{ hour} = 24$).

### Task 2: `\Zyphuel86400SearchEngine`
* **Trigger**: Starts on user logon (`ONLOGON`) with `DisallowStartIfOnBatteries = $false` and `StartWhenAvailable = $true`.
* **Action**: `"C:\Python314\pythonw.exe" "d:\Games\New folder-web\work\zyphuel_auto_monitor.py" --search-only`
* **Purpose**: Runs the 24/7 non-stop 86,400 daily search loop (1 search/sec strictly for `'Zyphuel'`).
* **Self-Contained Trigger**: Detects every 3,600 searches completed and triggers milestone email dispatch.

---

## 3. Batch Script Inventory

| Batch Script | Description & Usage |
|---|---|
| [`check_watchdog_status.bat`](file:///d:/Games/New%20folder-web/work/check_watchdog_status.bat) | Queries Windows Task Scheduler for both tasks, displays their Next Run Time and Last Result, and dumps the current [`monitor_state.json`](file:///d:/Games/New%20folder-web/work/monitor_state.json) file. |
| [`start_zyphuel_247_nonstop.bat`](file:///d:/Games/New%20folder-web/work/start_zyphuel_247_nonstop.bat) | Interactive console menu offering 3 launch modes: (1) Full 24/7 Daemon, (2) Non-stop Search Engine only, (3) Single inspection cycle with immediate email proof. |
| [`setup_windows_service.bat`](file:///d:/Games/New%20folder-web/work/setup_windows_service.bat) | Registers both `\ZyphuelAutonomousWatchdog` (every 60 mins) and `\Zyphuel86400SearchEngine` into Windows Task Scheduler and applies PowerShell battery/wake policies. |
| [`github.bat`](file:///d:/Games/New%20folder-web/work/github.bat) | Permanently fixed 1-Click Git synchronization script: auto-switches to repo directory, self-heals stuck git locks/rebases, stages all changes (`git add -A`), commits, and executes a 3-tier conflict-free push to `origin/main`. |

---

## 4. Useful Management Commands

### Query Status (PowerShell)
```powershell
Get-ScheduledTask -TaskName 'Zyphuel*' | Format-Table TaskName, State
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
