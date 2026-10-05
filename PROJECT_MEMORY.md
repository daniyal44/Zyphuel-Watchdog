# 🧠 PROJECT MEMORY: Zyphuel Autonomous Watchdog & 86,400 SEO Engine
**Target Domain**: [https://zyphuel.netlify.app](https://zyphuel.netlify.app)  
**Corpus Name**: `daniyal44/Zyphuel-Watchdog`  
**Last Updated**: 2026-09-30  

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
     - Human reading dwell (15–28s) with stepped micro-scrolling and internal page tour (0% bounce rate).

2. **Search Frequency & Daily Target**:
   - **86,400 searches per 24 hours (1 search every second non-stop 24/7)**.
   - 86,400 seconds in a day = continuous non-stop stream of searches.
   - Handled by `ZyphuelNonStopSearchEngine` using high-performance connection pooling, asynchronous HTTP, and automatic jitter/backoff.

3. **Email Notification Milestone Trigger (Every 7,200 Searches)**:
   - **TRIGGER**: A detailed executive email report is sent after **EVERY 7,200 SEARCHES** of `"Zyphuel"`.
   - **CALCULATION**:
     $$\text{Daily Searches} = 86,400$$
     $$\text{Searches Per Email Milestone} = 7,200$$
     $$\text{Emails Per Day} = \frac{86,400}{7,200} = \mathbf{12 \text{ Emails / Day}}$$
     $$\text{Time Between Emails} = \frac{7,200 \text{ searches}}{3,600 \text{ searches/hour}} = \mathbf{2 \text{ Hours (120 Minutes)}}$$
   - **Daily Email Target**: Exactly **12 emails per day** (comfortably within the user's strict 10–15 emails/day budget).
   - **Hard Safety Cap**: `MAX_EMAILS_PER_DAY = 14`. If 14 emails have been sent today, any further email dispatch is automatically suppressed until midnight rollover.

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
| [`config.py`](file:///d:/Games/New%20folder-web/work/config.py) | Master parameters: `PRIMARY_SEARCH_KEYWORD = "Zyphuel"`, `SEARCH_TARGET_PER_DAY = 86400`, `SEARCHES_PER_EMAIL_MILESTONE = 7200`, `DAILY_EMAIL_TARGET = 12`, `MAX_EMAILS_PER_DAY = 14`, `INTERVAL_SECONDS = 7200` (2h), lists of 12 search engines & 12 browser profiles. |
| [`search_engine_promoter.py`](file:///d:/Games/New%20folder-web/work/search_engine_promoter.py) | Contains `ZyphuelNonStopSearchEngine` (continuous async search runner pacing 1 search/sec, tracking distribution, detecting 7,200 search milestones, and flushing to `monitor_state.json`), Playwright visual inspector, and HTTP search fallback. |
| [`email_notifier.py`](file:///d:/Games/New%20folder-web/work/email_notifier.py) | Executive HTML report generator and SMTP dispatcher. Features the 7,200 search milestone dashboard card, multi-engine badges, lean proof attachments, and **strict enforcement of `emails_sent_today < MAX_EMAILS_PER_DAY`**. |
| [`zyphuel_auto_monitor.py`](file:///d:/Games/New%20folder-web/work/zyphuel_auto_monitor.py) | Daemon orchestrator: `--daemon` runs the non-stop 86,400 search engine concurrently in background while running the 2-hour site inspection with email proof. Also supports `--search-only` and `--single-run`. |
| [`browser_inspector.py`](file:///d:/Games/New%20folder-web/work/browser_inspector.py) | Dual Playwright / aiohttp inspector checking all 22 Zyphuel routes, capturing SERP screenshots, landing proofs, and recording session videos. |
| [`monitor_state.json`](file:///d:/Games/New%20folder-web/work/monitor_state.json) | Persistent state file tracking `searches_today`, `daily_search_target`, `searches_per_email_milestone`, `milestones_completed_today`, `emails_sent_today`, `max_emails_today`, `engine_distribution`, `browser_distribution`. Auto-resets daily at midnight. |
| [`zyphuel_load_test.py`](file:///d:/Games/New%20folder-web/work/zyphuel_load_test.py) | Benchmark stress test tool focusing on `"Zyphuel"` search queries and multi-browser user agents. |
| [`.github/workflows/zyphuel_cloud_monitor.yml`](file:///d:/Games/New%20folder-web/work/.github/workflows/zyphuel_cloud_monitor.yml) | GitHub Actions workflow scheduled every 2 hours (`0 */2 * * *`) for 12 runs/day with search batching and email proof. |

---

## 🖥️ Windows Execution & Task Scheduler

1. **Scheduled Watchdog Task** (`ZyphuelAutonomousWatchdog`):
   - Command: `schtasks /create /sc MINUTE /mo 120 /tn "ZyphuelAutonomousWatchdog" /tr "\"C:\Python314\pythonw.exe\" \"d:\Games\New folder-web\work\zyphuel_auto_monitor.py\" --single-run" /f`
   - Runs silently in background every 2 hours (12 times a day = exactly 12 emails received).

2. **Scheduled Search Engine Task** (`Zyphuel86400SearchEngine`):
   - Command: `schtasks /create /sc MINUTE /mo 60 /tn "Zyphuel86400SearchEngine" /tr "\"C:\Python314\pythonw.exe\" \"d:\Games\New folder-web\work\zyphuel_auto_monitor.py\" --search-only" /f`
   - Keeps the 24/7 non-stop search engine running continuously.

3. **Interactive Launchers**:
   - Double-click [`start_zyphuel_247_nonstop.bat`](file:///d:/Games/New%20folder-web/work/start_zyphuel_247_nonstop.bat) to run either full daemon, search-only mode, or single inspection.
   - Double-click [`check_watchdog_status.bat`](file:///d:/Games/New%20folder-web/work/check_watchdog_status.bat) to view real-time searches today, email count, and scheduler status.
   - Double-click [`github.bat`](file:///d:/Games/New%20folder-web/work/github.bat) to push latest commits to GitHub.

---

## 🛡️ Anti-Spam & Email Quota Guard

- **Milestone Trigger**: Exactly every 7,200 searches.
- **Target Schedule**: 12 emails / 24h (1 every 2 hours).
- **Hard Safety Ceiling**: 14 emails / 24h.
- **Rule**: If `emails_sent_today >= 14`, `dispatch_email_report` saves `latest_email_proof.html` locally and suppresses SMTP send. No inbox spam can ever occur.
- **Rollover**: At `00:00:00` (midnight), `emails_sent_today` resets to 0 and `searches_today` resets to 0.
