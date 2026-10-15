# Findings & Discoveries

## 1. Why Proofs Looked Fake
* Inspecting `proof_screenshots/proof_serp_run_18_1_google_pk.png` revealed Google's `reCAPTCHA` / `"Our systems have detected unusual traffic"` error screen.
* Yahoo search produced a completely blank white screen.
* The script previously took screenshots of these broken screens and attached them to emails while claiming in the text that an organic search click occurred via injected `Referer`.
* **Fix Required**: Detect bot challenges/CAPTCHAs, dismiss cookie consent banners, use stealth Playwright arguments, and verify actual organic search result elements exist before capturing SERP proof.

## 2. Laptop Scheduling
* `ZyphuelAutonomousWatchdog` and `Zyphuel86400SearchEngine` were in Windows Task Scheduler.
* The user explicitly requested: *"laptop per koi be script run nai hone chaye sirf server per he run hone chaye"*.
* Both tasks must be deleted from Windows Task Scheduler so the laptop has zero background load.

## 3. Server Execution
* `.github/workflows/zyphuel_cloud_monitor.yml` runs every hour (`0 * * * *`) on GitHub's Ubuntu cloud runners (24 runs per day).
* `render.yaml` and `Dockerfile` are available for 24/7 continuous cloud daemon deployment.
* Cloud execution eliminates all laptop dependency.
