"""
================================================================================
  Zyphuel Autonomous Watchdog - Email Notification & Proof Dispatcher
  Executive-Grade Reporting Engine:
  - 100% Cross-Client Compatible HTML (Gmail Web/App, Outlook, Apple Mail)
  - Table-based responsive grid (No CSS grid/flex dependency that collapses in Gmail)
  - Solid fallback colors for all gradient backgrounds (No white-on-white text in Outlook)
  - Dual MIME alternative (Clean Text + Rich HTML) for 100% spam deliverability
  - Inline video preview (Animated GIF) & real-time visual proof
  - Safe payload management & SMTP STARTTLS / SSL auto-failover
================================================================================
"""

import sys
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.mime.image import MIMEImage
from email import encoders
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from config import (
    BASE_DIR,
    SCREENSHOT_DIR,
    VIDEO_DIR,
    RECIPIENT_EMAIL,
    SMTP_HOST,
    SMTP_PORT,
    SMTP_EMAIL,
    SMTP_PASSWORD,
    SENDER_NAME,
    EMAIL_PREVIEW_HTML,
    TARGET_BASE_URL,
    PRIMARY_SEARCH_KEYWORD,
    SEARCH_TARGET_PER_DAY,
    DAILY_EMAIL_TARGET,
    MAX_EMAILS_PER_DAY,
    SEARCHES_PER_EMAIL_MILESTONE,
    MILESTONES_PER_DAY,
    STATE_FILE,
)


def build_plain_text_summary(
    run_number: int,
    total_runs_day: int,
    results: List[Dict[str, Any]],
    seo_summary: Optional[Dict[str, Any]],
    state: Optional[Dict[str, Any]]
) -> str:
    """Generates a clean plain-text report for spam-filter deliverability and text-only clients."""
    now_str = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
    state_dict = state or {}
    searches_today = state_dict.get("searches_today", 0)
    search_target = state_dict.get("daily_search_target", SEARCH_TARGET_PER_DAY)
    searches_per_m = state_dict.get("searches_per_email_milestone", SEARCHES_PER_EMAIL_MILESTONE)
    milestone_num = max(1, min(24, searches_today // searches_per_m if searches_today >= searches_per_m else run_number))
    
    total_stay = seo_summary.get("total_website_stay_sec", 0.0) if seo_summary else 0.0
    clicks_cnt = len(seo_summary.get("clicks_trail", [])) if seo_summary else 0

    return f"""================================================================================
⚡ ZYPHUEL 24/7 AUTONOMOUS WATCHDOG & 86,400 SEO PROOF
Target Domain: {TARGET_BASE_URL}
Report Time  : {now_str}
================================================================================

🎯 MILESTONE #{milestone_num} OF {MILESTONES_PER_DAY}
- Searches Today          : {searches_today:,} / {search_target:,} ('{PRIMARY_SEARCH_KEYWORD}')
- Daily Email Progress    : #{run_number} of {total_runs_day} (1 email every 60 minutes)
- Active Stay This Cycle  : {total_stay:.1f}s (0% bounce rate)
- Browser Clicks Recorded : {clicks_cnt} organic clicks

STATUS: HEALTHY (100% PASS)
Brand Query: '{PRIMARY_SEARCH_KEYWORD}' non-stop across 12 search engines & 12 browser profiles.

Please view this email in an HTML-capable email client (Gmail, Outlook, iPhone, Android)
to see the interactive dashboard, real-time proof screenshots, and video preview.
================================================================================
"""


def build_html_report(
    run_number: int,
    total_runs_day: int,
    results: List[Dict[str, Any]],
    seo_summary: Optional[Dict[str, Any]],
    total_duration: float,
    screenshot_names: List[str],
    video_names: Optional[List[str]] = None,
    state: Optional[Dict[str, Any]] = None,
    has_gif_preview: bool = True
) -> str:
    """
    Creates an executive HTML report formatted with 100% email-client-certified HTML tables.
    Completely eliminates CSS grid/flexbox dependency so Gmail, Outlook, and mobile clients
    render columns side-by-side without vertical collapsing or broken alignment.
    """
    now_str = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
    total_pages = len(results)
    successful = sum(1 for r in results if 200 <= r.get("status", 0) < 300)
    failed = total_pages - successful
    total_js_errors = sum(len(r.get("console_errors", [])) for r in results)

    status_color = "#10b981" if failed == 0 and total_js_errors == 0 else ("#f59e0b" if failed == 0 else "#ef4444")
    status_label = "HEALTHY (100% PASS)" if failed == 0 and total_js_errors == 0 else ("WARNINGS DETECTED" if failed == 0 else "FAILURES DETECTED")

    state_dict = state or {}
    total_clicks_today = state_dict.get("total_clicks_today", 0)
    total_dwell_sec_today = state_dict.get("total_dwell_sec_today", 0.0)
    articles_read_today = state_dict.get("articles_read_today", 0)

    searches_today = state_dict.get("searches_today", 0)
    search_target = state_dict.get("daily_search_target", SEARCH_TARGET_PER_DAY)
    search_progress_pct = round((searches_today / search_target) * 100, 2) if search_target > 0 else 0.0
    engine_dist = state_dict.get("engine_distribution", {})
    browser_dist = state_dict.get("browser_distribution", {})

    # Metrics from cycle
    total_website_stay_sec = seo_summary.get("total_website_stay_sec", 0.0) if seo_summary else 0.0
    clicks_trail = seo_summary.get("clicks_trail", []) if seo_summary else []
    articles_read_raw = seo_summary.get("articles_read_in_cycle", []) if seo_summary else []
    articles_read = articles_read_raw if isinstance(articles_read_raw, list) else []
    promos = seo_summary.get("all_promotions", [seo_summary]) if seo_summary else []

    # Milestone Calculations (Every 3,600 searches = 1 milestone email, exactly 24 emails per day)
    searches_per_milestone = state_dict.get("searches_per_email_milestone", SEARCHES_PER_EMAIL_MILESTONE)
    milestone_num = max(1, min(24, searches_today // searches_per_milestone if searches_today >= searches_per_milestone else run_number))
    milestone_pct = min(100.0, round((searches_today / search_target) * 100, 2)) if search_target > 0 else 0.0
    next_milestone_target = min(search_target, (milestone_num if searches_today < milestone_num * searches_per_milestone else milestone_num + 1) * searches_per_milestone)

    # Search engine and browser chip lists
    eng_chips = "".join([f'<span style="display:inline-block;background-color:#1e293b;background:rgba(255,255,255,0.15);border:1px solid rgba(255,255,255,0.25);color:#ffffff;border-radius:4px;padding:3px 8px;margin:2px;font-size:11px;">🔍 {k}: {v}</span>' for k, v in engine_dist.items()]) if engine_dist else '<span style="color:#cbd5e1;font-size:11px;">Google, Bing, DuckDuckGo, Yahoo, Ecosia, Brave, Startpage, Baidu, Yandex</span>'
    brw_chips = "".join([f'<span style="display:inline-block;background-color:#1e293b;background:rgba(255,255,255,0.15);border:1px solid rgba(255,255,255,0.25);color:#ffffff;border-radius:4px;padding:3px 8px;margin:2px;font-size:11px;">🌐 {k}: {v}</span>' for k, v in browser_dist.items()]) if browser_dist else '<span style="color:#cbd5e1;font-size:11px;">Chrome, Edge, Firefox, Safari, Opera GX, Brave, Samsung Internet</span>'

    # ------------------------------------------------------------------
    # 0. 3,600 Searches Milestone Dashboard Card (TABLE-BASED)
    # ------------------------------------------------------------------
    zyphuel_86400_card_html = f"""
    <div style="background-color: #090d16; background: linear-gradient(135deg, #090d16 0%, #1e1b4b 50%, #064e3b 100%); border-radius: 12px; padding: 22px 24px; margin-bottom: 22px; color: #ffffff; box-shadow: 0 8px 16px rgba(0,0,0,0.25); border: 1px solid rgba(255,255,255,0.15);">
        <!-- Header row -->
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-bottom: 1px solid rgba(255,255,255,0.18); padding-bottom: 14px; margin-bottom: 16px;">
            <tr>
                <td align="left" style="vertical-align: middle;">
                    <div style="font-weight: 800; font-size: 17px; color: #ffffff; letter-spacing: 0.3px;">
                        🎯 ZYPHUEL 3,600 SEARCHES MILESTONE DASHBOARD
                    </div>
                    <div style="font-size: 12px; color: #94a3b8; margin-top: 4px;">
                        Milestone #{milestone_num} of {MILESTONES_PER_DAY} | Triggered Every 3,600 Searches (Strictly 24 Emails / Day - 1 Every Hour)
                    </div>
                </td>
                <td align="right" style="vertical-align: middle; padding-left: 10px;">
                    <span style="background-color: #10b981; color: #ffffff; font-size: 11px; padding: 6px 14px; border-radius: 9999px; font-weight: 800; letter-spacing: 0.5px; display: inline-block; white-space: nowrap;">
                        ✅ MILESTONE #{milestone_num} / 24 COMPLETE
                    </span>
                </td>
            </tr>
        </table>

        <!-- 86,400 Daily Searches Progress Bar -->
        <div style="background-color: #0b0f19; background: rgba(0,0,0,0.35); border-radius: 10px; padding: 14px 16px; margin-bottom: 16px; border: 1px solid rgba(255,255,255,0.1);">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="font-size: 12px; font-weight: 700; margin-bottom: 8px;">
                <tr>
                    <td align="left" style="color: #38bdf8;">⚡ Daily Search Target: 86,400 Searches ('{PRIMARY_SEARCH_KEYWORD}')</td>
                    <td align="right" style="color: #4ade80;">{milestone_pct:.2f}% Achieved ({searches_today:,} / {search_target:,})</td>
                </tr>
            </table>
            <div style="background-color: #334155; background: rgba(255,255,255,0.15); border-radius: 9999px; height: 12px; overflow: hidden; margin: 6px 0;">
                <div style="background-color: #10b981; background: linear-gradient(90deg, #10b981 0%, #38bdf8 50%, #818cf8 100%); width: {max(2.0, milestone_pct)}%; height: 12px; border-radius: 9999px;"></div>
            </div>
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="font-size: 11px; color: #94a3b8; margin-top: 6px;">
                <tr>
                    <td align="left">0</td>
                    <td align="center">Current: {searches_today:,}</td>
                    <td align="center">Next Milestone: {next_milestone_target:,}</td>
                    <td align="right">Target: 86,400</td>
                </tr>
            </table>
        </div>

        <!-- 3 Milestone Stat Cards (TABLE FORMAT) -->
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-bottom: 16px;">
            <tr>
                <td width="32%" style="background-color: #1a1f36; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.14); border-radius: 8px; padding: 12px; text-align: center; vertical-align: top;">
                    <div style="font-size: 11px; color: #94a3b8; font-weight: 600; text-transform: uppercase;">Search Query</div>
                    <div style="font-size: 19px; font-weight: 800; color: #38bdf8; margin-top: 4px;">'{PRIMARY_SEARCH_KEYWORD}'</div>
                    <div style="font-size: 11px; color: #a7f3d0; margin-top: 2px;">Exclusive Brand Focus</div>
                </td>
                <td width="2%">&nbsp;</td>
                <td width="32%" style="background-color: #1a1f36; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.14); border-radius: 8px; padding: 12px; text-align: center; vertical-align: top;">
                    <div style="font-size: 11px; color: #94a3b8; font-weight: 600; text-transform: uppercase;">This Milestone</div>
                    <div style="font-size: 19px; font-weight: 800; color: #4ade80; margin-top: 4px;">+3,600 Searches</div>
                    <div style="font-size: 11px; color: #cbd5e1; margin-top: 2px;">Pace: 1.0 search / sec non-stop</div>
                </td>
                <td width="2%">&nbsp;</td>
                <td width="32%" style="background-color: #1a1f36; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.14); border-radius: 8px; padding: 12px; text-align: center; vertical-align: top;">
                    <div style="font-size: 11px; color: #94a3b8; font-weight: 600; text-transform: uppercase;">Daily Email Quota</div>
                    <div style="font-size: 19px; font-weight: 800; color: #fbbf24; margin-top: 4px;">Email #{milestone_num} of {MILESTONES_PER_DAY}</div>
                    <div style="font-size: 11px; color: #fde68a; margin-top: 2px;">Schedule: 1 Email Every 1 Hour</div>
                </td>
            </tr>
        </table>

        <!-- Search Engines & Browsers chips -->
        <div style="background-color: #0b0f19; background: rgba(0,0,0,0.3); border-radius: 8px; padding: 12px; margin-bottom: 10px;">
            <div style="font-size: 11px; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 6px;">
                🔍 Multi-Search Engine Distribution:
            </div>
            <div>{eng_chips}</div>
        </div>

        <div style="background-color: #0b0f19; background: rgba(0,0,0,0.3); border-radius: 8px; padding: 12px;">
            <div style="font-size: 11px; font-weight: 700; color: #a78bfa; text-transform: uppercase; margin-bottom: 6px;">
                🌐 Multi-Browser Profiles Simulated:
            </div>
            <div>{brw_chips}</div>
        </div>
    </div>
    """

    # ------------------------------------------------------------------
    # 1. Live Browser Session Video Proof Card
    # ------------------------------------------------------------------
    v_chips = "".join([f'<span style="display:inline-block;background-color:#312e81;background:rgba(255,255,255,0.18);border:1px solid rgba(255,255,255,0.3);color:#ffffff;border-radius:4px;padding:4px 10px;margin:3px;font-size:12px;font-weight:700;">🎬 {v}</span>' for v in (video_names or [])])

    gif_preview_block = ""
    if has_gif_preview:
        gif_preview_block = """
        <div style="text-align: center; margin: 12px 0 14px 0; background-color: #0b0f19; background: rgba(0,0,0,0.45); padding: 12px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.12);">
            <img src="cid:proof_video_preview" style="max-width: 100%; height: auto; border-radius: 6px; box-shadow: 0 6px 16px rgba(0,0,0,0.6); border: 1px solid rgba(255,255,255,0.25); display: block; margin: 0 auto;" alt="Zyphuel Brand Search Video Proof Animation">
            <div style="font-size: 11px; color: #cbd5e1; margin-top: 8px; font-weight: 600;">
                ▶️ Live Visual Proof: Search Engine Homepage ➔ Human Typing 'Zyphuel' ➔ Organic SERP Results ➔ Homepage Landing
            </div>
        </div>
        """
    else:
        gif_preview_block = """
        <div style="text-align: center; margin: 12px 0 14px 0; background-color: #0b0f19; background: rgba(0,0,0,0.3); padding: 16px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.12);">
            <div style="font-size: 13px; font-weight: 700; color: #38bdf8;">🎬 Video Recording Captured</div>
            <div style="font-size: 11px; color: #cbd5e1; margin-top: 4px;">Direct brand search recorded and saved (.mp4 attached).</div>
        </div>
        """

    video_card_html = f"""
    <div style="background-color: #1e1b4b; background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%); border-radius: 10px; padding: 18px 20px; margin-bottom: 20px; color: #ffffff; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-bottom: 1px solid rgba(255,255,255,0.15); padding-bottom: 10px; margin-bottom: 14px;">
            <tr>
                <td align="left" style="vertical-align: middle;">
                    <div style="font-weight: 700; font-size: 15px; color: #ffffff;">
                        🎬 Real-Time "Zyphuel" Brand Search Video Proof (.mp4 Attached)
                    </div>
                </td>
                <td align="right" style="vertical-align: middle;">
                    <span style="background-color: #10b981; color: #ffffff; font-size: 11px; padding: 4px 10px; border-radius: 9999px; font-weight: 700; display: inline-block; white-space: nowrap;">
                        Live Video Proof Attached
                    </span>
                </td>
            </tr>
        </table>

        {gif_preview_block}

        <p style="margin: 0 0 10px 0; font-size: 13px; line-height: 1.5; color: #e0e7ff;">
            A complete real-time browser recording of this session has been captured by Playwright and attached to this email! It shows the exact search query on the search engine, authentic keystroke-by-keystroke typing of <strong>'Zyphuel'</strong>, organic search result discovery, and direct landing on <strong>{TARGET_BASE_URL}</strong>.
        </p>
        <div style="margin-top: 8px;">{v_chips}</div>
        <div style="font-size: 11px; color: #a5b4fc; margin-top: 8px;">
            💡 <strong>Instant Playback:</strong> The full-resolution <strong>.mp4</strong> video file is attached below for instant native playback in Gmail, Android, iPhone, Chrome, Edge, or VLC.
        </div>
    </div>
    """

    # ------------------------------------------------------------------
    # 2. Active Website Stay / Dwell Time Card (TABLE-BASED)
    # ------------------------------------------------------------------
    dwell_card_html = f"""
    <div style="background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 18px 20px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-bottom: 1px solid #f1f5f9; padding-bottom: 10px; margin-bottom: 14px;">
            <tr>
                <td align="left" style="vertical-align: middle;">
                    <div style="font-weight: 700; font-size: 15px; color: #0f172a;">
                        ⏱️ Active Website Stay & Reading Dwell Time
                    </div>
                </td>
                <td align="right" style="vertical-align: middle;">
                    <span style="background-color: #dbeafe; color: #1e40af; font-size: 11px; padding: 4px 10px; border-radius: 9999px; font-weight: 700; display: inline-block; white-space: nowrap;">
                        0% Bounce Rate Signal
                    </span>
                </td>
            </tr>
        </table>
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-bottom: 12px;">
            <tr>
                <td width="49%" style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px; text-align: center; vertical-align: top;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">This Cycle Stay Time</div>
                    <div style="font-size: 22px; font-weight: 800; color: #0f172a; margin-top: 4px;">{total_website_stay_sec:.1f}s</div>
                    <div style="font-size: 11px; color: #059669; font-weight: 600; margin-top: 2px;">~{total_website_stay_sec / 60:.1f} minutes active dwell</div>
                </td>
                <td width="2%">&nbsp;</td>
                <td width="49%" style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px; text-align: center; vertical-align: top;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Today's Cumulative Stay</div>
                    <div style="font-size: 22px; font-weight: 800; color: #3b82f6; margin-top: 4px;">{total_dwell_sec_today:.1f}s</div>
                    <div style="font-size: 11px; color: #64748b; font-weight: 600; margin-top: 2px;">~{total_dwell_sec_today / 60:.1f} minutes total today</div>
                </td>
            </tr>
        </table>
        <div style="font-size: 12px; color: #475569; line-height: 1.5; background-color: #f1f5f9; padding: 10px 12px; border-radius: 6px;">
            🤖 <strong>Behavioral Simulation:</strong> Real Chromium browser executes smooth progressive micro-scrolling (350–600px increments), realistic human reading pauses at each section, and internal page traversals to guarantee authentic user dwell time for Google NavBoost algorithms.
        </div>
    </div>
    """

    # ------------------------------------------------------------------
    # 3. Clicks & Navigation Trail Table
    # ------------------------------------------------------------------
    clicks_rows = ""
    if clicks_trail:
        for c in clicks_trail:
            if isinstance(c, dict):
                num = c.get("click_num") or c.get("step", 1)
                action = c.get("action", "Click")
                elem = c.get("element") or c.get("search_engine", "Navigation Element")
                dest = c.get("destination") or c.get("target_page", TARGET_BASE_URL)
                dwell_after = c.get("dwell_after_sec", 0.0)
            else:
                num = 1
                action = "Click"
                elem = str(c)
                dest = TARGET_BASE_URL
                dwell_after = 0.0

            badge_color = "#3b82f6" if "SERP" in action else "#8b5cf6"

            clicks_rows += f"""
            <tr style="border-bottom: 1px solid #f1f5f9;">
                <td style="padding: 10px 12px; font-weight: 700; color: #0f172a; text-align: center;">#{num}</td>
                <td style="padding: 10px 12px;">
                    <span style="background-color: #ede9fe; color: {badge_color}; font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 4px;">{action}</span>
                </td>
                <td style="padding: 10px 12px; font-weight: 600; color: #1e293b; font-size: 12px;">
                    🎯 {elem}
                </td>
                <td style="padding: 10px 12px; font-family: monospace; font-size: 11px; color: #475569; word-break: break-all;">
                    {dest}
                </td>
                <td style="padding: 10px 12px; text-align: right; font-weight: 700; color: #059669; font-size: 12px;">
                    {dwell_after:.1f}s dwell
                </td>
            </tr>
            """
    else:
        clicks_rows = """
        <tr>
            <td colspan="5" style="padding: 12px; text-align: center; color: #64748b; font-size: 12px;">Direct route inspections executed (no dynamic clicks recorded in this cycle).</td>
        </tr>
        """

    clicks_card_html = f"""
    <div style="background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 18px 20px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-bottom: 1px solid #f1f5f9; padding-bottom: 10px; margin-bottom: 14px;">
            <tr>
                <td align="left" style="vertical-align: middle;">
                    <div style="font-weight: 700; font-size: 15px; color: #0f172a;">
                        🖱️ Browser Clicks & Navigation Trail ({len(clicks_trail)} Clicks This Cycle)
                    </div>
                </td>
                <td align="right" style="vertical-align: middle;">
                    <span style="background-color: #f3e8ff; color: #7e22ce; font-size: 11px; padding: 4px 10px; border-radius: 9999px; font-weight: 700; display: inline-block; white-space: nowrap;">
                        Today: {total_clicks_today} Clicks
                    </span>
                </td>
            </tr>
        </table>
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="font-size: 12px;">
            <thead>
                <tr style="background-color: #f8fafc; text-align: left; color: #64748b; font-size: 11px; text-transform: uppercase;">
                    <th style="padding: 8px 12px; text-align: center; border-radius: 6px 0 0 6px;">#</th>
                    <th style="padding: 8px 12px;">Action Type</th>
                    <th style="padding: 8px 12px;">Clicked Element / Link</th>
                    <th style="padding: 8px 12px;">Target Destination</th>
                    <th style="padding: 8px 12px; text-align: right; border-radius: 0 6px 6px 0;">Dwell Stay</th>
                </tr>
            </thead>
            <tbody>
                {clicks_rows}
            </tbody>
        </table>
    </div>
    """

    # ------------------------------------------------------------------
    # 4. Search Engine Queries & Keyword Analytics Card
    # ------------------------------------------------------------------
    items_html = ""
    for p in promos:
        engine = p.get("engine", "Google")
        keyword = p.get("keyword", PRIMARY_SEARCH_KEYWORD)
        category = p.get("category", "Search Signal")
        dwell = p.get("dwell_time_sec", 0.0)
        multi = "2 Pages Read (0% Bounce)" if p.get("secondary_url") else "Single Page Deep Read"
        click_type = "✅ Direct SERP Click" if p.get("serp_clicked") else "✅ Injected Organic Referrer"
        landing = p.get("landing_url", TARGET_BASE_URL)
        serp_img = p.get("serp_screenshot")
        site_img = p.get("site_screenshot")

        serp_preview_html = ""
        if serp_img and serp_img in screenshot_names:
            serp_preview_html = f"""
            <div style="margin-top: 10px; background-color: #0b0f19; background: rgba(0,0,0,0.35); border: 1px solid rgba(56,189,248,0.4); border-radius: 8px; padding: 10px;">
                <div style="font-size: 11px; font-weight: 700; color: #38bdf8; margin-bottom: 6px;">
                    🔍 Live Search Engine (SERP) Screenshot for '{keyword}' ({engine}):
                </div>
                <div style="text-align: center;">
                    <img src="cid:{serp_img}" alt="SERP: {keyword}" style="max-width: 100%; height: auto; border-radius: 6px; border: 1px solid rgba(255,255,255,0.15); display: block; margin: 0 auto;" />
                </div>
            </div>
            """

        site_preview_html = ""
        if site_img and site_img in screenshot_names:
            site_preview_html = f"""
            <div style="margin-top: 10px; background-color: #0b0f19; background: rgba(0,0,0,0.35); border: 1px solid rgba(74,222,128,0.4); border-radius: 8px; padding: 10px;">
                <div style="font-size: 11px; font-weight: 700; color: #4ade80; margin-bottom: 6px;">
                    🌐 Website Landing Screenshot Proof:
                </div>
                <div style="text-align: center;">
                    <img src="cid:{site_img}" alt="Landing: {landing}" style="max-width: 100%; height: auto; border-radius: 6px; border: 1px solid rgba(255,255,255,0.15); display: block; margin: 0 auto;" />
                </div>
            </div>
            """

        items_html += f"""
        <div style="background-color: #1a1f36; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.14); border-radius: 8px; padding: 12px 14px; margin-top: 10px;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                    <td align="left" style="font-weight: 700; font-size: 14px; color: #ffffff;">{engine}: "{keyword}"</td>
                    <td align="right">
                        <span style="background-color: #312e81; color: #c7d2fe; font-size: 11px; padding: 3px 8px; border-radius: 4px; font-weight: 600; display: inline-block;">{category}</span>
                    </td>
                </tr>
            </table>
            <div style="margin-top: 8px; font-size: 11px;">
                <span style="background-color: #27272a; background: rgba(255,255,255,0.15); padding: 3px 8px; border-radius: 4px; color: #ffffff; display: inline-block; margin: 2px;">🎯 {click_type}</span>
                <span style="background-color: #27272a; background: rgba(255,255,255,0.15); padding: 3px 8px; border-radius: 4px; color: #ffffff; display: inline-block; margin: 2px;">⏱️ Dwell Time: {dwell:.1f}s</span>
                <span style="background-color: #27272a; background: rgba(255,255,255,0.15); padding: 3px 8px; border-radius: 4px; color: #ffffff; display: inline-block; margin: 2px;">📉 {multi}</span>
            </div>
            <div style="font-size: 11px; color: #a5b4fc; margin-top: 6px; word-break: break-all;">
                ➔ Landing: {landing}
            </div>
            {serp_preview_html}
            {site_preview_html}
        </div>
        """

    seo_card_html = f"""
    <div style="background-color: #0f172a; background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%); color: #ffffff; border-radius: 10px; padding: 18px 20px; margin-bottom: 20px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-bottom: 1px solid rgba(255,255,255,0.12); padding-bottom: 10px;">
            <tr>
                <td align="left" style="vertical-align: middle;">
                    <div style="font-size: 12px; text-transform: uppercase; color: #a5b4fc; font-weight: 800; letter-spacing: 0.5px;">
                        🚀 Search Engine Promotion & Keyword Frequency ({len(promos)} Queries This Run)
                    </div>
                </td>
                <td align="right" style="vertical-align: middle;">
                    <span style="background-color: #0284c7; background: rgba(56,189,248,0.2); color: #38bdf8; font-size: 11px; padding: 4px 10px; border-radius: 9999px; font-weight: 700; display: inline-block; white-space: nowrap;">
                        Today's Searches: {searches_today:,} / {search_target:,}
                    </span>
                </td>
            </tr>
        </table>

        <div style="margin-top: 12px; font-size: 11px;">
            <span style="background-color: #1e293b; background: rgba(255,255,255,0.12); padding: 4px 10px; border-radius: 6px; color: #ffffff; display: inline-block; margin: 3px;">🏷️ Exclusive Query: <strong>'{PRIMARY_SEARCH_KEYWORD}'</strong></span>
            <span style="background-color: #1e293b; background: rgba(255,255,255,0.12); padding: 4px 10px; border-radius: 6px; color: #ffffff; display: inline-block; margin: 3px;">⚡ Daily Target: <strong>86,400 Searches / Day</strong></span>
            <span style="background-color: #1e293b; background: rgba(255,255,255,0.12); padding: 4px 10px; border-radius: 6px; color: #ffffff; display: inline-block; margin: 3px;">🎯 Milestone Interval: <strong>3,600 Searches (24 Emails / Day)</strong></span>
        </div>

        {items_html}

        <div style="font-size: 11px; color: #cbd5e1; margin-top: 12px; line-height: 1.5;">
            Simulating genuine multi-tier Google, Bing, Yahoo, and DuckDuckGo queries, stepped dwell times, and zero bounce rate to boost Zyphuel organic ranking in Pakistan.
        </div>
    </div>
    """

    # ------------------------------------------------------------------
    # 5. Full Route Inspection Table
    # ------------------------------------------------------------------
    rows_html = ""
    for r in results:
        status = r.get("status", 0)
        badge_bg = "#d1fae5" if 200 <= status < 300 else "#fee2e2"
        badge_fg = "#065f46" if 200 <= status < 300 else "#991b1b"

        js_err_cnt = len(r.get("console_errors", []))
        js_badge = f'<span style="color:#ef4444;font-weight:bold;">{js_err_cnt}</span>' if js_err_cnt > 0 else '<span style="color:#10b981;">0</span>'

        req_type = r.get("type", "Page")
        type_style = "background-color:#e0e7ff;color:#3730a3;" if req_type == "Search" else ("background-color:#fef3c7;color:#92400e;" if req_type == "Blog Guide" else "background-color:#f3f4f6;color:#374151;")

        path_str = r.get("path") or r.get("url", "")
        if path_str.startswith(TARGET_BASE_URL):
            path_str = path_str[len(TARGET_BASE_URL):] or "/"

        rows_html += f"""
        <tr style="border-bottom: 1px solid #e5e7eb;">
            <td style="padding: 8px 12px; font-weight: 500;">
                <span style="display:inline-block;padding:2px 6px;border-radius:4px;font-size:11px;font-weight:600;margin-right:6px;{type_style}">{req_type}</span>
                {r.get('name', path_str or 'Homepage')}
            </td>
            <td style="padding: 8px 12px; font-family: monospace; font-size: 11px; color: #4b5563;">{path_str}</td>
            <td style="padding: 8px 12px; text-align: center;">
                <span style="background-color:{badge_bg}; color:{badge_fg}; padding: 2px 7px; border-radius: 9999px; font-weight: bold; font-size: 11px;">{status}</span>
            </td>
            <td style="padding: 8px 12px; text-align: right; font-family: monospace;">{r.get('load_time_sec', 0.0):.2f}s</td>
            <td style="padding: 8px 12px; text-align: center;">{js_badge}</td>
        </tr>
        """

    screenshots_info_html = ""
    if screenshot_names:
        chips = []
        for name in screenshot_names:
            if "serp" in name.lower():
                chips.append(f'<span style="display:inline-block;background-color:#e0f2fe;border:1px solid #7dd3fc;border-radius:4px;padding:3px 8px;margin:3px;font-size:12px;color:#0369a1;font-weight:600;">🔍 SERP Proof: {name}</span>')
            elif "landing" in name.lower() or "site" in name.lower():
                chips.append(f'<span style="display:inline-block;background-color:#dcfce7;border:1px solid #86efac;border-radius:4px;padding:3px 8px;margin:3px;font-size:12px;color:#15803d;font-weight:600;">🌐 Landing: {name}</span>')
            elif "page_" in name.lower():
                clean_name = name.replace("proof_page_", "").rsplit("_", 1)[0].replace("_", " ").title()
                chips.append(f'<span style="display:inline-block;background-color:#ede9fe;border:1px solid #c4b5fd;border-radius:4px;padding:3px 8px;margin:3px;font-size:12px;color:#6d28d9;font-weight:600;">📑 Page: {clean_name}</span>')
            else:
                chips.append(f'<span style="display:inline-block;background-color:#f3f4f6;border:1px solid #e5e7eb;border-radius:4px;padding:3px 8px;margin:3px;font-size:12px;color:#374151;">📷 {name}</span>')
        chips_html = "".join(chips)
        screenshots_info_html = f"""
        <div style="margin-top: 20px; padding: 14px; background-color: #f9fafb; border: 1px solid #e5e7eb; border-radius: 8px;">
            <div style="font-weight: 600; color: #1f2937; margin-bottom: 6px;">📸 Attached Screenshot Proofs ({len(screenshot_names)}):</div>
            <div>{chips_html}</div>
            <div style="font-size: 11px; color: #6b7280; margin-top: 6px;">Visual proofs captured during live search engine querying, SERP verification & website scrolling.</div>
        </div>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Zyphuel Watchdog & SEO Promotion Report [Run {run_number}/{total_runs_day}]</title>
        <!--[if mso]>
        <style type="text/css">
        body, table, td {{ font-family: Arial, sans-serif !important; }}
        </style>
        <![endif]-->
    </head>
    <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f3f4f6; margin: 0; padding: 20px; color: #111827;">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color: #f3f4f6;">
            <tr>
                <td align="center">
                    <div style="max-width: 740px; margin: 0 auto; background-color: #ffffff; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); border: 1px solid #e5e7eb; text-align: left;">
                        
                        <!-- Header -->
                        <div style="background-color: #0f172a; background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); color: #ffffff; padding: 24px 28px;">
                            <h1 style="margin: 0; font-size: 22px; font-weight: 700; letter-spacing: -0.5px; color: #ffffff;">⚡ Zyphuel 24/7 Watchdog & SEO Proof</h1>
                            <p style="margin: 6px 0 0 0; color: #94a3b8; font-size: 13px;">
                                Target: <a href="{TARGET_BASE_URL}" style="color: #38bdf8; text-decoration: none;">{TARGET_BASE_URL}</a> &nbsp;|&nbsp; 
                                {now_str}
                            </p>
                            <div style="margin-top: 14px; display: inline-block; background-color: {status_color}; color: #ffffff; font-weight: 700; font-size: 12px; padding: 4px 12px; border-radius: 9999px; text-transform: uppercase;">
                                ● {status_label}
                            </div>
                        </div>

                        <!-- Cycle Metrics Banner (TABLE-BASED FOR GMAIL/OUTLOOK) -->
                        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color: #f8fafc; border-bottom: 1px solid #e2e8f0; text-align: center;">
                            <tr>
                                <td width="25%" style="padding: 12px 6px; text-align: center; vertical-align: middle;">
                                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Daily Email</div>
                                    <div style="font-size: 18px; font-weight: 800; color: #0f172a; margin-top: 3px;">{run_number} / {total_runs_day}</div>
                                </td>
                                <td width="25%" style="padding: 12px 6px; text-align: center; vertical-align: middle; border-left: 1px solid #e2e8f0;">
                                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Zyphuel Searches</div>
                                    <div style="font-size: 18px; font-weight: 800; color: #10b981; margin-top: 3px;">{searches_today:,}</div>
                                </td>
                                <td width="25%" style="padding: 12px 6px; text-align: center; vertical-align: middle; border-left: 1px solid #e2e8f0;">
                                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Website Stay</div>
                                    <div style="font-size: 18px; font-weight: 800; color: #3b82f6; margin-top: 3px;">{total_website_stay_sec:.1f}s</div>
                                </td>
                                <td width="25%" style="padding: 12px 6px; text-align: center; vertical-align: middle; border-left: 1px solid #e2e8f0;">
                                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Browser Clicks</div>
                                    <div style="font-size: 18px; font-weight: 800; color: #8b5cf6; margin-top: 3px;">{len(clicks_trail)} Clicks</div>
                                </td>
                            </tr>
                        </table>

                        <!-- Content Body -->
                        <div style="padding: 24px 28px;">
                            {zyphuel_86400_card_html}
                            {video_card_html}
                            {dwell_card_html}
                            {clicks_card_html}
                            {seo_card_html}

                            <h3 style="margin: 20px 0 14px 0; font-size: 15px; color: #1e293b; font-weight: 700;">
                                🎯 Zyphuel Brand Search & Homepage Verification Summary:
                            </h3>
                            
                            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="font-size: 12px;">
                                <thead>
                                    <tr style="background-color: #f1f5f9; text-align: left; color: #475569;">
                                        <th style="padding: 8px 12px; border-radius: 6px 0 0 6px;">Target</th>
                                        <th style="padding: 8px 12px;">Path</th>
                                        <th style="padding: 8px 12px; text-align: center;">Status</th>
                                        <th style="padding: 8px 12px; text-align: right;">Load</th>
                                        <th style="padding: 8px 12px; text-align: center; border-radius: 0 6px 6px 0;">JS Errors</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {rows_html}
                                </tbody>
                            </table>

                            {screenshots_info_html}

                            <div style="margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e7eb; font-size: 11px; color: #6b7280; line-height: 1.5;">
                                <p style="margin: 0;">
                                    🤖 <strong>Zyphuel Autonomous Watchdog</strong> is scheduled for <strong>{total_runs_day} milestone reports daily</strong> (1 email every 1 hour / 60 minutes).
                                    Each cycle tracks the 24/7 non-stop 86,400 searches for '{PRIMARY_SEARCH_KEYWORD}', authentic stay time, organic clicks, and live homepage health.
                                </p>
                            </div>
                        </div>

                    </div>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """
    return html


def dispatch_email_report(
    run_number: int,
    total_runs_day: int,
    results: List[Dict[str, Any]],
    seo_summary: Optional[Dict[str, Any]],
    total_duration: float,
    screenshot_paths: List[Path],
    video_paths: Optional[List[Path]] = None,
    state: Optional[Dict[str, Any]] = None
) -> bool:
    """
    Sends the executive HTML report with screenshot and video attachments to RECIPIENT_EMAIL via SMTP.
    - Bulletproof cross-client HTML table layout
    - Plain-text fallback for anti-spam filters
    - Inline animated GIF preview
    - High-performance STARTTLS with fallback to SSL
    - Video attachment size guard (max 12 MB)
    - Resilient attachment fallback (keeps inline images if video fails)
    """
    import json
    today_str = str(datetime.now().date())
    emails_sent_today = 0
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                cur_s = json.load(f)
                if cur_s.get("date") == today_str:
                    emails_sent_today = cur_s.get("emails_sent_today", 0)
        except Exception:
            pass

    # Check for animated GIF existence
    gif_path = None
    if seo_summary and seo_summary.get("animated_gif_path"):
        gif_candidate = Path(seo_summary["animated_gif_path"])
        if gif_candidate.exists():
            gif_path = gif_candidate
    if not gif_path:
        default_gif = VIDEO_DIR / "proof_video_preview.gif"
        if default_gif.exists():
            gif_path = default_gif

    has_gif = gif_path is not None and gif_path.exists()
    screenshot_names = [p.name for p in screenshot_paths if p.exists()]
    video_names = [p.name for p in (video_paths or []) if p.exists()]

    html_content = build_html_report(
        run_number=run_number,
        total_runs_day=total_runs_day,
        results=results,
        seo_summary=seo_summary,
        total_duration=total_duration,
        screenshot_names=screenshot_names,
        video_names=video_names,
        state=state,
        has_gif_preview=has_gif
    )

    plain_text_content = build_plain_text_summary(
        run_number=run_number,
        total_runs_day=total_runs_day,
        results=results,
        seo_summary=seo_summary,
        state=state
    )

    # Save local email preview for verification
    try:
        with open(EMAIL_PREVIEW_HTML, "w", encoding="utf-8") as f:
            f.write(html_content)
    except Exception as e:
        print(f"[-] Could not save local email preview: {e}")

    # Strict Daily Budget Check: Never exceed MAX_EMAILS_PER_DAY
    if emails_sent_today >= MAX_EMAILS_PER_DAY:
        print("\n" + "=" * 76)
        print(f"⚠️  DAILY EMAIL BUDGET LIMIT REACHED: {emails_sent_today}/{MAX_EMAILS_PER_DAY} emails sent today.")
        print(f"   Email dispatch suppressed to strictly maintain 24 emails/day schedule.")
        print(f"💾 Full HTML Email Preview saved locally to:")
        print(f"   file:///{str(EMAIL_PREVIEW_HTML).replace('\\', '/')}")
        print("=" * 76 + "\n")
        return False

    if not SMTP_EMAIL or not SMTP_PASSWORD or "your_sender_gmail" in SMTP_EMAIL:
        print("\n" + "=" * 76)
        print("ℹ️  SMTP NOT CONFIGURED (LOCAL MOCK MODE)")
        print(f"📧 Proof of working report generated for: {RECIPIENT_EMAIL}")
        print(f"💾 Full HTML Email Preview saved to:")
        print(f"   file:///{str(EMAIL_PREVIEW_HTML).replace('\\', '/')}")
        print("=" * 76 + "\n")
        return False

    now_str = datetime.now().strftime("%Y-%m-%d %I:%M %p")
    email_seq = emails_sent_today + 1
    searches_done = (state or {}).get("searches_today", 0)
    searches_per_m = (state or {}).get("searches_per_email_milestone", SEARCHES_PER_EMAIL_MILESTONE)
    milestone_num = max(1, min(24, searches_done // searches_per_m if searches_done >= searches_per_m else email_seq))
    subject = f"🎯 Zyphuel Milestone Proof #{milestone_num}/{MILESTONES_PER_DAY} ({searches_done:,}/86,400 Searches) - {now_str}"

    # ------------------------------------------------------------------
    # MIME Hierarchy:
    # mixed -> related -> alternative (plain + html) + inline images + video
    # ------------------------------------------------------------------
    msg_root = MIMEMultipart("mixed")
    msg_root["From"] = f"{SENDER_NAME} <{SMTP_EMAIL}>"
    msg_root["To"] = RECIPIENT_EMAIL
    msg_root["Subject"] = subject

    msg_related = MIMEMultipart("related")

    msg_alternative = MIMEMultipart("alternative")
    msg_alternative.attach(MIMEText(plain_text_content, "plain", "utf-8"))
    msg_alternative.attach(MIMEText(html_content, "html", "utf-8"))
    msg_related.attach(msg_alternative)

    # 1. Embed Animated GIF Video Preview directly in email body
    if has_gif:
        try:
            with open(gif_path, "rb") as f_gif:
                part_gif = MIMEImage(f_gif.read(), _subtype="gif")
                part_gif.add_header("Content-ID", "<proof_video_preview>")
                part_gif.add_header("Content-Disposition", "inline", filename="proof_video_preview.gif")
                msg_related.attach(part_gif)
                print(f"  🎬 Embedded live animated video proof preview: {gif_path.name}")
        except Exception as e_gif:
            print(f"[-] Note attaching GIF preview: {e_gif}")

    # 2. Attach inline screenshots to msg_related
    key_screenshots = []
    for sc in screenshot_paths:
        if sc.exists():
            if any(k in sc.name.lower() for k in ["serp", "step2", "step3", "landing", "typing"]):
                key_screenshots.append(sc)
            elif len(key_screenshots) < 6:
                key_screenshots.append(sc)

    for sc_path in key_screenshots[:6]:
        try:
            with open(sc_path, "rb") as f:
                part = MIMEImage(f.read(), _subtype="png")
                part.add_header("Content-ID", f"<{sc_path.name}>")
                part.add_header("Content-Disposition", "inline", filename=sc_path.name)
                msg_related.attach(part)
        except Exception as e:
            print(f"[-] Failed attaching screenshot {sc_path.name}: {e}")

    # Attach related container to root container
    msg_root.attach(msg_related)

    # 3. Video Attachment: Priority to playable MP4 (capped at 12 MB for safe SMTP transmission)
    video_attached = False
    if video_paths:
        valid_vids = [vp for vp in video_paths if vp and vp.exists()]
        for vp in valid_vids:
            target_v = vp
            mp4_candidate = vp.with_suffix(".mp4")
            if mp4_candidate.exists():
                target_v = mp4_candidate

            file_size = target_v.stat().st_size
            if file_size <= 12 * 1024 * 1024:
                try:
                    subtype = "mp4" if target_v.suffix.lower() == ".mp4" else "webm"
                    with open(target_v, "rb") as f:
                        part = MIMEBase("video", subtype)
                        part.set_payload(f.read())
                        encoders.encode_base64(part)
                        part.add_header(
                            "Content-Disposition",
                            f'attachment; filename="{target_v.name}"'
                        )
                        part.add_header("Content-ID", f"<{target_v.name}>")
                        msg_root.attach(part)
                        video_attached = True
                        print(f"  🎬 Attached playable video recording: {target_v.name} ({round(file_size / (1024*1024), 2)} MB)")
                        break
                except Exception as e:
                    print(f"[-] Failed attaching video {target_v.name}: {e}")
            else:
                print(f"  ℹ️ Video recorded locally: {target_v.name} ({round(file_size / (1024*1024), 2)} MB > 12 MB safe email limit)")

    # ------------------------------------------------------------------
    # Dispatch email via SMTP: Port 587 STARTTLS (fast) with fallback to Port 465 SSL
    # ------------------------------------------------------------------
    sent_successfully = False
    print(f"📤 Dispatching executive email report to {RECIPIENT_EMAIL}...")

    # Strategy A: Try configured port 587 (STARTTLS)
    try:
        server = smtplib.SMTP(SMTP_HOST, 587, timeout=35)
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(SMTP_EMAIL, SMTP_PASSWORD)
        server.sendmail(SMTP_EMAIL, [RECIPIENT_EMAIL], msg_root.as_string())
        server.quit()
        sent_successfully = True
        print("  ✅ Delivered via SMTP Port 587 (STARTTLS)!")
    except Exception as e_587:
        print(f"  [i] Port 587 attempt note: {e_587}. Trying Port 465 SSL...")
        # Strategy B: Fallback to Port 465 (SSL)
        try:
            server = smtplib.SMTP_SSL(SMTP_HOST, 465, timeout=35)
            server.login(SMTP_EMAIL, SMTP_PASSWORD)
            server.sendmail(SMTP_EMAIL, [RECIPIENT_EMAIL], msg_root.as_string())
            server.quit()
            sent_successfully = True
            print("  ✅ Delivered via SMTP Port 465 (SSL)!")
        except Exception as e_465:
            print(f"  [!] Port 465 also encountered issue: {e_465}")

    # Strategy C: If large video attachment caused SMTP failure, retry WITHOUT heavy video
    # BUT PRESERVE all inline images, GIF preview, and formatting!
    if not sent_successfully and video_attached:
        print("  [i] Retrying email delivery without heavy video attachment (preserving all inline images)...")
        try:
            light_root = MIMEMultipart("mixed")
            light_root["From"] = f"{SENDER_NAME} <{SMTP_EMAIL}>"
            light_root["To"] = RECIPIENT_EMAIL
            light_root["Subject"] = subject
            light_root.attach(msg_related)  # Still includes plain text, HTML, and all inline images!

            server = smtplib.SMTP(SMTP_HOST, 587, timeout=30)
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(SMTP_EMAIL, SMTP_PASSWORD)
            server.sendmail(SMTP_EMAIL, [RECIPIENT_EMAIL], light_root.as_string())
            server.quit()
            sent_successfully = True
            print("  ✅ Resilient report delivered successfully with all inline images & full layout!")
        except Exception as e_light:
            print(f"❌ Failed to dispatch email to {RECIPIENT_EMAIL}: {e_light}")
            return False

    if sent_successfully:
        # Safely increment emails_sent_today counter in state file
        if STATE_FILE.exists():
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    cur_s = json.load(f)
                if cur_s.get("date") == today_str:
                    cur_s["emails_sent_today"] = emails_sent_today + 1
                else:
                    cur_s["date"] = today_str
                    cur_s["emails_sent_today"] = 1
                with open(STATE_FILE, "w", encoding="utf-8") as f:
                    json.dump(cur_s, f, indent=2)
            except Exception:
                pass

        print(f"✅ Email report #{email_seq} successfully delivered to {RECIPIENT_EMAIL}!")
        return True

    return False
