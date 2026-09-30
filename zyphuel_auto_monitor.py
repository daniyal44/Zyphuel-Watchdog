"""
================================================================================
  🚀 Zyphuel 24/7 Autonomous Watchdog & SEO Promotion Dispatcher
  Schedule: 80 Runs / Day (Every 18 Minutes)
  Proof Recipient: m.daniyalkhan490@gmail.com
================================================================================
"""

import sys
import os
import json
import time
import asyncio
import argparse
from datetime import datetime, date
from pathlib import Path
from typing import Dict, Any, List, Optional

SCRIPT_DIR = Path(__file__).resolve().parent
os.chdir(SCRIPT_DIR)
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

# Ensure UTF-8 output on Windows consoles or safely redirect when running under pythonw.exe
if sys.stdout is None:
    try:
        sys.stdout = open(os.devnull, "w", encoding="utf-8")
    except Exception:
        pass
elif hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

if sys.stderr is None:
    try:
        sys.stderr = open(os.devnull, "w", encoding="utf-8")
    except Exception:
        pass
elif hasattr(sys.stderr, "reconfigure"):
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from config import (
    RUNS_PER_DAY,
    INTERVAL_SECONDS,
    STATE_FILE,
    RECIPIENT_EMAIL,
    TARGET_BASE_URL,
    PRIMARY_SEARCH_KEYWORD,
    SEARCH_TARGET_PER_DAY,
    DAILY_EMAIL_TARGET,
    MAX_EMAILS_PER_DAY,
    SEARCHES_PER_EMAIL_MILESTONE,
    MILESTONES_PER_DAY,
)
from browser_inspector import run_full_site_inspection
from email_notifier import dispatch_email_report
from search_engine_promoter import ZyphuelNonStopSearchEngine

def load_or_update_state(
    run_increment: bool = True,
    queries_count: int = 0,
    brand_count: int = 0,
    article_count: int = 0,
    clicks_count: int = 0,
    dwell_sec: float = 0.0,
    articles_read_count: int = 0
) -> Dict[str, Any]:
    """
    Tracks runs, queries, clicks, dwell time, searches today, and articles read in STATE_FILE.
    Resets daily counters at midnight.
    """
    today_str = str(date.today())
    default_state = {
        "date": today_str,
        "runs_today": 0,
        "total_runs_all_time": 0,
        "queries_today": 0,
        "brand_queries_today": 0,
        "article_queries_today": 0,
        "total_clicks_today": 0,
        "total_dwell_sec_today": 0.0,
        "articles_read_today": 0,
        "daily_search_target": SEARCH_TARGET_PER_DAY,
        "searches_per_email_milestone": SEARCHES_PER_EMAIL_MILESTONE,
        "total_milestones_per_day": MILESTONES_PER_DAY,
        "milestones_completed_today": 0,
        "searches_today": 0,
        "search_pace_per_sec": 1.0,
        "search_target_keyword": PRIMARY_SEARCH_KEYWORD,
        "emails_sent_today": 0,
        "max_emails_today": MAX_EMAILS_PER_DAY,
        "last_run_iso": datetime.now().isoformat()
    }
    state = default_state.copy()

    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                saved = json.load(f)
                if saved.get("date") == today_str:
                    state = {**default_state, **saved}
                else:
                    state["total_runs_all_time"] = saved.get("total_runs_all_time", 0)
                    state["total_searches_all_time"] = saved.get("total_searches_all_time", 0)
        except Exception:
            pass

    if run_increment:
        state["runs_today"] += 1
        state["total_runs_all_time"] += 1

    state["queries_today"] += queries_count
    state["brand_queries_today"] += brand_count
    state["article_queries_today"] += article_count
    state["total_clicks_today"] += clicks_count
    state["total_dwell_sec_today"] = round(state["total_dwell_sec_today"] + dwell_sec, 2)
    state["articles_read_today"] += articles_read_count
    state["daily_search_target"] = SEARCH_TARGET_PER_DAY
    state["searches_per_email_milestone"] = SEARCHES_PER_EMAIL_MILESTONE
    state["total_milestones_per_day"] = MILESTONES_PER_DAY
    state["milestones_completed_today"] = state.get("searches_today", 0) // SEARCHES_PER_EMAIL_MILESTONE
    state["search_target_keyword"] = PRIMARY_SEARCH_KEYWORD
    state["max_emails_today"] = MAX_EMAILS_PER_DAY
    state["last_run_iso"] = datetime.now().isoformat()

    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)
    except Exception as e:
        print(f"[-] Could not save state: {e}")

    return state

async def execute_monitor_cycle(headless: bool = True) -> bool:
    """Performs one full cycle: Inspects all pages, captures proof, and dispatches email."""
    initial_state = load_or_update_state(run_increment=True)
    run_number = initial_state["runs_today"]

    print("\n" + "#" * 76)
    print(f"⏰ EXECUTING WATCHDOG & SEO PROMOTION CYCLE [Run {run_number} of {RUNS_PER_DAY} for {date.today()}]")
    print(f"🎯 Target       : {TARGET_BASE_URL}")
    print(f"📧 Proof To     : {RECIPIENT_EMAIL} (Strict Budget: 10-15 Emails / Day)")
    print(f"⚡ Searches Today: {initial_state.get('searches_today', 0):,} / {SEARCH_TARGET_PER_DAY:,} ('{PRIMARY_SEARCH_KEYWORD}')")
    print(f"🕒 Timestamp    : {datetime.now().strftime('%Y-%m-%d %I:%M:%S %p')}")
    print("#" * 76)

    try:
        results, seo_summary, screenshot_paths, duration, video_paths = await run_full_site_inspection(
            headless=headless,
            run_number=run_number
        )
        
        # Calculate cycle metrics for daily accumulation
        promos = (seo_summary.get("all_promotions") or [seo_summary]) if seo_summary else []
        queries_cnt = len(promos)
        brand_cnt = sum(1 for p in promos if p.get("tier") == "brand" or "Brand" in p.get("category", "") or p.get("keyword") == PRIMARY_SEARCH_KEYWORD)
        article_cnt = sum(1 for p in promos if p.get("tier") == "article" or "Article" in p.get("category", ""))
        clicks_cnt = seo_summary.get("total_clicks", 0) if seo_summary else 0
        dwell_sec = seo_summary.get("total_website_stay_sec", 0.0) if seo_summary else 0.0
        articles_read_cnt = len(seo_summary.get("articles_read_in_cycle", [])) if seo_summary else 0

        final_state = load_or_update_state(
            run_increment=False,
            queries_count=queries_cnt,
            brand_count=brand_cnt,
            article_count=article_cnt,
            clicks_count=clicks_cnt,
            dwell_sec=dwell_sec,
            articles_read_count=articles_read_cnt
        )

        searches_now = final_state.get("searches_today", 0)
        milestone_num = max(1, min(MILESTONES_PER_DAY, searches_now // SEARCHES_PER_EMAIL_MILESTONE if searches_now >= SEARCHES_PER_EMAIL_MILESTONE else run_number))

        email_sent = dispatch_email_report(
            run_number=milestone_num,
            total_runs_day=MILESTONES_PER_DAY,
            results=results,
            seo_summary=seo_summary,
            total_duration=duration,
            screenshot_paths=screenshot_paths,
            video_paths=video_paths,
            state=final_state
        )
        return True
    except Exception as e:
        print(f"\n❌ ERROR during watchdog cycle: {e}")
        import traceback
        traceback.print_exc()
        return False

async def start_web_server(port: int = 8080):
    """Starts a lightweight status web server for Render / cloud hosting."""
    from aiohttp import web

    async def handle_root(request):
        st = {}
        if STATE_FILE.exists():
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    st = json.load(f)
            except Exception:
                pass
        
        searches = st.get("searches_today", 0)
        target = st.get("daily_search_target", SEARCH_TARGET_PER_DAY)
        pct = round((searches / target) * 100, 2) if target > 0 else 0.0
        m_num = st.get("milestones_completed_today", searches // 7200)
        emails = st.get("emails_sent_today", 0)
        
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Zyphuel 24/7 Cloud Watchdog & 86,400 Search Engine</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta http-equiv="refresh" content="10">
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0b0f19; color: #fff; margin: 0; padding: 24px; }}
        .card {{ max-width: 680px; margin: 0 auto; background: #131b2e; border: 1px solid #1e293b; border-radius: 12px; padding: 26px; box-shadow: 0 10px 25px rgba(0,0,0,0.5); }}
        .header {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #1e293b; padding-bottom: 14px; margin-bottom: 18px; }}
        .badge {{ background: #10b981; color: #fff; font-weight: 700; padding: 4px 12px; border-radius: 9999px; font-size: 11px; }}
        .progress-box {{ background: #090d16; border-radius: 8px; padding: 14px; margin: 16px 0; border: 1px solid #1e293b; }}
        .bar-bg {{ background: #1e293b; height: 12px; border-radius: 9999px; overflow: hidden; margin-top: 8px; }}
        .bar-fill {{ background: linear-gradient(90deg, #10b981, #38bdf8); height: 100%; border-radius: 9999px; width: {max(2.0, pct)}%; }}
        .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 18px 0; }}
        .stat {{ background: #090d16; border: 1px solid #1e293b; border-radius: 8px; padding: 12px; text-align: center; }}
        .stat-val {{ font-size: 18px; font-weight: 800; color: #38bdf8; margin-top: 4px; }}
        .stat-lbl {{ font-size: 11px; color: #94a3b8; text-transform: uppercase; }}
        .footer {{ font-size: 11px; color: #64748b; text-align: center; margin-top: 18px; }}
    </style>
</head>
<body>
    <div class="card">
        <div class="header">
            <div>
                <h2 style="margin: 0; font-size: 18px; color: #fff;">⚡ Zyphuel 24/7 Cloud Watchdog</h2>
                <div style="font-size: 12px; color: #94a3b8; margin-top: 4px;">Render Cloud Web Service • 100% Operational</div>
            </div>
            <span class="badge">● LIVE 24/7</span>
        </div>

        <div class="progress-box">
            <div style="display: flex; justify-content: space-between; font-size: 12px; font-weight: 600;">
                <span style="color: #38bdf8;">Daily Target: 86,400 Searches ('Zyphuel')</span>
                <span style="color: #4ade80;">{pct}% Achieved</span>
            </div>
            <div class="bar-bg">
                <div class="bar-fill"></div>
            </div>
            <div style="display: flex; justify-content: space-between; font-size: 11px; color: #64748b; margin-top: 6px;">
                <span>0 Searches</span>
                <span>Current: {searches:,}</span>
                <span>86,400 Target</span>
            </div>
        </div>

        <div class="grid">
            <div class="stat">
                <div class="stat-lbl">Target Query</div>
                <div class="stat-val">'Zyphuel'</div>
            </div>
            <div class="stat">
                <div class="stat-lbl">Milestone</div>
                <div class="stat-val">#{m_num} / 12</div>
            </div>
            <div class="stat">
                <div class="stat-lbl">Emails Today</div>
                <div class="stat-val">{emails} / 12</div>
            </div>
        </div>

        <div class="footer">
            Auto-refreshes every 10s • 1 search/second non-stop • Built for <a href="https://zyphuel.netlify.app" style="color: #38bdf8; text-decoration: none;" target="_blank">zyphuel.netlify.app</a>
        </div>
    </div>
</body>
</html>"""
        return web.Response(text=html, content_type="text/html")

    async def handle_health(request):
        st = {}
        if STATE_FILE.exists():
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    st = json.load(f)
            except Exception:
                pass
        return web.json_response({
            "status": "healthy",
            "service": "Zyphuel 24/7 Cloud Watchdog & 86,400 Search Engine",
            "target": TARGET_BASE_URL,
            "keyword": PRIMARY_SEARCH_KEYWORD,
            "searches_today": st.get("searches_today", 0),
            "milestone": st.get("milestones_completed_today", 0),
            "emails_sent_today": st.get("emails_sent_today", 0)
        })

    app = web.Application()
    app.router.add_get("/", handle_root)
    app.router.add_get("/health", handle_health)
    app.router.add_get("/status", handle_health)
    
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"🌐 Cloud Status Web Server listening on http://0.0.0.0:{port} (/ and /health)")
    return runner

async def daemon_loop(interval: int, headless: bool, max_cycles: Optional[int] = None, port: Optional[int] = None):
    """
    Continuous 24/7 background scheduler loop:
    1. Runs the 24/7 Non-Stop 86,400 Search Engine (1 search/sec for 'Zyphuel').
    2. Runs periodic visual website inspection & email proof delivery (12 emails/day, every 2 hours).
    3. Runs an HTTP status server on Render or cloud environments.
    """
    print("\n" + "=" * 76)
    print("🚀 ZYPHUEL 24/7 AUTONOMOUS WATCHDOG & 86,400 NON-STOP SEARCH ENGINE")
    print(f"⏱️  Watchdog Interval : Every {interval} seconds (~{interval // 60} minutes)")
    print(f"🔄 Daily Email Target: {RUNS_PER_DAY} milestone reports per day (STRICT 10-15 LIMIT)")
    print(f"⚡ Search Target     : {SEARCH_TARGET_PER_DAY:,} searches / day (1 per second non-stop)")
    print(f"🔑 Search Keyword    : STRICTLY '{PRIMARY_SEARCH_KEYWORD}'")
    if max_cycles:
        print(f"🎯 Cycles Limit      : Running {max_cycles} cycles in this session")
    print(f"📧 Proof Delivery    : {RECIPIENT_EMAIL}")
    print("=" * 76 + "\n")

    # Start optional cloud HTTP status server (for Render / Railway)
    web_runner = None
    server_port = port or os.environ.get("PORT")
    if server_port:
        try:
            web_runner = await start_web_server(int(server_port))
        except Exception as e_srv:
            print(f"[-] Notice: Could not start web server on port {server_port}: {e_srv}")

    # Start non-stop 86,400 search engine in background
    search_engine = ZyphuelNonStopSearchEngine(target_per_day=SEARCH_TARGET_PER_DAY, state_file=STATE_FILE)
    search_task = asyncio.create_task(search_engine.run_continuous_loop())

    cycle_count = 0
    try:
        while True:
            cycle_start = time.time()
            await execute_monitor_cycle(headless=headless)
            cycle_count += 1

            if max_cycles and cycle_count >= max_cycles:
                print(f"\n🏁 Completed all {max_cycles} scheduled cycles for this session. Exiting cleanly.")
                break

            elapsed = time.time() - cycle_start
            sleep_time = max(5, interval - elapsed)
            
            next_run_dt = datetime.fromtimestamp(time.time() + sleep_time)
            print(f"\n💤 Cycle complete. Next inspection & email proof at: {next_run_dt.strftime('%I:%M:%S %p')} (in {int(sleep_time)}s)")
            print(f"⚡ Background non-stop search engine actively searching '{PRIMARY_SEARCH_KEYWORD}' every second...")
            print("-" * 76)
            
            await asyncio.sleep(sleep_time)
    finally:
        if web_runner:
            try:
                await web_runner.cleanup()
            except Exception:
                pass
        search_engine.is_running = False
        search_task.cancel()
        try:
            await search_task
        except asyncio.CancelledError:
            pass

def main():
    parser = argparse.ArgumentParser(
        description="Zyphuel Autonomous 24/7 Browser Monitor, 86,400 Search Engine & Email Proof Dispatcher",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run a single inspection & SEO promotion cycle right now:
  python zyphuel_auto_monitor.py --single-run

  # Run only the 24/7 non-stop 86,400 search engine loop (1 search/sec for Zyphuel):
  python zyphuel_auto_monitor.py --search-only

  # Start 24/7 background daemon (86,400 searches/day + 12 emails/day every 2 hours):
  python zyphuel_auto_monitor.py --daemon
        """
    )
    parser.add_argument("--single-run", action="store_true", help="Run once immediately, send email proof, and exit")
    parser.add_argument("--search-only", action="store_true", help="Run 24/7 non-stop 86,400 searches/day for Zyphuel without full browser tests")
    parser.add_argument("--daemon", action="store_true", help="Run 24/7 continuous search engine + scheduled watchdog (12 emails/day)")
    parser.add_argument("--no-headless", action="store_true", help="Show visible browser window during execution")
    parser.add_argument("--interval", type=int, default=INTERVAL_SECONDS, help=f"Custom interval in seconds (default: {INTERVAL_SECONDS}s = 2 hours)")
    parser.add_argument("--max-cycles", type=int, default=None, help="Maximum number of cycles to execute before terminating")
    parser.add_argument("--port", type=int, default=None, help="HTTP server port for cloud hosting (Render/Railway)")

    args = parser.parse_args()

    headless = not args.no_headless

    if args.search_only:
        engine = ZyphuelNonStopSearchEngine(target_per_day=SEARCH_TARGET_PER_DAY, state_file=STATE_FILE)
        try:
            asyncio.run(engine.run_continuous_loop())
        except KeyboardInterrupt:
            print("\n🛑 Non-stop search engine stopped by user.")
    elif args.daemon:
        try:
            asyncio.run(daemon_loop(interval=args.interval, headless=headless, max_cycles=args.max_cycles, port=args.port))
        except KeyboardInterrupt:
            print("\n🛑 Watchdog daemon stopped by user.")
    else:
        # Default is single run
        asyncio.run(execute_monitor_cycle(headless=headless))

if __name__ == "__main__":
    main()

