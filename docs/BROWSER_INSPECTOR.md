# 🌐 Playwright Browser Inspector & Pure Brand Search Verification

## 1. Overview
The browser inspection module ([`browser_inspector.py`](file:///d:/Games/New%20folder-web/work/browser_inspector.py)) launches an authentic Chromium browser via Playwright to execute organic search engine simulations strictly for **`Zyphuel`**, verify the live operational health of the main homepage ([https://zyphuel.netlify.app/](https://zyphuel.netlify.app/)), and capture unforgeable visual proof (PNG screenshots, animated GIF storyboard, and H.264 MP4 video).

---

## 2. Strict Pure Brand Focus (No Internal Subpage Crawling)

Per the golden directives:
- All internal website subpage routes (`/order/`, `/services/`, `/blog/`, `/privacy/`, etc.) have been completely removed from the scripts.
- The inspector focuses **100% on searching `"Zyphuel"`** on search engines and landing directly on the main homepage (`https://zyphuel.netlify.app/`).

---

## 3. Human Search & Dwell Simulation

To feed authentic positive engagement signals into search engine ranking algorithms (e.g. Google NavBoost):
1. **Search Engine Entry & Keystroke Typing**:
   - Opens the search engine homepage (Google PK, Google Global, Bing, DuckDuckGo, Ecosia, Brave, etc.).
   - Moves the mouse cursor along a bezier curve to the search box and types `'Z'`, `'y'`, `'p'`, `'h'`, `'u'`, `'e'`, `'l'` character-by-character.
2. **SERP Scanning & Organic Click**:
   - Scrolls and scans the Search Engine Results Page (SERP) and clicks the Zyphuel organic result (or navigates with organic Referrer header).
3. **Stepped Micro-Scrolling & Dwell Duration**:
   - Scrolls progressively down the Zyphuel homepage and maintains an active human reading dwell time of 12 to 18 seconds.

---

## 4. Visual Evidence & Media Generation

During each inspection cycle:
- **Screenshots**: Saved to [`proof_screenshots/`](file:///d:/Games/New%20folder-web/work/proof_screenshots).
  - Human typing proof (`proof_human_typing_...png`).
  - Search engine SERP screenshot (`proof_serp_...png`).
  - Website homepage landing screenshot (`step2_landing_...png`).
  - Scrolled dwell reading snapshot (`step3_reading_...png`).
- **Animated GIF Storyboard**: Saved to [`proof_videos/proof_video_preview.gif`](file:///d:/Games/New%20folder-web/work/proof_videos).
  - Compiled via Pillow and embedded directly inline (`cid:proof_video_preview`) in the email body.
- **Playable MP4 Session Video**: Saved to [`proof_videos/`](file:///d:/Games/New%20folder-web/work/proof_videos).
  - Recorded in 1280x720 and automatically converted from `.webm` to universal **H.264 `.mp4` (`+faststart`)** (~1 MB) via `imageio-ffmpeg` for instant playback inside Gmail.
