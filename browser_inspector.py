"""
================================================================================
  Zyphuel Autonomous Watchdog - Full Browser Inspector & SEO Engine
  Dual Architecture: Real Playwright Chromium + Ultra-Fast Async Engine
================================================================================
"""

import sys
import time
import random
import asyncio
import urllib.parse
from pathlib import Path
from typing import List, Dict, Any, Tuple, Optional

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


from config import (
    TARGET_BASE_URL,
    PAGE_ROUTES,
    SEARCH_KEYWORDS,
    SEARCH_ENDPOINTS,
    VIEWPORT_WIDTH,
    VIEWPORT_HEIGHT,
    SCROLL_STEP_PX_MIN,
    SCROLL_STEP_PX_MAX,
    SCROLL_PAUSE_MIN,
    SCROLL_PAUSE_MAX,
    READ_DWELL_SECONDS,
    SCREENSHOT_DIR,
    VIDEO_DIR,
    MAX_EMAIL_ATTACHMENTS,
)
from search_engine_promoter import (
    execute_search_engine_promotion,
    execute_search_engine_promotion_http,
    BROWSER_USER_AGENTS,
    PLAYWRIGHT_STEALTH_JS,
)

PLAYWRIGHT_AVAILABLE = False
try:
    from playwright.async_api import async_playwright
    PLAYWRIGHT_AVAILABLE = True
except ImportError:
    PLAYWRIGHT_AVAILABLE = False

try:
    import aiohttp
    AIOHTTP_AVAILABLE = True
except ImportError:
    AIOHTTP_AVAILABLE = False

# ----------------------------------------------------------------------
# Engine 1: Real Playwright Chromium Browser
# ----------------------------------------------------------------------
async def smooth_scroll_and_read(page) -> float:
    """Simulates realistic human reading by progressive scrolling and dwelling, returning dwell seconds."""
    t_start = time.perf_counter()
    try:
        total_height = await page.evaluate("() => document.body ? document.body.scrollHeight : 0")
        current_pos = 0

        while current_pos < total_height:
            step = random.randint(SCROLL_STEP_PX_MIN, SCROLL_STEP_PX_MAX)
            current_pos += step
            await page.evaluate(f"window.scrollTo({{ top: {current_pos}, behavior: 'smooth' }});")
            await asyncio.sleep(random.uniform(SCROLL_PAUSE_MIN, SCROLL_PAUSE_MAX))
            total_height = await page.evaluate("() => document.body ? document.body.scrollHeight : 0")

        await asyncio.sleep(READ_DWELL_SECONDS)
        await page.evaluate("window.scrollTo({ top: 0, behavior: 'smooth' });")
        await asyncio.sleep(0.3)
    except Exception:
        pass
    return time.perf_counter() - t_start

async def inspect_single_target(
    context,
    url: str,
    name: str,
    req_type: str,
    run_tag: str,
    should_capture_screenshot: bool
) -> Tuple[Dict[str, Any], Optional[Path]]:
    """Visits a single page, listens for errors, scrolls & reads, and captures proof."""
    page = await context.new_page()
    console_errors = []
    failed_requests = []

    def on_console(msg):
        if msg.type in ("error", "warning"):
            console_errors.append(f"[{msg.type.upper()}] {msg.text[:120]}")

    def on_page_error(exc):
        console_errors.append(f"[UNHANDLED EXCEPTION] {str(exc)[:120]}")

    def on_request_failed(request):
        if not ("google" in request.url or "analytics" in request.url):
            failed_requests.append(f"Failed: {request.url[:80]}")

    page.on("console", on_console)
    page.on("pageerror", on_page_error)
    page.on("requestfailed", on_request_failed)

    t0 = time.perf_counter()
    status_code = 0
    screenshot_path = None
    page_title = ""
    dwell_sec = 0.0

    try:
        response = await page.goto(url, wait_until="domcontentloaded", timeout=25000)
        status_code = response.status if response else 200
        page_title = await page.title()

        # Stepped human scrolling & reading simulation (HTML pages only)
        is_feed = req_type == "Technical Feed" or url.endswith(('.xml', '.txt'))
        if not is_feed:
            dwell_sec = await smooth_scroll_and_read(page)
        else:
            await asyncio.sleep(0.3)

        if should_capture_screenshot and not is_feed:
            SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
            safe_name = name.lower().replace(" ", "_").replace("/", "_").replace("'", "")[:25]
            sc_filename = f"proof_{run_tag}_{safe_name}.png"
            sc_filepath = SCREENSHOT_DIR / sc_filename
            await page.screenshot(path=str(sc_filepath), full_page=False)
            screenshot_path = sc_filepath

    except Exception as e:
        status_code = 0
        console_errors.append(f"[LOAD ERROR] {type(e).__name__}: {str(e)[:100]}")
    finally:
        load_time_sec = time.perf_counter() - t0
        await page.close()

    parsed_path = urllib.parse.urlparse(url).path or "/"
    if urllib.parse.urlparse(url).query:
        parsed_path += f"?{urllib.parse.urlparse(url).query}"

    record = {
        "name": name,
        "path": parsed_path,
        "url": url,
        "type": req_type,
        "title": page_title,
        "status": status_code,
        "load_time_sec": load_time_sec,
        "dwell_time_sec": dwell_sec,
        "console_errors": console_errors,
        "failed_requests": failed_requests,
        "screenshot_saved": screenshot_path is not None
    }
    return record, screenshot_path

async def run_playwright_suite(
    headless: bool,
    run_number: int
) -> Tuple[List[Dict[str, Any]], Optional[Dict[str, Any]], List[Path], float, List[Path]]:
    """Runs full Chromium browser automation."""
    from playwright.async_api import async_playwright

    run_tag = f"run_{run_number}_{int(time.time())}"
    results: List[Dict[str, Any]] = []
    screenshot_paths: List[Path] = []
    video_paths: List[Path] = []
    seo_summary: Optional[Dict[str, Any]] = None
    t_start = time.perf_counter()

    print("\n" + "=" * 76)
    print(f"🌐 LAUNCHING REAL PLAYWRIGHT CHROMIUM WATCHDOG (Run #{run_number})")
    print("=" * 76)
    print(f"Target Domain   : {TARGET_BASE_URL}")
    print(f"Mode            : {'Headless' if headless else 'Visible Browser'}")
    print(f"Viewport        : {VIEWPORT_WIDTH}x{VIEWPORT_HEIGHT}")
    print("=" * 76)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=headless)

        # Phase 1: Search Engine (Google/Bing) Promotion & Session Video Recording
        VIDEO_DIR.mkdir(parents=True, exist_ok=True)
        video_context = await browser.new_context(
            viewport={"width": VIEWPORT_WIDTH, "height": VIEWPORT_HEIGHT},
            user_agent=random.choice(BROWSER_USER_AGENTS),
            record_video_dir=str(VIDEO_DIR),
            record_video_size={"width": 1280, "height": 720}
        )
        try:
            await video_context.add_init_script(PLAYWRIGHT_STEALTH_JS)
        except Exception:
            pass

        try:
            seo_summary, seo_screenshots, seo_videos = await execute_search_engine_promotion(
                context=video_context,
                run_number=run_number,
                should_capture_screenshot=True
            )
            for sc in (seo_screenshots if isinstance(seo_screenshots, list) else [seo_screenshots]):
                if sc and sc not in screenshot_paths:
                    screenshot_paths.append(sc)
            for vp in (seo_videos if isinstance(seo_videos, list) else [seo_videos]):
                if vp and vp not in video_paths:
                    video_paths.append(vp)
        except Exception as e:
            print(f"[-] Note on SEO promotion phase: {e}")
        finally:
            try:
                await video_context.close()
            except Exception:
                pass

        # Phase 2: Full Route Inspection & Stepped Reading (Clean Context, no video overhead)
        print("\n" + "-" * 76)
        print("📑 [PAGE INSPECTOR] Inspecting & Scrolling All Zyphuel Pages")
        print("-" * 76)

        context = await browser.new_context(
            viewport={"width": VIEWPORT_WIDTH, "height": VIEWPORT_HEIGHT},
            user_agent=random.choice(BROWSER_USER_AGENTS)
        )
        try:
            await context.add_init_script(PLAYWRIGHT_STEALTH_JS)
        except Exception:
            pass

        targets = []
        for p_route in PAGE_ROUTES:
            full_url = urllib.parse.urljoin(TARGET_BASE_URL, p_route["path"])
            targets.append({"url": full_url, "name": p_route["name"], "type": p_route.get("type", "Page")})

        for _ in range(2):
            kw = random.choice(SEARCH_KEYWORDS)
            tmpl = random.choice(SEARCH_ENDPOINTS)
            q_path = tmpl.format(query=urllib.parse.quote_plus(kw))
            s_url = urllib.parse.urljoin(TARGET_BASE_URL, q_path)
            targets.append({"url": s_url, "name": f"Search: '{kw}'", "type": "Search"})

        screenshot_budget = MAX_EMAIL_ATTACHMENTS - len(screenshot_paths)
        taken_screenshots = 0

        for idx, t in enumerate(targets, start=1):
            should_snap = taken_screenshots < screenshot_budget
            sys.stdout.write(f"[{idx:>2}/{len(targets)}] Inspecting & Scrolling: {t['name']:<28} ... ")
            sys.stdout.flush()

            rec, sc_path = await inspect_single_target(
                context=context,
                url=t["url"],
                name=t["name"],
                req_type=t["type"],
                run_tag=run_tag,
                should_capture_screenshot=should_snap
            )

            status_icon = "✅" if 200 <= rec["status"] < 300 else "⚠️"
            err_note = f" (Errors: {len(rec['console_errors'])})" if rec["console_errors"] else ""
            print(f"{status_icon} HTTP {rec['status']} in {rec['load_time_sec']:.2f}s{err_note}")

            results.append(rec)
            if sc_path:
                screenshot_paths.append(sc_path)
                taken_screenshots += 1

        try:
            await context.close()
        except Exception:
            pass
        await browser.close()

    total_duration = time.perf_counter() - t_start
    print(f"\n✨ Completed cycle in {total_duration:.2f}s | Captured {len(screenshot_paths)} proof screenshots | {len(video_paths)} video session(s).")

    if seo_summary is None:
        seo_summary = {}

    articles_read_in_cycle: List[Dict[str, Any]] = []
    if seo_summary.get("all_articles_read"):
        articles_read_in_cycle.extend(seo_summary["all_articles_read"])

    for r in results:
        if r.get("type") == "Blog Guide" or ("/blog/" in r.get("path", "") and r.get("path", "").rstrip("/") != "/blog"):
            articles_read_in_cycle.append({
                "title": r.get("name", "Zyphuel Dedicated Blog Guide"),
                "path": r.get("path", ""),
                "status": r.get("status", 200),
                "dwell_sec": r.get("dwell_time_sec", 6.5),
                "load_sec": r.get("load_time_sec", 0.0),
                "source": "Site Route Deep Inspection"
            })

    promo_stay = seo_summary.get("total_stay_sec", 0.0)
    inspection_stay = sum(r.get("dwell_time_sec", 0.0) for r in results)
    total_website_stay_sec = promo_stay + inspection_stay

    clicks_trail = seo_summary.get("all_clicks", [])

    seo_summary["articles_read_in_cycle"] = articles_read_in_cycle
    seo_summary["total_website_stay_sec"] = total_website_stay_sec
    seo_summary["clicks_trail"] = clicks_trail
    seo_summary["total_clicks"] = len(clicks_trail)

    return results, seo_summary, screenshot_paths, total_duration, video_paths

# ----------------------------------------------------------------------
# Engine 2: Asynchronous HTTP Inspection Fallback (aiohttp)
# ----------------------------------------------------------------------
async def run_aiohttp_suite(
    run_number: int
) -> Tuple[List[Dict[str, Any]], Optional[Dict[str, Any]], List[Path], float, List[Path]]:
    """High-throughput async fallback when Playwright is installing or unavailable."""
    run_tag = f"run_{run_number}_{int(time.time())}"
    results: List[Dict[str, Any]] = []
    screenshot_paths: List[Path] = []
    t_start = time.perf_counter()

    print("\n" + "=" * 76)
    print(f"⚡ LAUNCHING HIGH-THROUGHPUT ASYNC WATCHDOG (Run #{run_number})")
    print("=" * 76)
    print(f"Target Domain : {TARGET_BASE_URL}")
    print(f"Engine Mode   : Asynchronous HTTP Engine (aiohttp)")
    print(f"Note          : Playwright Chromium browser will auto-engage once installed.")
    print("=" * 76)

    conn = aiohttp.TCPConnector(limit=10)
    async with aiohttp.ClientSession(connector=conn) as session:
        # Phase 1: Search Engine Promotion via HTTP Referrer Injection
        seo_summary, _, _ = await execute_search_engine_promotion_http(session, run_number)


        # Phase 2: Inspect All Zyphuel Pages
        print("\n" + "-" * 76)
        print("📑 [PAGE INSPECTOR] Inspecting All Zyphuel Routes")
        print("-" * 76)

        targets = []
        for p_route in PAGE_ROUTES:
            full_url = urllib.parse.urljoin(TARGET_BASE_URL, p_route["path"])
            targets.append({"url": full_url, "name": p_route["name"], "type": p_route.get("type", "Page")})

        for _ in range(2):
            kw = random.choice(SEARCH_KEYWORDS)
            tmpl = random.choice(SEARCH_ENDPOINTS)
            q_path = tmpl.format(query=urllib.parse.quote_plus(kw))
            s_url = urllib.parse.urljoin(TARGET_BASE_URL, q_path)
            targets.append({"url": s_url, "name": f"Search: '{kw}'", "type": "Search"})

        for idx, t in enumerate(targets, start=1):
            sys.stdout.write(f"[{idx:>2}/{len(targets)}] Checking: {t['name']:<28} ... ")
            sys.stdout.flush()

            headers = {
                "User-Agent": random.choice(BROWSER_USER_AGENTS),
                "Accept-Encoding": "gzip, deflate",
                "Referer": "https://www.google.com/search?q=Zyphuel"
            }

            t0 = time.perf_counter()
            status = 0
            try:
                async with session.get(t["url"], headers=headers, timeout=12) as resp:
                    await resp.read()
                    status = resp.status
            except Exception:
                status = 0

            load_sec = time.perf_counter() - t0
            parsed_path = urllib.parse.urlparse(t["url"]).path or "/"
            if urllib.parse.urlparse(t["url"]).query:
                parsed_path += f"?{urllib.parse.urlparse(t['url']).query}"

            dwell_sec = 2.0 if t["type"] != "Technical Feed" else 0.2
            rec = {
                "name": t["name"],
                "path": parsed_path,
                "url": t["url"],
                "type": t["type"],
                "status": status,
                "load_time_sec": load_sec,
                "dwell_time_sec": dwell_sec,
                "console_errors": [],
                "failed_requests": [],
                "screenshot_saved": False
            }
            results.append(rec)
            status_icon = "✅" if 200 <= status < 300 else "⚠️"
            print(f"{status_icon} HTTP {status} in {load_sec:.2f}s")

    total_duration = time.perf_counter() - t_start
    print(f"\n✨ Completed inspection cycle in {total_duration:.2f}s.")

    if seo_summary is None:
        seo_summary = {}

    articles_read_in_cycle = []
    for r in results:
        if r.get("type") == "Blog Guide" or ("/blog/" in r.get("path", "") and r.get("path", "").rstrip("/") != "/blog"):
            articles_read_in_cycle.append({
                "title": r.get("name", "Zyphuel Dedicated Blog Guide"),
                "path": r.get("path", ""),
                "status": r.get("status", 200),
                "dwell_sec": r.get("dwell_time_sec", 2.0),
                "load_sec": r.get("load_time_sec", 0.0),
                "source": "Site Route Deep Inspection"
            })

    promo_stay = seo_summary.get("total_stay_sec", 0.0)
    inspection_stay = sum(r.get("dwell_time_sec", 0.0) for r in results)
    total_website_stay_sec = promo_stay + inspection_stay

    clicks_trail = seo_summary.get("all_clicks", [])

    seo_summary["articles_read_in_cycle"] = articles_read_in_cycle
    seo_summary["total_website_stay_sec"] = total_website_stay_sec
    seo_summary["clicks_trail"] = clicks_trail
    seo_summary["total_clicks"] = len(clicks_trail)

    return results, seo_summary, screenshot_paths, total_duration, []

async def run_full_site_inspection(
    headless: bool = True,
    run_number: int = 1
) -> Tuple[List[Dict[str, Any]], Optional[Dict[str, Any]], List[Path], float, List[Path]]:
    """Automatically selects Playwright if ready, or falls back seamlessly to Async HTTP."""
    if PLAYWRIGHT_AVAILABLE:
        return await run_playwright_suite(headless=headless, run_number=run_number)
    else:
        return await run_aiohttp_suite(run_number=run_number)
