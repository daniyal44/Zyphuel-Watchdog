# 📧 Email Notification System & 3,600 Search Milestone Reports (24 Emails / Day)

## 1. Overview
The email system delivers executive-grade monitoring and SEO progress reports to:
* **Recipient**: `m.daniyalkhan490@gmail.com`
* **Sender**: `Zyphuel Autonomous Watchdog & SEO Promoter`

---

## 2. Daily Email & Search Calculation

The user directive requires:
1. Non-stop searches totaling **86,400 per day** ($1\text{ search/sec}$).
2. An email sent after **every 3,600 searches** (every 1 hour).
3. Daily email target of **exactly 24 emails per day**.

$$\text{Daily Searches} = 86,400$$
$$\text{Searches Per Milestone} = 3,600$$

$$\text{Daily Total Emails} = \frac{86,400}{3,600} = \mathbf{24 \text{ Emails / Day}}$$
$$\text{Time Interval} = \frac{3,600 \text{ searches}}{3,600 \text{ searches/hour}} = \mathbf{1 \text{ Hour (60 Minutes)}}$$

> **Conclusion**: The milestone trigger delivers exactly 24 emails across 24 hours (1 email every hour)!

---

## 3. Strict Quota Enforcement & Anti-Spam Guard

To guarantee reliable delivery of all 24 daily emails without runaway loops:
* **Target Daily Emails**: 24 emails / day.
* **Hard Safety Cap**: `MAX_EMAILS_PER_DAY = 28`.
* **Behavior on Cap Reached**: If `emails_sent_today >= 28`, the dispatcher writes the report to [`latest_email_proof.html`](file:///d:/Games/New%20folder-web/work/latest_email_proof.html) and suppresses SMTP dispatch.
* **Midnight Reset**: At `00:00:00`, `emails_sent_today` automatically resets to 0.

---

## 4. Video Proof & RFC 2387 `multipart/related` MIME Packaging

1. **Playable H.264 `.mp4` Video Attachment**:
   - Raw Playwright `.webm` recordings cannot be played by Gmail's Google Drive previewer (*"There was a problem while playing this video"*).
   - The system automatically converts every recording to universal **MP4 (H.264 / `yuv420p` / `+faststart`)** using `imageio-ffmpeg`.
   - The `.mp4` file (~1 MB) plays natively and immediately inside Gmail on desktop and mobile!
2. **Inline Animated GIF Video Preview (`cid:proof_video_preview`)**:
   - Compiled from sequential session screenshots (`proof_video_preview.gif`) and embedded inside a `multipart/related` MIME container so it animates directly inside the email body upon opening.

---

## 5. Email HTML Report Components

1. **Header & Milestone Badge**:
   - Title: `🎯 ZYPHUEL 3,600 SEARCHES MILESTONE DASHBOARD`
   - Subtitle: `Milestone #X of 24 | Triggered Every 3,600 Searches (Strictly 24 Emails / Day - 1 Every Hour)`
   - Status: `✅ MILESTONE #X / 24 COMPLETE`
2. **Live Video Proof Card**:
   - Inline animated GIF storyboard + `.mp4` video attachment badge.
3. **Progress Bar & Metrics Cards**:
   - **Search Query**: `'Zyphuel'` (Exclusive brand focus).
   - **This Milestone**: `+3,600 Searches` (1 search/sec pace).
   - **Email Quota**: `Email #X of 24` (Schedule: 1 Email Every 1 Hour).
4. **Multi-Engine & Multi-Browser Distribution**:
   - Chips showing search counts across 12 search engines and 12 browser profiles.
5. **Active Dwell Time & Navigation Trail**:
   - Simulated human reading time and organic SERP click trail.
6. **Homepage Verification & Inline Screenshot Proofs**:
   - HTTP 200 status, load time, and inline SERP + Homepage landing screenshots.

---

## 6. SMTP Connection & Delivery Strategy

1. **Tier 1 (Primary)**: `smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=45)`
2. **Tier 2 (Fallback)**: `smtplib.SMTP("smtp.gmail.com", 587, timeout=45)` with `server.starttls()`
3. **Tier 3 (Payload Safeguard)**: Lightweight HTML fallback if network instability occurs.
