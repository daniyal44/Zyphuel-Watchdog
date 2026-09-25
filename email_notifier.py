"""
================================================================================
  Zyphuel Autonomous Watchdog - Email Notification & Proof Dispatcher
================================================================================
"""

import sys
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional

from config import (
    RECIPIENT_EMAIL,
    SMTP_HOST,
    SMTP_PORT,
    SMTP_EMAIL,
    SMTP_PASSWORD,
    SENDER_NAME,
    EMAIL_PREVIEW_HTML,
    TARGET_BASE_URL,
)

def build_html_report(
    run_number: int,
    total_runs_day: int,
    results: List[Dict[str, Any]],
    seo_summary: Optional[Dict[str, Any]],
    total_duration: float,
    screenshot_names: List[str]
) -> str:
    """Creates a modern, responsive HTML report for email delivery."""
    now_str = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
    total_pages = len(results)
    successful = sum(1 for r in results if 200 <= r.get("status", 0) < 300)
    failed = total_pages - successful
    total_js_errors = sum(len(r.get("console_errors", [])) for r in results)
    
    avg_load_time = (
        sum(r.get("load_time_sec", 0.0) for r in results) / total_pages
        if total_pages > 0 else 0.0
    )

    status_color = "#10b981" if failed == 0 and total_js_errors == 0 else ("#f59e0b" if failed == 0 else "#ef4444")
    status_label = "HEALTHY (100% PASS)" if failed == 0 and total_js_errors == 0 else ("WARNINGS DETECTED" if failed == 0 else "FAILURES DETECTED")

    # SEO Promotion Card HTML
    seo_card_html = ""
    if seo_summary:
        promos = seo_summary.get("all_promotions", [seo_summary])
        items_html = ""
        for p in promos:
            engine = p.get("engine", "Google")
            keyword = p.get("keyword", "Zyphuel")
            category = p.get("category", "Search Signal")
            dwell = p.get("dwell_time_sec", 0.0)
            multi = "2 Pages Read (0% Bounce)" if p.get("secondary_url") else "Single Page Deep Read"
            click_type = "✅ Direct SERP Click" if p.get("serp_clicked") else "✅ Injected Organic Referrer"
            landing = p.get("landing_url", TARGET_BASE_URL)

            items_html += f"""
            <div style="background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.15); border-radius: 8px; padding: 12px 14px; margin-top: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 6px;">
                    <span style="font-weight: 700; font-size: 14px; color: #ffffff;">{engine}: "{keyword}"</span>
                    <span style="background: rgba(165,180,252,0.25); color: #c7d2fe; font-size: 11px; padding: 2px 8px; border-radius: 4px; font-weight: 600;">{category}</span>
                </div>
                <div style="margin-top: 8px; display: flex; flex-wrap: wrap; gap: 6px; font-size: 11px;">
                    <span style="background: rgba(255,255,255,0.15); padding: 3px 8px; border-radius: 4px;">🎯 {click_type}</span>
                    <span style="background: rgba(255,255,255,0.15); padding: 3px 8px; border-radius: 4px;">⏱️ Dwell Time: {dwell:.1f}s</span>
                    <span style="background: rgba(255,255,255,0.15); padding: 3px 8px; border-radius: 4px;">📉 {multi}</span>
                </div>
                <div style="font-size: 11px; color: #a5b4fc; margin-top: 6px; word-break: break-all;">
                    ➔ Landing: {landing}
                </div>
            </div>
            """

        seo_card_html = f"""
        <div style="background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%); color: #ffffff; border-radius: 10px; padding: 18px 20px; margin-bottom: 22px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
            <div style="font-size: 11px; text-transform: uppercase; color: #a5b4fc; font-weight: 700; letter-spacing: 0.5px;">
                🚀 Algorithmic Search Engine & Google Rank Promotion ({len(promos)} Queries This Run)
            </div>
            {items_html}
            <div style="font-size: 11px; color: #c7d2fe; margin-top: 10px;">
                Simulating genuine multi-tier search queries, deep human reading dwell time (15–28s), and 0% bounce rate to boost Google, Gemini AI Overviews, and Bing organic rankings.
            </div>
        </div>
        """

    rows_html = ""
    for r in results:
        status = r.get("status", 0)
        badge_bg = "#d1fae5" if 200 <= status < 300 else "#fee2e2"
        badge_fg = "#065f46" if 200 <= status < 300 else "#991b1b"
        
        js_err_cnt = len(r.get("console_errors", []))
        js_badge = f'<span style="color:#ef4444;font-weight:bold;">{js_err_cnt}</span>' if js_err_cnt > 0 else '<span style="color:#10b981;">0</span>'
        
        req_type = r.get("type", "Page")
        type_style = "background:#e0e7ff;color:#3730a3;" if req_type == "Search" else "background:#f3f4f6;color:#374151;"

        rows_html += f"""
        <tr style="border-bottom: 1px solid #e5e7eb;">
            <td style="padding: 10px 12px; font-weight: 500;">
                <span style="display:inline-block;padding:2px 6px;border-radius:4px;font-size:11px;font-weight:600;margin-right:6px;{type_style}">{req_type}</span>
                {r.get('name', r.get('path', 'Unknown'))}
            </td>
            <td style="padding: 10px 12px; font-family: monospace; font-size: 12px; color: #4b5563;">{r.get('path', '')}</td>
            <td style="padding: 10px 12px; text-align: center;">
                <span style="background:{badge_bg}; color:{badge_fg}; padding: 3px 8px; border-radius: 9999px; font-weight: bold; font-size: 12px;">{status}</span>
            </td>
            <td style="padding: 10px 12px; text-align: right; font-family: monospace;">{r.get('load_time_sec', 0.0):.2f}s</td>
            <td style="padding: 10px 12px; text-align: center;">{js_badge}</td>
        </tr>
        """

    screenshots_info_html = ""
    if screenshot_names:
        chips = "".join(f'<span style="display:inline-block;background:#f3f4f6;border:1px solid #e5e7eb;border-radius:4px;padding:3px 8px;margin:3px;font-size:12px;color:#374151;">📷 {name}</span>' for name in screenshot_names)
        screenshots_info_html = f"""
        <div style="margin-top: 20px; padding: 14px; background: #f9fafb; border: 1px solid #e5e7eb; border-radius: 8px;">
            <div style="font-weight: 600; color: #1f2937; margin-bottom: 6px;">📸 Attached Screenshot Proofs ({len(screenshot_names)}):</div>
            <div>{chips}</div>
            <div style="font-size: 11px; color: #6b7280; margin-top: 6px;">Visual proofs captured by Playwright Chromium during live SERP navigation, scrolling & inspection.</div>
        </div>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Zyphuel Watchdog & SEO Promotion Report</title>
    </head>
    <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f3f4f6; margin: 0; padding: 24px; color: #111827;">
        <div style="max-width: 720px; margin: 0 auto; background: #ffffff; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); border: 1px solid #e5e7eb;">
            <!-- Header -->
            <div style="background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); color: #ffffff; padding: 24px 30px;">
                <h1 style="margin: 0; font-size: 22px; font-weight: 700; letter-spacing: -0.5px;">⚡ Zyphuel Watchdog & SEO Promotion</h1>
                <p style="margin: 6px 0 0 0; color: #94a3b8; font-size: 13px;">
                    Target: <a href="{TARGET_BASE_URL}" style="color: #38bdf8; text-decoration: none;">{TARGET_BASE_URL}</a> &nbsp;|&nbsp; 
                    {now_str}
                </p>
                <div style="margin-top: 14px; display: inline-block; background: {status_color}; color: #ffffff; font-weight: 700; font-size: 12px; padding: 4px 12px; border-radius: 9999px; text-transform: uppercase;">
                    ● {status_label}
                </div>
            </div>

            <!-- Cycle Metrics Banner -->
            <div style="display: grid; grid-template-columns: repeat(4, 1fr); background: #f8fafc; border-bottom: 1px solid #e2e8f0; text-align: center; padding: 14px 10px;">
                <div style="padding: 6px;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Daily Cycle</div>
                    <div style="font-size: 18px; font-weight: 700; color: #0f172a; margin-top: 2px;">{run_number} / {total_runs_day}</div>
                </div>
                <div style="padding: 6px; border-left: 1px solid #e2e8f0;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Success Rate</div>
                    <div style="font-size: 18px; font-weight: 700; color: #10b981; margin-top: 2px;">{(successful/total_pages)*100:.0f}%</div>
                </div>
                <div style="padding: 6px; border-left: 1px solid #e2e8f0;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Avg Load Time</div>
                    <div style="font-size: 18px; font-weight: 700; color: #0f172a; margin-top: 2px;">{avg_load_time:.2f}s</div>
                </div>
                <div style="padding: 6px; border-left: 1px solid #e2e8f0;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 600; text-transform: uppercase;">Total Time</div>
                    <div style="font-size: 18px; font-weight: 700; color: #0f172a; margin-top: 2px;">{total_duration:.1f}s</div>
                </div>
            </div>

            <!-- Content Body -->
            <div style="padding: 24px 30px;">
                {seo_card_html}

                <h3 style="margin: 0 0 14px 0; font-size: 16px; color: #1e293b; font-weight: 600;">
                    📋 All Inspected Routes & Interactions Summary:
                </h3>
                
                <table style="width: 100%; border-collapse: collapse; font-size: 13px;">
                    <thead>
                        <tr style="background: #f1f5f9; text-align: left; color: #475569;">
                            <th style="padding: 10px 12px; border-radius: 6px 0 0 6px;">Target</th>
                            <th style="padding: 10px 12px;">Path</th>
                            <th style="padding: 10px 12px; text-align: center;">Status</th>
                            <th style="padding: 10px 12px; text-align: right;">Load</th>
                            <th style="padding: 10px 12px; text-align: center; border-radius: 0 6px 6px 0;">JS Errors</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows_html}
                    </tbody>
                </table>

                {screenshots_info_html}

                <div style="margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e7eb; font-size: 12px; color: #6b7280; line-height: 1.5;">
                    <p style="margin: 0;">
                        🤖 <strong>Zyphuel Autonomous Watchdog</strong> is scheduled for <strong>{total_runs_day} cycles daily</strong> (every 18 minutes).
                        Each cycle simulates real organic Google search queries, SERP click-throughs, stepped human reading dwell times, and visual screenshot proofs.
                    </p>
                </div>
            </div>
        </div>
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
    screenshot_paths: List[Path]
) -> bool:
    """Sends the HTML report with screenshot attachments to RECIPIENT_EMAIL via SMTP."""
    screenshot_names = [p.name for p in screenshot_paths if p.exists()]
    html_content = build_html_report(
        run_number=run_number,
        total_runs_day=total_runs_day,
        results=results,
        seo_summary=seo_summary,
        total_duration=total_duration,
        screenshot_names=screenshot_names
    )

    try:
        with open(EMAIL_PREVIEW_HTML, "w", encoding="utf-8") as f:
            f.write(html_content)
    except Exception as e:
        print(f"[-] Could not save local email preview: {e}")

    if not SMTP_EMAIL or not SMTP_PASSWORD or "your_sender_gmail" in SMTP_EMAIL:
        print("\n" + "=" * 76)
        print("ℹ️  SMTP NOT CONFIGURED (LOCAL MOCK MODE)")
        print(f"📧 Proof of working report generated for: {RECIPIENT_EMAIL}")
        print(f"💾 Full HTML Email Preview saved to:")
        print(f"   file:///{str(EMAIL_PREVIEW_HTML).replace('\\', '/')}")
        print("💡 To enable live automatic Gmail delivery:")
        print("   1. Open .env in your project folder")
        print("   2. Add your Gmail and 16-character App Password to SMTP_EMAIL & SMTP_PASSWORD")
        print("=" * 76 + "\n")
        return False

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    subject = f"✅ Zyphuel Watchdog & SEO Proof [Run {run_number}/{total_runs_day}] - {now_str}"

    msg = MIMEMultipart("mixed")
    msg["From"] = f"{SENDER_NAME} <{SMTP_EMAIL}>"
    msg["To"] = RECIPIENT_EMAIL
    msg["Subject"] = subject

    msg_html = MIMEText(html_content, "html", "utf-8")
    msg.attach(msg_html)

    for sc_path in screenshot_paths:
        if sc_path.exists():
            try:
                with open(sc_path, "rb") as f:
                    part = MIMEBase("image", "png")
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        "Content-Disposition",
                        f'attachment; filename="{sc_path.name}"'
                    )
                    msg.attach(part)
            except Exception as e:
                print(f"[-] Failed attaching screenshot {sc_path.name}: {e}")

    try:
        print(f"📤 Dispatching email report to {RECIPIENT_EMAIL} via {SMTP_HOST}:{SMTP_PORT}...")
        server = smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=25)
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(SMTP_EMAIL, SMTP_PASSWORD)
        server.sendmail(SMTP_EMAIL, [RECIPIENT_EMAIL], msg.as_string())
        server.quit()
        print(f"✅ Email report and proof screenshots sent successfully to {RECIPIENT_EMAIL}!")
        return True
    except Exception as e:
        print(f"❌ Failed to dispatch email to {RECIPIENT_EMAIL}: {e}")
        return False
