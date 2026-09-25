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
        "path": "/sitemap/",
        "name": "HTML Sitemap (Website Directory for Users & Crawlers)",
        "type": "Main Page",
        "live_url": "https://zyphuel.netlify.app/sitemap/"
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
# Internal Site Search Simulation
# ----------------------------------------------------------------------
SEARCH_KEYWORDS = [
    "diesel delivery lahore",
    "generator refueling services",
    "iot telemetry tank monitoring",
    "zyphuel apk download",
    "lpg cylinder supply",
    "calibrated fuel fleet lahore",
    "commercial generator fuel supply",
    "emergency diesel delivery",
    "online fuel booking portal",
    "euro v diesel lahore doorstep",
    "load shedding generator refueling",
    "smart fuel delivery app"
]

SEARCH_ENDPOINTS = [
    "/?s={query}",
    "/?search={query}",
    "/blog/?search={query}",
    "/services/?search={query}"
]

# ----------------------------------------------------------------------
# Organic Search Engine & Google Promotion Settings
# ----------------------------------------------------------------------
SEO_KEYWORDS = [
    "Zyphuel",
    "Zyphuel fuel delivery",
    "Zyphuel Lahore",
    "Zyphuel generator diesel",
    "Zyphuel apk download guide",
    "generator refueling services Lahore Zyphuel",
    "diesel delivery Lahore Zyphuel",
    "Zyphuel iot telemetry fuel delivery",
    "Zyphuel calibrated telemetry fleet",
    "Zyphuel blog fuel delivery",
    "Zyphuel order fuel portal",
    "Zyphuel doorstep delivery Lahore",
    "Zyphuel emergency fuel delivery",
    "Zyphuel sitemap lahore"
]

SEO_SEARCH_ENGINES = [
    {
        "name": "Google",
        "url_template": "https://www.google.com/search?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "Bing",
        "url_template": "https://www.bing.com/search?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    },
    {
        "name": "DuckDuckGo",
        "url_template": "https://html.duckduckgo.com/html/?q={query}",
        "result_selector": "a[href*='zyphuel.netlify.app']",
    }
]

# Realistic Human Reading & Dwell Time for SEO Boost
SEO_READ_DWELL_MIN = 15  # seconds minimum to read page
SEO_READ_DWELL_MAX = 30  # seconds maximum to simulate deep user engagement
SEO_INTERNAL_LINKS_EXPLORE = 1  # clicks internal link to achieve 0% bounce rate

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

# Proof Screenshots
SCREENSHOT_DIR = BASE_DIR / "proof_screenshots"
MAX_EMAIL_ATTACHMENTS = 5  # Include SERP proof + page proofs

# ----------------------------------------------------------------------
# Scheduling Configuration
# ----------------------------------------------------------------------
RUNS_PER_DAY = 80
# 24 hours * 3600 seconds / 80 runs = 1080 seconds = 18 minutes
INTERVAL_SECONDS = int((24 * 3600) / RUNS_PER_DAY)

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
