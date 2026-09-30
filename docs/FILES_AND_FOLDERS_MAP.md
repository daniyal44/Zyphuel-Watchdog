# 🗂️ Complete Files, Folders & Actions Directory Map

This document provides a comprehensive inventory of every directory, script, configuration file, and document in the **Zyphuel Autonomous Watchdog** project.

---

## 1. Directory Structure Overview

```
d:\Games\New folder-web\work\
├── .github/
│   └── workflows/
│       └── zyphuel_cloud_monitor.yml   # 2-hour scheduled cloud watchdog on GitHub Actions
├── docs/                               # Comprehensive Documentation Suite
│   ├── INDEX.md                        # Master documentation table of contents
│   ├── SYSTEM_ARCHITECTURE.md          # Architecture, data flow & subsystem specs
│   ├── SEARCH_ENGINE_86400.md          # 86,400 daily search engine & 7,200 milestone logic
│   ├── EMAIL_NOTIFICATION_SYSTEM.md    # 12 emails/day schedule & HTML dashboard specs
│   ├── BROWSER_INSPECTOR.md            # Playwright browser inspection & 22 routes
│   ├── WINDOWS_AUTOMATION.md           # Task Scheduler & batch script automation
│   ├── RENDER_DEPLOYMENT.md            # 24/7 Render cloud deployment guide
│   └── FILES_AND_FOLDERS_MAP.md        # (This file) Complete file & folder directory map
├── proof_screenshots/                  # Local storage of timestamped PNG screenshots
├── proof_videos/                       # Local storage of timestamped WEBM session recordings
├── .env                                # Local SMTP credentials & environment variables
├── .env.example                        # Template environment variables file
├── .gitignore                          # Git ignored patterns (logs, video blobs, state backups)
├── Dockerfile                          # Cloud Docker container for Render with Chromium & Python
├── render.yaml                         # Render Cloud Blueprint specification
├── browser_inspector.py                # Playwright Chromium browser inspection engine
├── config.py                           # Central configuration & master constants
├── email_notifier.py                   # Executive HTML email builder & SMTP SSL dispatcher
├── monitor_state.json                  # Real-time JSON state tracking searches & emails
├── PROJECT_MEMORY.md                   # Immutable golden directives & memory rules
├── README.md                           # Master user-facing repository readme
├── requirements.txt                    # Python library dependencies
├── search_engine_promoter.py           # 24/7 Non-stop 86,400 search engine & milestone detector
├── zyphuel_auto_monitor.py             # Daemon orchestrator & command-line dispatcher
├── zyphuel_load_test.py                # Concurrency & latency load testing tool
├── check_watchdog_status.bat           # 1-Click Windows status & state inspector
├── start_zyphuel_247_nonstop.bat       # 1-Click interactive engine launcher
├── setup_windows_service.bat           # 1-Click Task Scheduler registration script
└── github.bat                          # 1-Click Git commit & push automation script
```

---

## 2. File-by-File Technical Specification

### Python Core Files

#### 1. [`config.py`](file:///d:/Games/New%20folder-web/work/config.py)
* **Purpose**: Master configuration file containing all system constants.
* **Key Variables**:
  - `PRIMARY_SEARCH_KEYWORD = "Zyphuel"`: The strict brand keyword searched everywhere.
  - `SEARCH_TARGET_PER_DAY = 86400`: Targeted searches per 24 hours.
  - `SEARCHES_PER_EMAIL_MILESTONE = 7200`: Search threshold for sending a detailed email report.
  - `MILESTONES_PER_DAY = 12`: Number of 7,200 search milestones per day ($86,400 \div 7,200$).
  - `DAILY_EMAIL_TARGET = 12`: Total emails delivered daily (comfortably within 10–15).
  - `MAX_EMAILS_PER_DAY = 14`: Strict safety cap against inbox spam.
  - `INTERVAL_SECONDS = 7200`: Time interval (2 hours) between inspections.
  - `SEO_SEARCH_ENGINES`: Array of 12 search engine URL templates.
  - `BROWSER_PROFILES`: Array of 12 realistic browser User-Agents and client hints.
  - `PAGE_ROUTES`: Array of all 22 monitored website endpoints.

#### 2. [`search_engine_promoter.py`](file:///d:/Games/New%20folder-web/work/search_engine_promoter.py)
* **Purpose**: The core continuous search engine promoting `'Zyphuel'` 24/7 non-stop.
* **Key Components**:
  - `ZyphuelNonStopSearchEngine`: Async search engine pacing 1 search/second.
  - `execute_single_search(session)`: Dispatches a query to a rotating search engine with browser spoofing and a 60% organic click-through rate.
  - `run_continuous_loop()`: 24/7 non-stop loop that tracks search volume, flushes to `monitor_state.json`, and triggers milestone emails every 7,200 searches.
  - `run_batch(count)`: Utility to run fixed batches for quick verification.

#### 3. [`email_notifier.py`](file:///d:/Games/New%20folder-web/work/email_notifier.py)
* **Purpose**: Executive HTML report generator and SMTP delivery engine.
* **Key Components**:
  - `build_html_report(...)`: Compiles high-impact HTML containing the 7,200 Milestone Dashboard, progress bar, search engine chips, browser profile chips, and route health table.
  - `dispatch_email_report(...)`: Enforces the daily safety cap (`emails_sent_today < 14`), attaches key proof screenshots, and transmits via `smtp.gmail.com:465` (SSL) with fallback to `587` (STARTTLS).
  - Safety: Automatically strips heavy attachments if socket issues occur to ensure the user receives the report.

#### 4. [`zyphuel_auto_monitor.py`](file:///d:/Games/New%20folder-web/work/zyphuel_auto_monitor.py)
* **Purpose**: Orchestrator entry point supporting multiple execution modes.
* **Modes**:
  - `--single-run`: Runs one full site inspection, captures fresh proof, dispatches email, and exits.
  - `--search-only`: Runs the 24/7 non-stop 86,400 search engine in the foreground.
  - `--daemon`: Runs both the non-stop search engine in the background and the 2-hour scheduled watchdog inspection.

#### 5. [`browser_inspector.py`](file:///d:/Games/New%20folder-web/work/browser_inspector.py)
* **Purpose**: Playwright Chromium automation engine.
* **Key Components**:
  - Inspects all 22 live routes of `https://zyphuel.netlify.app`.
  - Simulates human stepped scrolling and reading dwell time (15–28 seconds).
  - Captures SERP screenshots and records full session videos.

#### 6. [`zyphuel_load_test.py`](file:///d:/Games/New%20folder-web/work/zyphuel_load_test.py)
* **Purpose**: Asynchronous load testing and latency benchmarking tool focusing strictly on `'Zyphuel'` queries.

---

### Batch Scripts (.bat)

#### 7. [`check_watchdog_status.bat`](file:///d:/Games/New%20folder-web/work/check_watchdog_status.bat)
* **Action**: Queries Windows Task Scheduler for `\ZyphuelAutonomousWatchdog` and `\Zyphuel86400SearchEngine`, then displays `monitor_state.json`.

#### 8. [`start_zyphuel_247_nonstop.bat`](file:///d:/Games/New%20folder-web/work/start_zyphuel_247_nonstop.bat)
* **Action**: Menu launcher allowing the user to select between Daemon mode, Search-Only mode, or Single Inspection mode.

#### 9. [`setup_windows_service.bat`](file:///d:/Games/New%20folder-web/work/setup_windows_service.bat)
* **Action**: Registers the background tasks in Windows Task Scheduler using `pythonw.exe`.

#### 10. [`github.bat`](file:///d:/Games/New%20folder-web/work/github.bat)
* **Action**: Automated Git staging, commit, and push to GitHub repository.

---

### Cloud & Deployment Files

#### 11. [`Dockerfile`](file:///d:/Games/New%20folder-web/work/Dockerfile)
* **Purpose**: Production Docker container specification for Render Web Services. Pre-installs Python 3.12-slim, Playwright Chromium headless browser, all required OS system dependencies, exposes port `10000`, and launches the continuous daemon.

#### 12. [`render.yaml`](file:///d:/Games/New%20folder-web/work/render.yaml)
* **Purpose**: Infrastructure-as-Code blueprint for Render. Configures the 100% Free Web Service, Oregon region, Docker environment, and SMTP configuration mappings.

#### 13. [`docs/RENDER_DEPLOYMENT.md`](file:///d:/Games/New%20folder-web/work/docs/RENDER_DEPLOYMENT.md)
* **Purpose**: Complete step-by-step setup guide for hosting the 24/7 daemon on Render's Free tier, complete with Uptime pinger setup to keep it running 24/7 even when the local laptop is powered down.

---

### Data & State Files

#### 14. [`monitor_state.json`](file:///d:/Games/New%20folder-web/work/monitor_state.json)
* **Purpose**: JSON state store tracking `searches_today`, `daily_search_target`, `emails_sent_today`, `engine_distribution`, and `browser_distribution`. Auto-resets daily at midnight.

#### 15. [`latest_email_proof.html`](file:///d:/Games/New%20folder-web/work/latest_email_proof.html)
* **Purpose**: Local standalone copy of the latest generated HTML report. Can be opened in any web browser without needing internet or SMTP.

---

### Folders

#### 16. `proof_screenshots/`
* Stores full-page PNG screenshots captured by the Playwright inspector (SERP proof, landing proof, dwell reading proof).

#### 17. `proof_videos/`
* Stores high-definition `.webm` session video recordings.

#### 18. `docs/`
* Houses the complete Markdown technical documentation suite.
