"""
================================================================================
  Zyphuel 24/7 Autonomous Watchdog & SEO Promotion Configuration
================================================================================
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file if present
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# ----------------------------------------------------------------------
# Target Domain & Routes
# ----------------------------------------------------------------------
TARGET_BASE_URL = "https://zyphuel.netlify.app"
SEO_TARGET_DOMAIN = "zyphuel.netlify.app"

PAGE_ROUTES = [
    {"path": "/", "name": "Homepage"},
    {"path": "/services", "name": "Services"},
    {"path": "/about", "name": "About Us"},
    {"path": "/blog", "name": "Blog Directory"},
    {"path": "/blog/download-zyphuel-apk-guide", "name": "APK Guide"},
    {"path": "/blog/future-of-fuel-delivery-lahore", "name": "Future of Fuel Delivery"},
    {"path": "/blog/generator-diesel-lpg-delivery-lahore", "name": "Generator Diesel & LPG"},
    {"path": "/blog/generator-refueling-services-lahore", "name": "Refueling Services Lahore"},
    {"path": "/blog/iot-telemetry-fuel-delivery", "name": "IoT Telemetry"},
    {"path": "/blog/zyphuel-calibrated-telemetry-fleet", "name": "Calibrated Telemetry Fleet"},
    {"path": "/contact", "name": "Contact Page"},
    {"path": "/download", "name": "Download App"},
]

# Internal Site Search Simulation
SEARCH_KEYWORDS = [
    "diesel delivery lahore",
    "generator refueling services",
    "iot telemetry tank monitoring",
    "zyphuel apk download",
    "lpg cylinder supply",
    "calibrated fuel fleet lahore",
    "commercial generator fuel supply",
    "emergency diesel delivery"
]

SEARCH_ENDPOINTS = [
    "/?s={query}",
    "/?search={query}",
    "/blog?search={query}",
    "/services?search={query}"
]

# ----------------------------------------------------------------------
# Organic Search Engine & Google Promotion Settings
# ----------------------------------------------------------------------
# Real search queries to execute on search engines to boost brand association & CTR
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
    "Zyphuel blog fuel delivery"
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
SEO_READ_DWELL_MIN = 20  # seconds minimum to read page
SEO_READ_DWELL_MAX = 40  # seconds maximum to simulate deep user engagement
SEO_INTERNAL_LINKS_EXPLORE = 1  # clicks internal link to reduce bounce rate to 0%

# ----------------------------------------------------------------------
# Browser Automation Settings (Playwright)
# ----------------------------------------------------------------------
VIEWPORT_WIDTH = 1920
VIEWPORT_HEIGHT = 1080

SCROLL_STEP_PX_MIN = 300
SCROLL_STEP_PX_MAX = 520
SCROLL_PAUSE_MIN = 0.5   # seconds between scroll steps
SCROLL_PAUSE_MAX = 1.0   # seconds
READ_DWELL_SECONDS = 1.8 # pause at sections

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
