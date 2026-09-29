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

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from config import (
    RUNS_PER_DAY,
    INTERVAL_SECONDS,
    STATE_FILE,
    RECIPIENT_EMAIL,
    TARGET_BASE_URL,
)
from browser_inspector import run_full_site_inspection
from email_notifier import dispatch_email_report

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
    Tracks runs, queries, clicks, dwell time, and articles read per day in STATE_FILE.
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
    print(f"📧 Proof To     : {RECIPIENT_EMAIL}")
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
        brand_cnt = sum(1 for p in promos if p.get("tier") == "brand" or "Brand" in p.get("category", ""))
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

        email_sent = dispatch_email_report(
            run_number=run_number,
            total_runs_day=RUNS_PER_DAY,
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

async def daemon_loop(interval: int, headless: bool, max_cycles: Optional[int] = None):
    """Continuous 24/7 background scheduler loop."""
    print("\n" + "=" * 76)
    print("🚀 ZYPHUEL 24/7 AUTONOMOUS WATCHDOG & SEO PROMOTER STARTED")
    print(f"⏱️  Interval       : Every {interval} seconds (~{interval // 60} minutes)")
    print(f"🔄 Daily Target   : {RUNS_PER_DAY} runs per 24 hours")
    if max_cycles:
        print(f"🎯 Cycles Limit   : Running {max_cycles} cycles in this session")
    print(f"📧 Proof Delivery : {RECIPIENT_EMAIL}")
    print("=" * 76 + "\n")

    cycle_count = 0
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
        print(f"\n💤 Cycle complete. Next check scheduled at: {next_run_dt.strftime('%I:%M:%S %p')} (in {int(sleep_time)}s)")
        print("-" * 76)
        
        try:
            await asyncio.sleep(sleep_time)
        except asyncio.CancelledError:
            break

def main():
    parser = argparse.ArgumentParser(
        description="Zyphuel Autonomous 24/7 Browser Monitor, SEO Promoter & Email Proof Dispatcher",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run a single inspection & SEO promotion cycle right now:
  python zyphuel_auto_monitor.py --single-run

  # Run with a visible browser window (watch it search & read):
  python zyphuel_auto_monitor.py --single-run --no-headless

  # Start 24/7 background daemon (80 runs per day, every 18 mins):
  python zyphuel_auto_monitor.py --daemon
        """
    )
    parser.add_argument("--single-run", action="store_true", help="Run once immediately, send email proof, and exit")
    parser.add_argument("--daemon", action="store_true", help="Run continuously every 18 minutes (80 times per day)")
    parser.add_argument("--no-headless", action="store_true", help="Show visible browser window during execution")
    parser.add_argument("--interval", type=int, default=INTERVAL_SECONDS, help=f"Custom interval in seconds (default: {INTERVAL_SECONDS}s = 18 mins)")
    parser.add_argument("--max-cycles", type=int, default=None, help="Maximum number of cycles to execute before terminating")

    args = parser.parse_args()

    headless = not args.no_headless

    if args.daemon:
        try:
            asyncio.run(daemon_loop(interval=args.interval, headless=headless, max_cycles=args.max_cycles))
        except KeyboardInterrupt:
            print("\n🛑 Watchdog daemon stopped by user.")
    else:
        # Default is single run
        asyncio.run(execute_monitor_cycle(headless=headless))

if __name__ == "__main__":
    main()
