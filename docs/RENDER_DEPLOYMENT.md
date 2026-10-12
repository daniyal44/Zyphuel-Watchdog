# ☁️ Render 24/7 Cloud Deployment Guide

This guide walks you through deploying the **Zyphuel Autonomous Watchdog & 86,400 Search Engine** on **Render.com** (100% Free Tier).

Once deployed on Render, the system runs **24/7 non-stop in the cloud**, executing searches strictly for **`Zyphuel`** and sending **24 milestone reports per day (1 every hour)** even when your laptop is completely turned off!

---

## 🚀 1-Click / Step-by-Step Deployment on Render

### Step 1: Sign In to Render
1. Open [**https://render.com**](https://render.com).
2. Click **Get Started** or **Sign In** using your **GitHub account** (this makes importing your repo 1-click).

---

### Step 2: Create a New Web Service
1. In the Render Dashboard, click the blue **"New +"** button at the top-right.
2. Select **"Web Service"**.
3. Under *Connect a repository*, find and select your repository:
   👉 **`daniyal44/Zyphuel-Watchdog`** (Click **Connect**).

---

### Step 3: Configure Settings
Fill in these simple fields:

| Field | Value |
|---|---|
| **Name** | `zyphuel-watchdog` |
| **Region** | Choose any (e.g. `Oregon (US West)` or `Frankfurt (EU)`) |
| **Language** | **Docker** (Render will auto-detect [`Dockerfile`](file:///d:/Games/New%20folder-web/work/Dockerfile)) |
| **Instance Type** | **Free** ($0 / month) |

---

### Step 4: Add Environment Variables (Secrets)
Scroll down to the **Environment Variables** section and click **"Add Environment Variable"**:

1. **Key:** `SMTP_EMAIL`  
   **Value:** `m.daniyalkhan490@gmail.com`

2. **Key:** `SMTP_PASSWORD`  
   **Value:** *(Your Gmail App Password from `.env`)*

3. **Key:** `RECIPIENT_EMAIL`  
   **Value:** `m.daniyalkhan490@gmail.com`

4. **Key:** `PORT`  
   **Value:** `10000`

---

### Step 5: Click "Deploy Web Service"
Click the blue **"Deploy Web Service"** button at the bottom.

* Render will pull your Docker image, install Chromium and dependencies (`playwright`, `aiohttp`, `Pillow`, `imageio-ffmpeg`), and launch:
  `python zyphuel_auto_monitor.py --daemon`
* Within 2–3 minutes, you will see:
  `==> Your service is live 🎉`
  `==> Available at: https://zyphuel-watchdog.onrender.com`

---

## 🌟 What Happens After Deployment?

1. **24/7 Non-Stop 86,400 Searches**:
   The cloud server will continuously execute searches strictly for `'Zyphuel'` across all 12 search engines and 12 browser profiles at 1 req/sec.
2. **Hourly Milestone Email Delivery (24 Emails / Day)**:
   Every 3,600 searches (every 1 hour), Render will inspect the homepage, generate the inline animated GIF preview and playable `.mp4` video, and send your detailed milestone report to `m.daniyalkhan490@gmail.com`.
3. **Live Public Web Dashboard**:
   You can open your Render link (`https://zyphuel-watchdog.onrender.com`) on your phone or computer anytime to see a live visual progress bar and search count.
4. **Laptop Can Be Powered Off 100%**:
   The entire system lives and runs on Render's cloud servers.

---

## 💡 Keeping the Free Web Service Awake 24/7 (Preventing Sleep)

Render's Free Tier spins down free web services if they receive no HTTP visits for 15 minutes. To keep it awake 24/7 forever:
1. Open free website [**https://cron-job.org**](https://cron-job.org) or [**https://uptimerobot.com**](https://uptimerobot.com).
2. Create a free monitor/ping that calls your Render URL every 10 minutes:
   `https://zyphuel-watchdog.onrender.com/health`
3. This keeps your Render container **permanently awake 24 hours a day, 365 days a year without ever stopping!**
