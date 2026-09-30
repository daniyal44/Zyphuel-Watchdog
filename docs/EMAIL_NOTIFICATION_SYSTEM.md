# 📧 Email Notification System & 7,200 Search Milestone Reports

## 1. Overview
The email system delivers executive-grade monitoring and SEO progress reports to:
* **Recipient**: `m.daniyalkhan490@gmail.com`
* **Sender**: `Zyphuel Autonomous Watchdog & SEO Promoter`

---

## 2. Daily Email & Search Calculation

The user directive requires:
1. Non-stop searches totaling **86,400 per day** ($1\text{ search/sec}$).
2. An email sent after **every 7,200 searches**.
3. Daily email count strictly within **10–15 emails per day**.

$$\text{Daily Searches} = 86,400$$
$$\text{Searches Per Milestone} = 7,200$$

$$\text{Daily Total Emails} = \frac{86,400}{7,200} = \mathbf{12 \text{ Emails / Day}}$$
$$\text{Time Interval} = \frac{7,200 \text{ searches}}{3,600 \text{ searches/hour}} = \mathbf{2 \text{ Hours (120 Minutes)}}$$

> **Conclusion**: The milestone trigger delivers exactly 12 emails across 24 hours, perfectly respecting the 10–15 emails/day budget!

---

## 3. Strict Quota Enforcement & Anti-Spam Guard

To guarantee that the user's inbox is never flooded under any failure or retry loop:
* **Target Daily Emails**: 12 emails / day.
* **Hard Safety Cap**: `MAX_EMAILS_PER_DAY = 14`.
* **Behavior on Cap Reached**: If `emails_sent_today >= 14`, the dispatcher logs:
  `⚠️ DAILY EMAIL BUDGET LIMIT REACHED: 14/14 emails sent today.`
  It writes the report to [`latest_email_proof.html`](file:///d:/Games/New%20folder-web/work/latest_email_proof.html) and suppresses SMTP dispatch.
* **Midnight Reset**: At `00:00:00`, `emails_sent_today` automatically resets to 0.

---

## 4. Email HTML Report Components

Every milestone report is styled with a modern, high-contrast executive theme:

1. **Header & Milestone Badge**:
   - Title: `🎯 ZYPHUEL 7,200 SEARCHES MILESTONE DASHBOARD`
   - Subtitle: `Milestone #X of 12 | Triggered Every 7,200 Searches (Strictly 12 Emails / Day)`
   - Status: `✅ MILESTONE #X / 12 COMPLETE`

2. **Progress Bar**:
   - Gradient bar showing percentage of 86,400 searches completed ($0\% \dots 100\%$).
   - Current count vs next milestone target.

3. **Metrics Cards**:
   - **Search Query**: `'Zyphuel'` (Exclusive brand focus).
   - **This Milestone**: `+7,200 Searches` (1 search/sec pace).
   - **Email Quota**: `Email #X of 12` (Strict budget preserved).

4. **Multi-Engine Distribution**:
   - Chips showing exact search counts on Google PK, Bing, DuckDuckGo, Yahoo, Ecosia, Baidu, Startpage, etc.

5. **Multi-Browser Distribution**:
   - Chips showing simulated traffic from Chrome, Edge, Firefox, Safari, Samsung Internet, and Opera GX.

6. **Active Dwell Time & Navigation Trail**:
   - Simulated human reading time (15–28 seconds per session).
   - Click-by-click trail recording search engine entry, landing page, and internal link traversal.

7. **All 22 Monitored Routes Status**:
   - Full status table (HTTP 200), latency in seconds, and console error counts.

8. **Proof Attachments**:
   - Google SERP screenshot proving `'Zyphuel'` was searched.
   - Website landing page proof screenshot.
   - Dwell reading screenshot.

---

## 5. SMTP Connection & Delivery Strategy

The dispatcher implements a 3-tier resilient delivery strategy:
1. **Tier 1 (Primary)**: `smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=45)`
   - Direct encrypted SSL connection from byte 0.
   - Eliminates STARTTLS socket dropouts on Windows.
2. **Tier 2 (Fallback)**: `smtplib.SMTP("smtp.gmail.com", 587, timeout=45)` with `server.starttls()`
   - Used if port 465 is blocked by network firewalls.
3. **Tier 3 (Payload Safeguard)**:
   - If an attachment causes socket timeouts, the dispatcher automatically strips heavy media and retries with pure HTML + top screenshots, guaranteeing 100% inbox delivery.
