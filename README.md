# ⚡ Zyphuel 24/7 Autonomous Watchdog & 86,400 Non-Stop Search Engine

[![Status](https://img.shields.io/badge/Status-Active%20Watchdog%20%26%20Search%20Engine-brightgreen.svg)](#)
[![Searches](https://img.shields.io/badge/Daily%20Searches-86%2C400%20Searches%2FDay-blue.svg)](#)
[![Search Query](https://img.shields.io/badge/Query-STRICTLY%20%27Zyphuel%27-purple.svg)](#)
[![Email Budget](https://img.shields.io/badge/Email%20Budget-10--15%20Emails%2FDay-orange.svg)](#)

Enterprise-grade autonomous monitoring and continuous search engine promotion suite for **[Zyphuel](https://zyphuel.netlify.app)**.

---

## 🌟 Core Directives & Features

1. **⚡ 86,400 Searches / Day (1 Search Per Second Non-Stop 24/7):**
   - Continuously runs an asynchronous search stream executing **86,400 searches every 24 hours** (1 search every second).
   - Search Query: **STRICTLY `"Zyphuel"`** across all search engines and browser profiles.

2. **🔍 Comprehensive Multi-Search Engine Engine:**
   - Searches rotate across 12 search engines:
     - Google Pakistan (`google.com.pk`) & Google Global (`google.com`)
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

3. **🌐 Authentic Multi-Browser Simulation:**
   - Rotates realistic headers and user-agents across:
     - Google Chrome (Windows, macOS, Android, iOS)
     - Microsoft Edge (Windows, macOS)
     - Mozilla Firefox (Windows, macOS, Linux, Android)
     - Apple Safari (macOS Sonoma, iPhone iOS 18)
     - Opera GX (Windows)
     - Brave Browser (Windows)
     - Samsung Internet (Android)

4. **📧 Strict Email Budget: Only 10–15 Emails Received Per Day:**
   - Watchdog inspection and email delivery runs every **2 hours (120 minutes) = 12 emails per day** (strictly within the 10–15 limit).
   - **Hard Safety Ceiling**: `MAX_EMAILS_PER_DAY = 14`. Once 14 emails are dispatched in a single day, further SMTP dispatch is suppressed to protect your inbox.

5. **📑 360° Site Health & Route Inspection:**
   - Inspects all 22 Zyphuel endpoints (10 Main Pages + 6 Dedicated Blog Articles + 1 404 Handler + 3 Technical Feeds + search endpoints).
   - Playwright Chromium records SERP screenshots, site landing proofs, and live session videos.

6. **☁️ 24/7 Cloud Execution (Runs when PC is OFF):**
   - GitHub Actions workflow (`.github/workflows/zyphuel_cloud_monitor.yml`) executes every 2 hours (`0 */2 * * *`), running search batches and emailing milestone proofs.

---

## 🛠️ Project Structure

```text
├── .github/workflows/
│   └── zyphuel_cloud_monitor.yml   # 24/7 GitHub Actions workflow (every 2 hours)
├── browser_inspector.py            # Playwright Chromium & Async HTTP inspector
├── search_engine_promoter.py       # ZyphuelNonStopSearchEngine (86,400 searches/day)
├── email_notifier.py               # HTML report builder & budget-enforced SMTP sender
├── zyphuel_auto_monitor.py         # Master orchestrator & 24/7 daemon
├── zyphuel_load_test.py            # High-concurrency load tester for 'Zyphuel'
├── config.py                       # Configuration, 86,400 target & 10-15 email limit
├── setup_windows_service.bat       # Registers 120-min watchdog & continuous search tasks
├── start_zyphuel_247_nonstop.bat   # 1-Click launcher for 86,400 search engine / daemon
├── check_watchdog_status.bat       # Status checker showing daily searches & email count
├── github.bat                      # 1-Click Git commit and push
├── PROJECT_MEMORY.md               # Permanent architectural memory & project rules
├── requirements.txt                # Python dependencies
└── .env                            # Environment secrets & SMTP credentials
```

---

## 🚀 Quickstart

### 1. Launch 24/7 Non-Stop Search Engine (86,400 searches/day for Zyphuel):
```powershell
python search_engine_promoter.py --nonstop
```
*Or:*
```powershell
python zyphuel_auto_monitor.py --search-only
```

### 2. Run 24/7 Full Daemon (86,400 searches/day + 12 emails/day):
```powershell
python zyphuel_auto_monitor.py --daemon
```

### 3. Run Single Inspection Cycle (Proof Email Dispatch):
```powershell
python zyphuel_auto_monitor.py --single-run
```

### 4. Interactive 1-Click Launcher (Windows):
Double-click `start_zyphuel_247_nonstop.bat` and choose option 1, 2, or 3.
