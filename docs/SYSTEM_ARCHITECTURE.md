# 🏗️ System Architecture & Data Flow Specification

## 1. Overview
The **Zyphuel Autonomous Watchdog & SEO Promotion Engine** is a fault-tolerant, 24/7 background system designed to:
1. Maintain top-tier organic brand visibility for **`Zyphuel`** by performing **86,400 searches per day** across 12 search engines and 12 browser profiles.
2. Deliver **24 executive email reports per day** triggered every **3,600 searches** ($86,400 \div 3,600 = 24$, 1 email every 1 hour / 60 minutes).
3. Record authentic human search sessions, compile an inline animated GIF storyboard (`proof_video_preview.gif`), convert full session recordings to universal **H.264 `.mp4`** video for native Gmail playback, and verify the live homepage of [https://zyphuel.netlify.app](https://zyphuel.netlify.app).

---

## 2. Architectural Diagram

```mermaid
flowchart TD
    subgraph Windows Environment
        A[Windows Task Scheduler] -->|Every 60 Mins - Battery & Wake Enabled| B[zyphuel_auto_monitor.py --single-run]
        A -->|On-Logon Task| C[zyphuel_auto_monitor.py --search-only]
        D[start_zyphuel_247_nonstop.bat] -->|Manual Daemon| E[zyphuel_auto_monitor.py --daemon]
    end

    subgraph Core Execution Engine
        C --> F[ZyphuelNonStopSearchEngine]
        E --> F
        F -->|1 search/sec| G[Multi-Search Engine HTTP Network]
        G -->|Query: 'Zyphuel'| H[Google PK, Google Global, Bing, Yahoo, DDG, Baidu, etc.]
        F -->|Record search count & engine/browser stats| I[(monitor_state.json)]

        I --> J{Searches >= 3,600 Milestone?}
        J -->|Yes| K[Milestone Dispatch Trigger]
        J -->|No| F
    end

    subgraph Watchdog & Email Dispatcher
        B --> L[browser_inspector.py]
        K --> L
        L -->|Playwright Chromium| M[Search 'Zyphuel' & Verify Homepage]
        M -->|Save PNGs, GIF & H.264 MP4| N[proof_screenshots/ & proof_videos/]
        M --> O[email_notifier.py]
        O -->|Generate Detailed HTML Report + multipart/related| P[latest_email_proof.html]
        O -->|Check Budget: < 28 emails today| Q{Budget OK?}
        Q -->|Yes| R[SMTP_SSL Port 465 to m.daniyalkhan490@gmail.com]
        Q -->|No| S[Suppress Send & Preserve Inbox]
    end
```

---

## 3. Subsystem Breakdown

### 3.1 Non-Stop Search Engine Subsystem
- **Class**: `ZyphuelNonStopSearchEngine` in [`search_engine_promoter.py`](file:///d:/Games/New%20folder-web/work/search_engine_promoter.py).
- **Rate**: Paced asynchronously at 1.0 search / second using `asyncio.sleep` with micro-jitter (0.92s–1.08s).
- **Target**: Strictly `'Zyphuel'` brand query (no website links or subpage routes).
- **Engines**: 12 global and regional engines (Google PK, Google Global, Bing, DuckDuckGo, Yahoo, Ecosia, Brave, Startpage, Baidu, Yandex, Qwant, Ask.com).
- **Browsers**: 12 desktop and mobile user-agent profiles with accurate `sec-ch-ua` platform headers.

### 3.2 State Management Subsystem
- **File**: [`monitor_state.json`](file:///d:/Games/New%20folder-web/work/monitor_state.json).
- **Responsibilities**:
  - `searches_today`: Real-time daily search count.
  - `daily_search_target`: 86,400.
  - `searches_per_email_milestone`: 3,600.
  - `milestones_completed_today`: $(searches\_today \div 3,600)$.
  - `emails_sent_today`: Tracked to strictly enforce daily schedule (24/day target, 28 cap).
  - `engine_distribution`: Counts per search engine.
  - `browser_distribution`: Counts per browser profile.
  - **Midnight Rollover**: Automatically resets daily counters at `00:00:00`.

### 3.3 Visual Inspection & Media Conversion Subsystem
- **Module**: [`browser_inspector.py`](file:///d:/Games/New%20folder-web/work/browser_inspector.py) & [`search_engine_promoter.py`](file:///d:/Games/New%20folder-web/work/search_engine_promoter.py).
- **Responsibilities**:
  - Uses Playwright Chromium in headless mode (1920x1080 viewport, 1280x720 video).
  - Navigates to search engines, types `"Zyphuel"` keystroke-by-keystroke, and captures SERP screenshots.
  - Navigates to homepage (`https://zyphuel.netlify.app/`), simulates human reading dwell (12–18s), and captures landing/reading snapshots.
  - Generates an animated GIF preview (`proof_video_preview.gif`) via Pillow.
  - Converts `.webm` session video to H.264 `.mp4` (`+faststart`) via `imageio-ffmpeg` for instant Gmail playback.

### 3.4 Email Notification Subsystem
- **Module**: [`email_notifier.py`](file:///d:/Games/New%20folder-web/work/email_notifier.py).
- **Responsibilities**:
  - Compiles an executive HTML report with the 3,600-search / 24-email milestone dashboard.
  - Encapsulates HTML and inline images (`cid:proof_video_preview` and screenshots) inside an RFC-standard `multipart/related` MIME container.
  - Attaches the playable `.mp4` video recording (up to 18 MB limit).
  - Employs direct SSL delivery via `smtp.gmail.com:465` with fallback to STARTTLS `587`.
  - Enforces the hard safety cap: `MAX_EMAILS_PER_DAY = 28`.
