# 🗂️ Complete Files, Folders & Actions Directory Map

This document provides a comprehensive inventory of every directory, script, configuration file, and document in the **Zyphuel Autonomous Watchdog** project.

---

## 1. Directory Structure Overview

```
d:\Games\New folder-web\work\
├── .github/
│   └── workflows/
│       └── zyphuel_cloud_monitor.yml   # Hourly (24/day) scheduled cloud watchdog on GitHub Actions
├── docs/                               # Comprehensive Documentation Suite
│   ├── INDEX.md                        # Master documentation table of contents
│   ├── SYSTEM_ARCHITECTURE.md          # Architecture, data flow & subsystem specs
│   ├── SEARCH_ENGINE_86400.md          # 86,400 daily search engine & 3,600 milestone logic
│   ├── EMAIL_NOTIFICATION_SYSTEM.md    # 24 emails/day schedule, MP4 video & HTML dashboard specs
│   ├── BROWSER_INSPECTOR.md            # Playwright browser inspection & pure brand search
│   ├── WINDOWS_AUTOMATION.md           # Task Scheduler (60-min) & batch script automation
│   ├── RENDER_DEPLOYMENT.md            # 24/7 Render cloud deployment guide
│   └── FILES_AND_FOLDERS_MAP.md        # (This file) Complete file & folder directory map
├── proof_screenshots/                  # Local storage of timestamped PNG screenshots
├── proof_videos/                       # Local storage of MP4 videos, WEBM recordings & animated GIF preview
├── .env                                # Local SMTP credentials & environment variables
├── .env.example                        # Template environment variables file
├── .gitignore                          # Git ignored patterns (logs, video blobs, screenshots)
├── Dockerfile                          # Cloud Docker container for Render with Chromium & Python
├── render.yaml                         # Render Cloud Blueprint specification
├── browser_inspector.py                # Playwright Chromium homepage & brand search inspector
├── config.py                           # Central configuration & master constants (24 emails/day)
├── email_notifier.py                   # Executive HTML email builder (multipart/related) & SMTP SSL dispatcher
├── monitor_state.json                  # Real-time JSON state tracking searches & emails
├── PROJECT_MEMORY.md                   # Immutable golden directives & memory rules
├── README.md                           # Master user-facing repository readme
├── requirements.txt                    # Python library dependencies (playwright, aiohttp, Pillow, imageio-ffmpeg)
├── search_engine_promoter.py           # 24/7 Non-stop 86,400 search engine, MP4 converter & GIF generator
├── zyphuel_auto_monitor.py             # Daemon orchestrator & command-line dispatcher
├── zyphuel_load_test.py                # Concurrency & latency load testing tool
├── check_watchdog_status.bat           # 1-Click Windows status & state inspector
├── start_zyphuel_247_nonstop.bat       # 1-Click interactive engine launcher
├── setup_windows_service.bat           # 1-Click Task Scheduler registration script (60-min interval)
└── github.bat                          # Permanently fixed 1-Click Git commit & push automation script
```

---

## 2. File-by-File Technical Specification

### Python Core Files

#### 1. [`config.py`](file:///d:/Games/New%20folder-web/work/config.py)
* **Purpose**: Master configuration file containing all system constants.
* **Key Variables**:
  - `PRIMARY_SEARCH_KEYWORD = "Zyphuel"`: The strict brand keyword searched everywhere (all internal website routes removed).
  - `SEARCH_TARGET_PER_DAY = 86400`: Targeted searches per 24 hours.
  - `SEARCHES_PER_EMAIL_MILESTONE = 3600`: Search threshold for sending a detailed email report (every 1 hour).
  - `MILESTONES_PER_DAY = 24`: Number of 3,600 search milestones per day ($86,400 \div 3,600$).
  - `DAILY_EMAIL_TARGET = 24`: Total emails delivered daily (1 every hour).
  - `MAX_EMAILS_PER_DAY = 28`: Strict safety cap against runaway loops.
  - `INTERVAL_SECONDS = 3600`: Time interval (1 hour / 60 minutes) between inspections.
  - `SEO_SEARCH_ENGINES`: Array of 12 search engine URL templates.
  - `BROWSER_PROFILES`: Array of 12 realistic browser User-Agents and client hints.

#### 2. [`search_engine_promoter.py`](file:///d:/Games/New%20folder-web/work/search_engine_promoter.py)
* **Purpose**: The core continuous search engine promoting `'Zyphuel'` 24/7 non-stop.
* **Key Components**:
  - `ZyphuelNonStopSearchEngine`: Async search engine pacing 1 search/second.
  - `execute_single_search(session)`: Dispatches a query strictly for `'Zyphuel'` to a rotating search engine with browser spoofing and a 60% organic click-through rate to the homepage.
  - `convert_webm_to_mp4(webm_path)`: Converts Playwright `.webm` recordings into H.264 `.mp4` (`+faststart`) via `imageio-ffmpeg` so videos play natively in Gmail without error.
  - `generate_animated_proof_gif(screenshot_paths)`: Compiles sequential screenshots into `proof_video_preview.gif` via Pillow for direct inline display in the email body.
  - `run_continuous_loop()`: 24/7 non-stop loop that tracks search volume, flushes to `monitor_state.json`, and triggers milestone emails every 3,600 searches.

#### 3. [`email_notifier.py`](file:///d:/Games/New%20folder-web/work/email_notifier.py)
* **Purpose**: Executive HTML report generator and SMTP delivery engine.
* **Key Components**:
  - `build_html_report(...)`: Compiles high-impact HTML containing the 3,600 Milestone Dashboard, inline animated GIF storyboard, progress bar, search engine chips, browser profile chips, and homepage health table.
  - `dispatch_email_report(...)`: Uses RFC 2387 `multipart/related` MIME structure so inline CID images (`cid:proof_video_preview` and screenshots) render inside the email body, attaches the playable `.mp4` video recording (up to 18 MB), enforces `emails_sent_today < 28`, and transmits via `smtp.gmail.com:465` (SSL) with fallback to `587` (STARTTLS).

#### 4. [`zyphuel_auto_monitor.py`](file:///d:/Games/New%20folder-web/work/zyphuel_auto_monitor.py)
* **Purpose**: Orchestrator entry point supporting multiple execution modes.
* **Modes**:
  - `--single-run`: Runs one full search & homepage inspection, captures fresh proof, dispatches email, and exits.
  - `--search-only`: Runs the 24/7 non-stop 86,400 search engine.
  - `--daemon`: Runs both the non-stop search engine in the background and the 1-hour scheduled watchdog inspection (24 emails/day).

#### 5. [`browser_inspector.py`](file:///d:/Games/New%20folder-web/work/browser_inspector.py)
* **Purpose**: Streamlined Playwright Chromium automation engine focusing strictly on `'Zyphuel'` brand search and homepage verification.

#### 6. [`zyphuel_load_test.py`](file:///d:/Games/New%20folder-web/work/zyphuel_load_test.py)
* **Purpose**: Asynchronous load testing and latency benchmarking tool focusing strictly on `'Zyphuel'` queries.
