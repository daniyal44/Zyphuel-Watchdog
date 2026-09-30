# 🏗️ System Architecture & Data Flow Specification

## 1. Overview
The **Zyphuel Autonomous Watchdog & SEO Promotion Engine** is a fault-tolerant, 24/7 background system designed to:
1. Maintain top-tier organic brand visibility for **`Zyphuel`** by performing **86,400 searches per day** across 12 search engines and 12 browser profiles.
2. Deliver **12 executive email reports per day** triggered exactly every **7,200 searches** ($86,400 \div 7,200 = 12$, every 2 hours).
3. Monitor the end-to-end health, latency, and console integrity of all 22 live website endpoints on [https://zyphuel.netlify.app](https://zyphuel.netlify.app).

---

## 2. Architectural Diagram

```mermaid
flowchart TD
    subgraph Windows Environment
        A[Windows Task Scheduler] -->|Hourly Watchdog Task| B[zyphuel_auto_monitor.py --single-run]
        A -->|On-Logon Task| C[zyphuel_auto_monitor.py --search-only]
        D[start_zyphuel_247_nonstop.bat] -->|Manual Daemon| E[zyphuel_auto_monitor.py --daemon]
    end

    subgraph Core Execution Engine
        C --> F[ZyphuelNonStopSearchEngine]
        E --> F
        F -->|1 search/sec| G[Multi-Search Engine HTTP Network]
        G -->|Query: 'Zyphuel'| H[Google PK, Google Global, Bing, Yahoo, DDG, Baidu, etc.]
        F -->|Record search count & engine/browser stats| I[(monitor_state.json)]

        I --> J{Searches >= 7,200 Milestone?}
        J -->|Yes| K[Milestone Dispatch Trigger]
        J -->|No| F
    end

    subgraph Watchdog & Email Dispatcher
        B --> L[browser_inspector.py]
        K --> L
        L -->|Playwright Chromium| M[Inspect 22 Zyphuel Routes & Capture SERP/Landing Proof]
        M -->|Save PNGs & WEBM| N[proof_screenshots/ & proof_videos/]
        M --> O[email_notifier.py]
        O -->|Generate Detailed HTML Report| P[latest_email_proof.html]
        O -->|Check Budget: < 14 emails today| Q{Budget OK?}
        Q -->|Yes| R[SMTP_SSL Port 465 to m.daniyalkhan490@gmail.com]
        Q -->|No| S[Suppress Send & Preserve Inbox]
    end
```

---

## 3. Subsystem Breakdown

### 3.1 Non-Stop Search Engine Subsystem
- **Class**: `ZyphuelNonStopSearchEngine` in [`search_engine_promoter.py`](file:///d:/Games/New%20folder-web/work/search_engine_promoter.py).
- **Rate**: Paced asynchronously at 1.0 search / second using `asyncio.sleep` with micro-jitter (0.92s–1.08s).
- **Target**: Strictly `'Zyphuel'` brand query.
- **Engines**: 12 global and regional engines (Google PK, Google Global, Bing, DuckDuckGo, Yahoo, Ecosia, Brave, Startpage, Baidu, Yandex, Qwant, Ask.com).
- **Browsers**: 12 desktop and mobile user-agent profiles with accurate `sec-ch-ua` platform headers.

### 3.2 State Management Subsystem
- **File**: [`monitor_state.json`](file:///d:/Games/New%20folder-web/work/monitor_state.json).
- **Responsibilities**:
  - `searches_today`: Real-time daily search count.
  - `daily_search_target`: 86,400.
  - `searches_per_email_milestone`: 7,200.
  - `milestones_completed_today`: $(searches\_today \div 7,200)$.
  - `emails_sent_today`: Tracked to strictly prevent spam.
  - `engine_distribution`: Counts per search engine.
  - `browser_distribution`: Counts per browser profile.
  - **Midnight Rollover**: Automatically resets daily counters at `00:00:00`.

### 3.3 Visual Inspection Subsystem
- **Module**: [`browser_inspector.py`](file:///d:/Games/New%20folder-web/work/browser_inspector.py).
- **Responsibilities**:
  - Uses Playwright Chromium in headless mode (1920x1080 viewport).
  - Navigates to search engines, captures SERP screenshots for `"Zyphuel"`.
  - Simulates human reading: stepped scrolling (350–600px increments), 15–28s dwell times, internal multi-page click traversal.
  - Records session video proof (`.webm`) and captures page snapshots (`.png`).

### 3.4 Email Notification Subsystem
- **Module**: [`email_notifier.py`](file:///d:/Games/New%20folder-web/work/email_notifier.py).
- **Responsibilities**:
  - Compiles an executive HTML report with a visual milestone progress bar.
  - Attaches top strategic proof screenshots (SERP, Landing, Reading proof).
  - Employs direct SSL delivery via `smtp.gmail.com:465` with fallback to STARTTLS `587`.
  - Enforces the hard safety cap: `MAX_EMAILS_PER_DAY = 14`.
