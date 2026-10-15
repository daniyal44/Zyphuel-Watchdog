"""
================================================================================
  Zyphuel 24/7 Autonomous Watchdog & SEO Promotion Configuration
  Target Site: https://zyphuel.netlify.app
  Includes all 17 Site Pages (10 Main + 6 Blog Guides + 1 404 Handler)
  + 3 Technical Crawl/Feed Endpoints (20 Total Unique Endpoints)
================================================================================
"""

import os
from pathlib import Path
from typing import List, Dict
from dotenv import load_dotenv

# Load environment variables from .env file if present
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# ----------------------------------------------------------------------
# Target Domain & Base URL
# ----------------------------------------------------------------------
TARGET_BASE_URL = "https://zyphuel.netlify.app"
SEO_TARGET_DOMAIN = "zyphuel.netlify.app"

# ----------------------------------------------------------------------
# Target Domain & Base URL (For Organic Search Result Matching)
# ----------------------------------------------------------------------
TARGET_BASE_URL = "https://zyphuel.netlify.app"
SEO_TARGET_DOMAIN = "zyphuel.netlify.app"


# ----------------------------------------------------------------------
# Organic Search Engine & Google Promotion Settings
# STRICT DIRECTIVE: Search ONLY for "Zyphuel" across all search engines & browsers.
# Target: 86,400 searches per 24 hours (1 search every second non-stop).
# Email Budget: Strictly 10-15 emails received per day (scheduled 12/day, hard cap 14).
# ----------------------------------------------------------------------
PRIMARY_SEARCH_KEYWORD = "Zyphuel"

# Master Primary Keyword List (Strict focus on "Zyphuel" - NEVER website link or URL)
SEO_BRAND_KEYWORDS = [
    "Zyphuel"
]

SEO_KEYWORDS = [PRIMARY_SEARCH_KEYWORD]

def generate_smart_seo_query(preferred_tier: str = None) -> Dict[str, str]:
    """
    Algorithmic query engine strictly generating 'Zyphuel' searches
    across diverse search engines and browser profiles as per project directives.
    STRICT DIRECTIVE: Never search website links or URLs, ONLY 'Zyphuel'.
    """
    return {
        "query": PRIMARY_SEARCH_KEYWORD,
        "category": "Brand Authority & Entity Recognition",
        "tier": "brand",
        "target_hint": "home"
    }

# ----------------------------------------------------------------------
# Multi-Search Engine Engine
# Broad coverage across global & regional search engines with Human Homepage Entry
# ----------------------------------------------------------------------
SEO_SEARCH_ENGINES = [
    {
        "name": "Bing",
        "home_url": "https://www.bing.com",
        "search_input_selector": "input[name='q'], textarea[name='q']",
        "url_template": "https://www.bing.com/search?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Brave Search",
        "home_url": "https://search.brave.com",
        "search_input_selector": "input[name='q']",
        "url_template": "https://search.brave.com/search?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "DuckDuckGo",
        "home_url": "https://html.duckduckgo.com/html/",
        "search_input_selector": "input[name='q']",
        "url_template": "https://html.duckduckgo.com/html/?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Ecosia",
        "home_url": "https://www.ecosia.org",
        "search_input_selector": "input[name='q']",
        "url_template": "https://www.ecosia.org/search?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Startpage",
        "home_url": "https://www.startpage.com",
        "search_input_selector": "input[name='query'], input[name='q']",
        "url_template": "https://www.startpage.com/sp/search?query={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Google Global",
        "home_url": "https://www.google.com",
        "search_input_selector": "textarea[name='q'], input[name='q']",
        "url_template": "https://www.google.com/search?q={query}&gl=pk",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Google PK",
        "home_url": "https://www.google.com.pk",
        "search_input_selector": "textarea[name='q'], input[name='q']",
        "url_template": "https://www.google.com.pk/search?q={query}&gl=pk&hl=en",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Startpage",
        "home_url": "https://www.startpage.com",
        "search_input_selector": "input[name='query'], input[name='q']",
        "url_template": "https://www.startpage.com/sp/search?query={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Qwant",
        "home_url": "https://www.qwant.com",
        "search_input_selector": "input[name='q']",
        "url_template": "https://www.qwant.com/?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Ask.com",
        "home_url": "https://www.ask.com",
        "search_input_selector": "input[name='q']",
        "url_template": "https://www.ask.com/web?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Yandex",
        "home_url": "https://yandex.com",
        "search_input_selector": "input[name='text']",
        "url_template": "https://yandex.com/search/?text={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Baidu",
        "home_url": "https://www.baidu.com",
        "search_input_selector": "input[name='wd']",
        "url_template": "https://www.baidu.com/s?wd={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    }
]

# ----------------------------------------------------------------------
# Multi-Browser Simulation Profiles
# Realistic User-Agents across Desktop & Mobile Browsers
# ----------------------------------------------------------------------
BROWSER_PROFILES = [
    {
        "browser": "Chrome",
        "platform": "Windows 11",
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
        "sec_ch_ua": '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
        "sec_ch_ua_platform": '"Windows"',
        "mobile": False
    },
    {
        "browser": "Chrome",
        "platform": "macOS",
        "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
        "sec_ch_ua": '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
        "sec_ch_ua_platform": '"macOS"',
        "mobile": False
    },
    {
        "browser": "Chrome Mobile",
        "platform": "Android 14",
        "user_agent": "Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.6668.70 Mobile Safari/537.36",
        "sec_ch_ua": '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
        "sec_ch_ua_platform": '"Android"',
        "mobile": True
    },
    {
        "browser": "Microsoft Edge",
        "platform": "Windows 11",
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0",
        "sec_ch_ua": '"Microsoft Edge";v="129", "Chromium";v="129", "Not=A?Brand";v="24"',
        "sec_ch_ua_platform": '"Windows"',
        "mobile": False
    },
    {
        "browser": "Mozilla Firefox",
        "platform": "Windows 11",
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0",
        "sec_ch_ua": None,
        "sec_ch_ua_platform": '"Windows"',
        "mobile": False
    },
    {
        "browser": "Mozilla Firefox",
        "platform": "macOS",
        "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:131.0) Gecko/20100101 Firefox/131.0",
        "sec_ch_ua": None,
        "sec_ch_ua_platform": '"macOS"',
        "mobile": False
    },
    {
        "browser": "Mozilla Firefox Mobile",
        "platform": "Android 14",
        "user_agent": "Mozilla/5.0 (Android 14; Mobile; rv:131.0) Gecko/131.0 Firefox/131.0",
        "sec_ch_ua": None,
        "sec_ch_ua_platform": '"Android"',
        "mobile": True
    },
    {
        "browser": "Apple Safari",
        "platform": "macOS Sonoma",
        "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Safari/605.1.15",
        "sec_ch_ua": None,
        "sec_ch_ua_platform": '"macOS"',
        "mobile": False
    },
    {
        "browser": "Mobile Safari",
        "platform": "iPhone iOS 18",
        "user_agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1",
        "sec_ch_ua": None,
        "sec_ch_ua_platform": '"iOS"',
        "mobile": True
    },
    {
        "browser": "Opera GX",
        "platform": "Windows 11",
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 OPR/114.0.0.0",
        "sec_ch_ua": '"Opera GX";v="114", "Chromium";v="129", "Not=A?Brand";v="24"',
        "sec_ch_ua_platform": '"Windows"',
        "mobile": False
    },
    {
        "browser": "Brave Browser",
        "platform": "Windows 11",
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Brave/129.0.0.0",
        "sec_ch_ua": '"Brave";v="129", "Chromium";v="129", "Not=A?Brand";v="24"',
        "sec_ch_ua_platform": '"Windows"',
        "mobile": False
    },
    {
        "browser": "Samsung Internet",
        "platform": "Android 14",
        "user_agent": "Mozilla/5.0 (Linux; Android 14; SAMSUNG SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/26.0 Chrome/122.0.6261.119 Mobile Safari/537.36",
        "sec_ch_ua": '"Samsung Internet";v="26.0", "Chromium";v="122"',
        "sec_ch_ua_platform": '"Android"',
        "mobile": True
    }
]

BROWSER_USER_AGENTS = [p["user_agent"] for p in BROWSER_PROFILES]

# Number of distinct strategic search promotions per watchdog cycle
SEO_QUERIES_PER_CYCLE = 2

# Realistic Human Reading & Dwell Time for SEO Boost
SEO_READ_DWELL_MIN = 10  # seconds minimum to dwell on Zyphuel landing
SEO_READ_DWELL_MAX = 18  # seconds maximum to simulate authentic human engagement
SEO_INTERNAL_LINKS_EXPLORE = 0  # 0: Pure brand focus on homepage, no internal link crawling

# ----------------------------------------------------------------------
# Continuous 86,400 Searches / Day & 3,600 Search Milestone Trigger
# 86,400 searches in 24 hours = 1 search per second non-stop
# Email Trigger: Exactly every 3,600 searches = 24 emails per day (86,400 / 3,600 = 24)
# Schedule: 1 email every 60 minutes (1 hour) = 24 emails per day
# ----------------------------------------------------------------------
SEARCH_TARGET_PER_DAY = 86400
SEARCH_INTERVAL_SECONDS = 1.0       # 1 search per second = 86,400/day
SEARCH_WORKERS = 4                  # Concurrent async workers to guarantee 86,400/day pace
SEARCHES_PER_EMAIL_MILESTONE = 3600 # Detailed email report sent every 3,600 searches
MILESTONES_PER_DAY = SEARCH_TARGET_PER_DAY // SEARCHES_PER_EMAIL_MILESTONE  # Exactly 24 per day

# ----------------------------------------------------------------------
# Email Notification Budget: Exactly 24 Emails / Day (1 Every 1 Hour)
# 86,400 searches / 3,600 per email = 24 emails per day
# Time between emails: 3,600s (exactly 1 hour / 60 minutes)
# Hard safety cap: 28 emails maximum per day (allows 24 scheduled + manual tests)
# ----------------------------------------------------------------------
DAILY_EMAIL_TARGET = MILESTONES_PER_DAY  # Exactly 24 emails per day
MAX_EMAILS_PER_DAY = 28                  # Hard safety ceiling
RUNS_PER_DAY = DAILY_EMAIL_TARGET        # Exactly 24 runs per day

# Interval between email inspection cycles: 3,600 seconds = 1 hour (60 minutes)
INTERVAL_SECONDS = 3600


# ----------------------------------------------------------------------
# Browser Automation Settings (Playwright)
# ----------------------------------------------------------------------
VIEWPORT_WIDTH = 1920
VIEWPORT_HEIGHT = 1080

SCROLL_STEP_PX_MIN = 350
SCROLL_STEP_PX_MAX = 600
SCROLL_PAUSE_MIN = 0.25   # seconds between scroll steps
SCROLL_PAUSE_MAX = 0.50   # seconds
READ_DWELL_SECONDS = 0.8  # pause at bottom/sections

# Proof Screenshots & Videos
SCREENSHOT_DIR = BASE_DIR / "proof_screenshots"
VIDEO_DIR = BASE_DIR / "proof_videos"
MAX_EMAIL_ATTACHMENTS = 14  # Include all pages proof screenshots + video proof

# State tracking file
STATE_FILE = BASE_DIR / "monitor_state.json"

# ----------------------------------------------------------------------
# Email Notification & Proof Dispatch
# ----------------------------------------------------------------------
RECIPIENT_EMAIL = "m.daniyalkhan490@gmail.com"
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_EMAIL = os.getenv("SMTP_EMAIL", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
SENDER_NAME = "Zyphuel Autonomous Watchdog & SEO Promoter"

# Fallback Preview File
EMAIL_PREVIEW_HTML = BASE_DIR / "latest_email_proof.html"

