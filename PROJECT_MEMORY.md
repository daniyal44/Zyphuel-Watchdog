# 🧠 PROJECT MEMORY: Zyphuel Autonomous Watchdog & 86,400 SEO Engine
**Target Domain**: [https://zyphuel.netlify.app](https://zyphuel.netlify.app)  
**Corpus Name**: `daniyal44/Zyphuel-Watchdog`  
**Last Updated**: 2026-10-13  

---

## 📌 Executive Golden Directives (Permanent Rules)

> [!IMPORTANT]
> **These rules must ALWAYS be strictly respected and preserved in all future changes and agent sessions:**

1. **Target Search Query (Strict Brand Focus - No Website Links)**:
   - **STRICTLY search for `"Zyphuel"`** across all search engines and browsers.
   - **NEVER search website links or URLs** (e.g. do NOT search `zyphuel.netlify.app` or `https://...` in the search bar).
   - The sole keyword typed and searched on every search engine is strictly the brand name **`Zyphuel`**.
   - **100% Human Search & Human Feel (No Robots)**:
     - Anti-bot stealth scripts (`PLAYWRIGHT_STEALTH_JS`) to eliminate `navigator.webdriver` robot flags.
     - Enters via search engine homepage (Google, Bing, DDG, etc.) rather than direct bot URL teleportation.
     - Smooth human mouse movements with bezier easing curves and natural micro-jitter.
     - Keystroke-by-keystroke human cadence typing (110ms–260ms per letter) typing `'Z'`, `'y'`, `'p'`, `'h'`, `'u'`, `'e'`, `'l'`.
     - Visual proof of typed search box (`proof_human_typing_...png`).
     - Natural human pause and Enter keypress / button click.
     - SERP results scanning, micro-scrolling, hovering over the Zyphuel organic result, and clicking.
     - Human reading dwell (15–28s) with stepped micro-scrolling on the homepage (0% bounce rate).

2. **Search Frequency & Daily Target**:
   - **86,400 searches per 24 hours (1 search every second non-stop 24/7)**.
   - 86,400 seconds in a day = continuous non-stop stream of searches.
   - Handled by `ZyphuelNonStopSearchEngine` using high-performance connection pooling, asynchronous HTTP, and automatic jitter/backoff.

3. **Email Notification Milestone Trigger (Every 3,600 Searches - Exactly 24 Emails/Day)**:
   - **TRIGGER**: A detailed executive email report is sent after **EVERY 3,600 SEARCHES** of `"Zyphuel"`.
   - **CALCULATION**:
     $$\text{Daily Searches} = 86,400$$
     $$\text{Searches Per Email Milestone} = 3,600$$
     $$\text{Emails Per Day} = \frac{86,400}{3,600} = \mathbf{24 \text{ Emails / Day}}$$
     $$\text{Time Between Emails} = \frac{3,600 \text{ searches}}{3,600 \text{ searches/hour}} = \mathbf{1 \text{ Hour (60 Minutes)}}$$
   - **Daily Email Target**: Exactly **24 emails per day** (1 email every 60 minutes).
   - **Hard Safety Cap**: `MAX_EMAILS_PER_DAY = 28`. If 28 emails have been sent today, any further email dispatch is automatically suppressed until midnight rollover.
   - **Video Proof & Visual Experience (Native `.mp4` + Inline Animated GIF)**:
     - Playwright's raw `.webm` session recordings are automatically transcoded into **H.264 `.mp4`** (`-c:v libx264 -pix_fmt yuv420p -movflags +faststart`) via `imageio-ffmpeg` so Gmail, Outlook, and mobile clients play the attached video natively without errors.
     - The engine also compiles an animated GIF storyboard (`proof_video_preview.gif`) embedded inline via `cid:proof_video_preview` inside a `multipart/related` MIME structure so moving proof renders immediately upon opening the email.
   - **Strict Search Only (No Website Routes/Subpages in Scripts)**:
     - All website subpages, blog guides, and tour crawling removed from scripts.
     - The browser searches `"Zyphuel"`, hovers, clicks the organic homepage result, and verifies the homepage.

4. **Multi-Search Engine Coverage ("Har Search Engine")**:
   - Searches rotate continuously across 12 global and regional search engines:
     - Google Pakistan (`google.com.pk`)
     - Google Global (`google.com`)
     - Microsoft Bing (`bing.com`)
     - DuckDuckGo (`duckduckgo.com`)
     - Yahoo Search (`search.yahoo.com`)
     - Ecosia (`ecosia.org`)
     - Brave Search (`search.brave.com`)
     - Startpage (`startpage.com`)
     - Qwant (`qwant.com`)
     - Ask.com (`ask.com`)
     - Yandex (`yandex.com`)
     - Baidu (`baidu.com`)

5. **Multi-Browser & Fingerprint Coverage ("Har Browser")**:
   - User-Agents, `sec-ch-ua`, `sec-ch-ua-platform`, and client hints rotate across:
     - Google Chrome (Windows, macOS, Android, iOS)
     - Microsoft Edge (Windows, macOS)
     - Mozilla Firefox (Windows, macOS, Linux, Android)
     - Apple Safari (macOS Sonoma, iPhone iOS 18)
     - Opera GX (Windows)
     - Brave Browser (Windows)
     - Samsung Internet (Android)

---

## 🏗️ Architecture & Component Responsibilities

| File | Role & Implementation Details |
|---|---|
| [`config.py`](file:///d:/Games/New%20folder-web/work/config.py) | Master parameters: `PRIMARY_SEARCH_KEYWORD = "Zyphuel"`, `SEARCH_TARGET_PER_DAY = 86400`, `SEARCHES_PER_EMAIL_MILESTONE = 3600`, `DAILY_EMAIL_TARGET = 24`, `MAX_EMAILS_PER_DAY = 28`, `INTERVAL_SECONDS = 3600` (1h), lists of 12 search engines & 12 browser profiles. Removed all subpage routes. |
| [`search_engine_promoter.py`](file:///d:/Games/New%20folder-web/work/search_engine_promoter.py) | Contains `ZyphuelNonStopSearchEngine` (continuous async search runner pacing 1 search/sec, tracking distribution, detecting 3,600 search milestones, and flushing to `monitor_state.json` every 600 searches / 10 min), Playwright visual inspector, H.264 `.mp4` transcoder (`convert_webm_to_mp4`), and animated GIF proof generator (`generate_animated_proof_gif`). |
| [`email_notifier.py`](file:///d:/Games/New%20folder-web/work/email_notifier.py) | Executive HTML report generator and SMTP dispatcher using `multipart/mixed` -> `multipart/related` -> `multipart/alternative` MIME hierarchy. Features the 3,600 search / 24-email milestone dashboard card, inline animated GIF (`cid:proof_video_preview`), H.264 `.mp4` video attachment (`video/mp4`), and **strict enforcement of `emails_sent_today < MAX_EMAILS_PER_DAY` (cap 28)**. |
| [`zyphuel_auto_monitor.py`](file:///d:/Games/New%20folder-web/work/zyphuel_auto_monitor.py) | Daemon orchestrator: `--daemon` runs the non-stop 86,400 search engine concurrently in background while running the 1-hour site inspection with email proof. Also supports `--search-only` and `--single-run`. |
| [`browser_inspector.py`](file:///d:/Games/New%20folder-web/work/browser_inspector.py) | Streamlined dual Playwright / aiohttp inspector focusing strictly on homepage verification and proof capture. |
| [`monitor_state.json`](file:///d:/Games/New%20folder-web/work/monitor_state.json) | Persistent state file tracking `searches_today`, `daily_search_target`, `searches_per_email_milestone`, `milestones_completed_today`, `emails_sent_today`, `max_emails_today`, `engine_distribution`, `browser_distribution`. Auto-resets daily at midnight. |
| [`zyphuel_load_test.py`](file:///d:/Games/New%20folder-web/work/zyphuel_load_test.py) | Benchmark stress test tool focusing on `"Zyphuel"` search queries and multi-browser user agents. |
| [`.github/workflows/zyphuel_cloud_monitor.yml`](file:///d:/Games/New%20folder-web/work/.github/workflows/zyphuel_cloud_monitor.yml) | GitHub Actions workflow scheduled every hour (`0 * * * *`) for 24 runs/day with `imageio-ffmpeg`, search batching, animated GIF generation, and email proof. |

---

## 🖥️ Windows Execution & Task Scheduler

1. **Scheduled Watchdog Task** (`ZyphuelAutonomousWatchdog`):
   - PowerShell cmdlets configure: Interval = 60 minutes (`PT1H`), `DisallowStartIfOnBatteries = $false`, `StopIfGoingOnBatteries = $false`, `StartWhenAvailable = $true`, `WakeToRun = $true`.
   - Runs silently in background every 60 minutes (24 times a day = exactly 24 emails received).

2. **Scheduled Search Engine Task** (`Zyphuel86400SearchEngine`):
   - Command: `schtasks /create /sc ONLOGON /tn "Zyphuel86400SearchEngine" /tr "\"C:\Python314\pythonw.exe\" \"d:\Games\New folder-web\work\zyphuel_auto_monitor.py\" --search-only" /f`
   - Keeps the 24/7 non-stop search engine running continuously. Configured with `DisallowStartIfOnBatteries = $false`.

3. **Interactive Launchers**:
   - Double-click [`start_zyphuel_247_nonstop.bat`](file:///d:/Games/New%20folder-web/work/start_zyphuel_247_nonstop.bat) to run either full daemon, search-only mode, or single inspection.
   - Double-click [`check_watchdog_status.bat`](file:///d:/Games/New%20folder-web/work/check_watchdog_status.bat) to view real-time searches today, email count, and scheduler status.
   - Double-click [`github.bat`](file:///d:/Games/New%20folder-web/work/github.bat) to stage, commit, and push all files (explicitly including `monitor_state.json`) to GitHub using 3-tier conflict-free sync.

---

## 🛡️ Anti-Spam & Email Quota Guard

- **Milestone Trigger**: Exactly every 3,600 searches.
- **Target Schedule**: 24 emails / 24h (1 every 60 minutes).
- **Hard Safety Ceiling**: 28 emails / 24h.
- **Rule**: If `emails_sent_today >= 28`, `dispatch_email_report` saves `latest_email_proof.html` locally and suppresses SMTP send. No inbox flooding can occur.
- **Rollover**: At `00:00:00` (midnight), `emails_sent_today` resets to 0 and `searches_today` resets to 0.
