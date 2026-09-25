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

def load_or_update_state() -> int:
    """
    Tracks runs per day in STATE_FILE. Resets daily counter at midnight.
    Returns the current run number for today (e.g. 1 to 80).
    """
    today_str = str(date.today())
    state = {"date": today_str, "runs_today": 0, "total_runs_all_time": 0}

    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                saved = json.load(f)
                if saved.get("date") == today_str:
                    state["runs_today"] = saved.get("runs_today", 0)
                else:
                    state["runs_today"] = 0  # New day reset
                state["total_runs_all_time"] = saved.get("total_runs_all_time", 0)
        except Exception:
            pass

    state["runs_today"] += 1
    state["total_runs_all_time"] += 1
    state["last_run_iso"] = datetime.now().isoformat()

    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)
    except Exception as e:
        print(f"[-] Could not save state: {e}")

    return state["runs_today"]

async def execute_monitor_cycle(headless: bool = True) -> bool:
    """Performs one full cycle: Inspects all pages, captures proof, and dispatches email."""
    run_number = load_or_update_state()
    print("\n" + "#" * 76)
    print(f"⏰ EXECUTING WATCHDOG & SEO PROMOTION CYCLE [Run {run_number} of {RUNS_PER_DAY} for {date.today()}]")
    print(f"🎯 Target       : {TARGET_BASE_URL}")
    print(f"📧 Proof To     : {RECIPIENT_EMAIL}")
    print(f"🕒 Timestamp    : {datetime.now().strftime('%Y-%m-%d %I:%M:%S %p')}")
    print("#" * 76)

    try:
        results, seo_summary, screenshot_paths, duration = await run_full_site_inspection(
            headless=headless,
            run_number=run_number
        )
        
        email_sent = dispatch_email_report(
            run_number=run_number,
            total_runs_day=RUNS_PER_DAY,
            results=results,
            seo_summary=seo_summary,
            total_duration=duration,
            screenshot_paths=screenshot_paths
        )
        return True
    except Exception as e:
        print(f"\n❌ ERROR during watchdog cycle: {e}")
        import traceback
        traceback.print_exc()
        return False

async def daemon_loop(interval: int, headless: bool):
    """Continuous 24/7 background scheduler loop."""
    print("\n" + "=" * 76)
    print("🚀 ZYPHUEL 24/7 AUTONOMOUS WATCHDOG & SEO PROMOTER STARTED")
    print(f"⏱️  Interval       : Every {interval} seconds (~{interval // 60} minutes)")
    print(f"🔄 Daily Target   : {RUNS_PER_DAY} runs per 24 hours")
    print(f"📧 Proof Delivery : {RECIPIENT_EMAIL}")
    print("Press Ctrl+C to terminate.")
    print("=" * 76 + "\n")

    while True:
        cycle_start = time.time()
        await execute_monitor_cycle(headless=headless)
        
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

    args = parser.parse_args()

    headless = not args.no_headless

    if args.daemon:
        try:
            asyncio.run(daemon_loop(interval=args.interval, headless=headless))
        except KeyboardInterrupt:
            print("\n🛑 Watchdog daemon stopped by user.")
    else:
        # Default is single run
        asyncio.run(execute_monitor_cycle(headless=headless))

if __name__ == "__main__":
    main()
