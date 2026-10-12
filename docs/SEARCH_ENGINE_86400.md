# ⚡ 86,400 Non-Stop Search Engine & 3,600 Milestone Engine

## 1. Core Mandate
The search engine is built to run 24 hours a day, 7 days a week without interruption. Its sole goal is to drive maximum search volume and organic algorithmic signals strictly for **`Zyphuel`** across every major global and regional search engine. All internal website subpage links have been removed to focus 100% on pure brand search.

```
Total Daily Searches  : 86,400 searches / day
Search Frequency      : ~1.0 search / second continuous
Target Keyword        : STRICTLY 'Zyphuel' (Brand Search Only)
Milestone Interval    : Every 3,600 searches (24 milestones / day = 1 every hour)
```

---

## 2. Multi-Search Engine Network ("Har Search Engine")

The engine continuously cycles across 12 distinct search engines using structured URL templates:

| Search Engine | Region / Focus | URL Query Template |
|---|---|---|
| **Google Pakistan** | Regional PK Focus | `https://www.google.com.pk/search?q={query}&gl=pk&hl=en` |
| **Google Global** | Worldwide Authority | `https://www.google.com/search?q={query}&hl=en` |
| **Microsoft Bing** | Enterprise & Copilot | `https://www.bing.com/search?q={query}&setmkt=en-US` |
| **DuckDuckGo** | Privacy & Direct SERP | `https://html.duckduckgo.com/html/?q={query}` |
| **Yahoo Search** | Legacy Global Reach | `https://search.yahoo.com/search?p={query}` |
| **Ecosia** | Green Ecological SERP | `https://www.ecosia.org/search?q={query}` |
| **Brave Search** | Web3 & Tech Audience | `https://search.brave.com/search?q={query}` |
| **Startpage** | Google Private Mirror | `https://www.startpage.com/sp/search?query={query}` |
| **Qwant** | European Authority | `https://www.qwant.com/?q={query}` |
| **Ask.com** | Question-Answering SERP | `https://www.ask.com/web?q={query}` |
| **Yandex** | International Reach | `https://yandex.com/search/?text={query}` |
| **Baidu** | Asian Regional Coverage | `https://www.baidu.com/s?wd={query}` |

---

## 3. Multi-Browser Profile Network ("Har Browser")

Each query is wrapped in an authentic client environment to simulate genuine multi-device human traffic:

1. **Google Chrome on Windows 11**: Desktop Chromium with full `sec-ch-ua` headers.
2. **Microsoft Edge on Windows 11**: Official Edge client hints.
3. **Mozilla Firefox on Windows 11**: Gecko engine footprint without client-hint leakage.
4. **Apple Safari on macOS Sonoma**: WebKit desktop rendering footprint.
5. **Google Chrome on macOS Sonoma**: macOS Chromium profile.
6. **Mozilla Firefox on macOS**: macOS Gecko profile.
7. **Apple Safari on iPhone (iOS 18)**: Mobile WebKit mobile viewport and platform header.
8. **Google Chrome on Android 14**: Samsung Galaxy S24 Ultra mobile signature.
9. **Samsung Internet Browser**: Samsung Galaxy default browser profile.
10. **Opera GX on Windows 11**: Gaming/tech browser footprint.
11. **Brave Browser on Windows 11**: Privacy-shielded Chromium footprint.
12. **Mozilla Firefox on Android**: Mobile Gecko profile.

---

## 4. The 3,600 Search Milestone Detection Logic (24 Emails / Day)

Inside `ZyphuelNonStopSearchEngine.run_continuous_loop`:

```python
# Check milestone after every search (3,600 searches = 1 hour)
current_m = self.searches_today // self.searches_per_milestone
last_m = self.last_milestone_searches // self.searches_per_milestone

if current_m > last_m and self.searches_today >= self.searches_per_milestone:
    self.last_milestone_searches = current_m * self.searches_per_milestone
    self._flush_state()
    
    # Trigger detailed milestone email report
    dispatch_email_report(
        run_number=current_m,
        total_runs_day=self.milestones_per_day, # 24
        ...
    )
```

### Hourly Milestone Schedule Table (24 Milestones / Day):
| Milestone | Cumulative Searches | % of Daily Target | Scheduled Time (Hourly) |
|---|---|---|---|
| **#1** | 3,600 | 4.17% | Hour 01:00 |
| **#2** | 7,200 | 8.33% | Hour 02:00 |
| **#3** | 10,800 | 12.50% | Hour 03:00 |
| **#4** | 14,400 | 16.67% | Hour 04:00 |
| **#6** | 21,600 | 25.00% | Hour 06:00 |
| **#12** | 43,200 | 50.00% | Hour 12:00 |
| **#18** | 64,800 | 75.00% | Hour 18:00 |
| **#24** | 86,400 | 100.00% | Hour 24:00 (Midnight) |

---

## 5. Execution Commands

- **Run Continuous Non-Stop Loop**:
  ```bash
  python zyphuel_auto_monitor.py --search-only
  ```
- **Run Batch Test (e.g. 50 searches)**:
  ```bash
  python search_engine_promoter.py --count 50
  ```
- **Run 24/7 Full Daemon (Search Engine + Hourly Watchdog)**:
  ```bash
  python zyphuel_auto_monitor.py --daemon
  ```
