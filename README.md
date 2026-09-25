# ⚡ Zyphuel 24/7 Autonomous Watchdog & SEO Promoter

[![Watchdog Status](https://img.shields.io/badge/Status-Active%20Watchdog-brightgreen.svg)](#)
[![Cycle](https://img.shields.io/badge/Schedule-80%20Runs%2FDay-blue.svg)](#)
[![SEO](https://img.shields.io/badge/SEO-Organic%20CTR%20%2B%20Dwell-orange.svg)](#)

Enterprise-grade autonomous monitoring and organic search engine promotion suite for **[Zyphuel](https://zyphuel.netlify.app)**.

---

## 🌟 Key Features

1. **🚀 Organic Search Engine (Google / Bing / DuckDuckGo) Promotion:**
   - Real search queries for brand terms (*"Zyphuel"*, *"Zyphuel fuel delivery"*, *"generator refueling services Lahore Zyphuel"*).
   - Locates `zyphuel.netlify.app` in SERP and simulates authentic click-throughs (`Referer: https://www.google.com/`).
   - Simulates human reading with **20–45s dwell time** and stepped scrolling.
   - Visits internal links to create multi-page sessions with **0% bounce rate**.

2. **📑 360° Site Health & Route Inspection:**
   - Inspects all 17 Zyphuel pages (10 Main Pages + 6 Dedicated Blog Articles + 1 404 Handler) + 3 Technical Feeds (XML Sitemap, Robots.txt, RSS 2.0 Feed) + simulated search endpoints.
   - Built-in strict deduplication engine guarantees 0% duplicate routes.
   - Monitors response latency, HTTP status codes (2xx, 4xx, 5xx), and JavaScript console errors.

3. **⏰ 80 Runs Per Day (Every 18 Minutes):**
   - Scheduled on an exact 18-minute recurring interval.
   - State tracking resets daily counter at midnight.

4. **☁️ 24/7 Cloud Execution (Runs when PC is OFF):**
   - GitHub Actions workflow (`.github/workflows/zyphuel_cloud_monitor.yml`) executes continuously in the cloud for free.

5. **📧 Automated Email Proof Dispatcher:**
   - Sends rich HTML health reports and proof attachments directly to `m.daniyalkhan490@gmail.com`.

---

## 🛠️ Project Structure

```text
├── .github/workflows/
│   └── zyphuel_cloud_monitor.yml   # 24/7 GitHub Actions recurring workflow
├── browser_inspector.py            # Playwright Chromium & Async HTTP inspector
├── search_engine_promoter.py       # Google/Bing SERP CTR & dwell time engine
├── email_notifier.py               # HTML report builder & SMTP proof sender
├── zyphuel_auto_monitor.py         # Master orchestrator & 24/7 daemon
├── zyphuel_load_test.py            # Standalone high-concurrency load tester
├── config.py                       # Configuration & keyword matrix
├── setup_windows_service.bat       # Local Windows Task Scheduler registrar
├── requirements.txt                # Python dependencies
└── .env.example                    # Environment secrets template
```

---

## 🚀 Quickstart

### Local Single Run:
```powershell
python zyphuel_auto_monitor.py --single-run
```

### Local 24/7 Daemon:
```powershell
python zyphuel_auto_monitor.py --daemon
```

### Standalone Stress Test:
```powershell
python zyphuel_load_test.py -c 20 -r 5
```
