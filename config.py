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
# 1. Main Pages (10 Pages)
# ----------------------------------------------------------------------
MAIN_PAGES: List[Dict[str, str]] = [
    {
        "path": "/",
        "name": "Home (Doorstep Fuel Delivery Lahore)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/"
    },
    {
        "path": "/order/",
        "name": "Order Fuel (Online Fuel Booking & Dispatch Portal)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/order/"
    },
    {
        "path": "/services/",
        "name": "Services (Commercial Fuel Rates & Emergency Delivery)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/services/"
    },
    {
        "path": "/about/",
        "name": "About Us (Company Story & Founder Profile)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/about/"
    },
    {
        "path": "/download/",
        "name": "Download App (Official Android APK Download)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/download/"
    },
    {
        "path": "/contact/",
        "name": "Contact Us (24/7 Helpline & Dispatch Support Desk)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/contact/"
    },
    {
        "path": "/blog/",
        "name": "Blog Archive (All Energy & Tech Articles Index)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/blog/"
    },
    {
        "path": "/privacy/",
        "name": "Privacy Policy (Data Protection & Privacy Policy)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/privacy/"
    },
    {
        "path": "/terms/",
        "name": "Terms of Use (User Terms & Operational Agreement)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/terms/"
    }
]

# ----------------------------------------------------------------------
# 2. Subpages / Blog Guides (6 Dedicated Articles)
# ----------------------------------------------------------------------
BLOG_GUIDES: List[Dict[str, str]] = [
    {
        "path": "/blog/future-of-fuel-delivery-lahore/",
        "name": "Pakistan’s Shift to Daily Fuel Pricing: How OGRA’s 2026 Reform Works & Why App Alerts Protect Consumers",
        "type": "Blog Guide",
        "live_url": "https://zyphuel.netlify.app/blog/future-of-fuel-delivery-lahore/"
    },
    {
        "path": "/blog/download-zyphuel-apk-guide/",
        "name": "How to Download and Install Zyphuel APK: Biometrics, Live GPS Auto-Pinning & Daily Rate Sync",
        "type": "Blog Guide",
        "live_url": "https://zyphuel.netlify.app/blog/download-zyphuel-apk-guide/"
    },
    {
        "path": "/blog/generator-refueling-services-lahore/",
        "name": "Powering Through Load-Shedding: Industrial Generator Refueling & Direct Euro-V Diesel Logistics in Lahore",
        "type": "Blog Guide",
        "live_url": "https://zyphuel.netlify.app/blog/generator-refueling-services-lahore/"
    },
    {
        "path": "/blog/generator-diesel-lpg-delivery-lahore/",
        "name": "Commercial Generator Diesel & Sealed LPG Cylinder Refills: 2026 Safety Standards & Doorstep Delivery in Lahore",
        "type": "Blog Guide",
        "live_url": "https://zyphuel.netlify.app/blog/generator-diesel-lpg-delivery-lahore/"
    },
    {
        "path": "/blog/iot-telemetry-fuel-delivery/",
        "name": "Combating Pump Short-Fueling: Inside Zyphuel’s Calibrated Positive-Displacement Flow Meters & Cloud Telemetry",
        "type": "Blog Guide",
        "live_url": "https://zyphuel.netlify.app/blog/iot-telemetry-fuel-delivery/"
    },
    {
        "path": "/blog/zyphuel-calibrated-telemetry-fleet/",
        "name": "Mobile Energy Logistics in Lahore: Founder & CEO Muhammad Daniyal on Scaling Zyphuel",
        "type": "Blog Guide",
        "live_url": "https://zyphuel.netlify.app/blog/zyphuel-calibrated-telemetry-fleet/"
    }
]

# ----------------------------------------------------------------------
# 3. Special Error & Technical Feed Links
# ----------------------------------------------------------------------
SPECIAL_PAGES: List[Dict[str, str]] = [
    {
        "path": "/404.html",
        "name": "404 Error Page (Not Found Handler)",
        "type": "Special Page",
        "live_url": "https://zyphuel.netlify.app/404.html"
    }
]

TECHNICAL_FEEDS: List[Dict[str, str]] = [
    {
        "path": "/sitemap.xml",
        "name": "XML Sitemap (Search Engines)",
        "type": "Technical Feed",
        "live_url": "https://zyphuel.netlify.app/sitemap.xml"
    },
    {
        "path": "/robots.txt",
        "name": "Robots File (Crawler Directives)",
        "type": "Technical Feed",
        "live_url": "https://zyphuel.netlify.app/robots.txt"
    },
    {
        "path": "/feed.xml",
        "name": "RSS 2.0 Feed (Content Syndication)",
        "type": "Technical Feed",
        "live_url": "https://zyphuel.netlify.app/feed.xml"
    }
]

# ----------------------------------------------------------------------
# Strict Deduplication Engine
# Guarantees no route is duplicated even if trailing slashes or cases vary
# ----------------------------------------------------------------------
def deduplicate_routes(routes_list: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """
    Enforces strict uniqueness across all configured routes.
    Strips trailing slashes for comparison key so '/service' and '/service/'
    or accidental duplicates cannot coexist.
    """
    seen_keys = set()
    unique_routes: List[Dict[str, str]] = []
    
    for r in routes_list:
        raw_path = r["path"].strip()
        # Normalization key: lowercase and strip trailing slash (except root '/')
        norm_key = raw_path.lower()
        if norm_key != "/" and norm_key.endswith("/"):
            norm_key = norm_key.rstrip("/")
            
        if norm_key not in seen_keys:
            seen_keys.add(norm_key)
            unique_routes.append(r)
            
    return unique_routes

# All 17 Core Site Pages (10 Main + 6 Articles + 1 404 Handler)
ALL_SITE_PAGES = deduplicate_routes(MAIN_PAGES + BLOG_GUIDES + SPECIAL_PAGES)

# Master Page Routes Monitored by the Watchdog & Load Tester (Total 20 Unique Endpoints)
PAGE_ROUTES = deduplicate_routes(MAIN_PAGES + BLOG_GUIDES + SPECIAL_PAGES + TECHNICAL_FEEDS)

# ----------------------------------------------------------------------
# Internal Site Search Simulation (Strictly "Zyphuel" - Never Website Links)
# ----------------------------------------------------------------------
SEARCH_KEYWORDS = [
    "Zyphuel"
]

SEARCH_ENDPOINTS = [
    "/?s={query}",
    "/?search={query}",
    "/blog/?search={query}",
    "/services/?search={query}"
]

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
        "name": "Google PK",
        "home_url": "https://www.google.com.pk",
        "search_input_selector": "textarea[name='q'], input[name='q']",
        "url_template": "https://www.google.com.pk/search?q={query}&gl=pk&hl=en",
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
        "name": "Bing",
        "home_url": "https://www.bing.com",
        "search_input_selector": "input[name='q'], textarea[name='q']",
        "url_template": "https://www.bing.com/search?q={query}&cc=pk",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "DuckDuckGo",
        "home_url": "https://duckduckgo.com",
        "search_input_selector": "input[name='q']",
        "url_template": "https://html.duckduckgo.com/html/?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Yahoo Search",
        "home_url": "https://search.yahoo.com",
        "search_input_selector": "input[name='p']",
        "url_template": "https://search.yahoo.com/search?p={query}",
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
        "name": "Brave Search",
        "home_url": "https://search.brave.com",
        "search_input_selector": "input[name='q']",
        "url_template": "https://search.brave.com/search?q={query}",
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
SEO_READ_DWELL_MIN = 15  # seconds minimum to read page
SEO_READ_DWELL_MAX = 28  # seconds maximum to simulate deep user engagement
SEO_INTERNAL_LINKS_EXPLORE = 1  # clicks internal link to achieve 0% bounce rate

# ----------------------------------------------------------------------
# Continuous 86,400 Searches / Day & 7,200 Search Milestone Trigger
# 86,400 searches in 24 hours = 1 search per second non-stop
# Email Trigger: Exactly every 7,200 searches = 12 emails per day (86,400 / 7,200 = 12)
# ----------------------------------------------------------------------
SEARCH_TARGET_PER_DAY = 86400
SEARCH_INTERVAL_SECONDS = 1.0       # 1 search per second = 86,400/day
SEARCH_WORKERS = 4                  # Concurrent async workers to guarantee 86,400/day pace
SEARCHES_PER_EMAIL_MILESTONE = 7200 # Detailed email report sent every 7,200 searches
MILESTONES_PER_DAY = SEARCH_TARGET_PER_DAY // SEARCHES_PER_EMAIL_MILESTONE  # Exactly 12 per day

# ----------------------------------------------------------------------
# Email Notification Budget: Exactly 12 Emails / Day (Strictly within 10-15)
# 86,400 searches / 7,200 per email = 12 emails per day
# Time between emails: 7,200s (exactly 2 hours)
# Hard safety cap: 14 emails maximum per day (never exceeds 15)
# ----------------------------------------------------------------------
DAILY_EMAIL_TARGET = MILESTONES_PER_DAY  # Exactly 12 emails per day
MAX_EMAILS_PER_DAY = 14                  # Strict hard safety cap (never exceeds 15)
RUNS_PER_DAY = DAILY_EMAIL_TARGET

# Interval between email inspection cycles: 7,200 seconds = 2 hours
INTERVAL_SECONDS = 7200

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

