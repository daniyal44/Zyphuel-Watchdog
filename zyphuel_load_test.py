"""
================================================================================
  🚀 Zyphuel High-Performance Load Testing & Search Stress Benchmark
  Target: https://zyphuel.netlify.app
================================================================================
  Features:
  - Asynchronous (aiohttp) Engine with ThreadPool Fallback (Zero Setup)
  - Full Page Coverage (All Zyphuel Landing & Blog Pages)
  - Realistic Search Query Simulation (Multi-keyword live search requests)
  - Rotating Real-World Browser User-Agents & Modern HTTP Headers
  - Crash Risk & Netlify Edge CDN Health Analyzer
  - Detailed Latency Percentiles (Min, Avg, P50, P90, P95, P99, Max)
  - Real-time Live Terminal Progress
  - Optional CSV / JSON Export
================================================================================
"""

import sys
import time
import random
import urllib.parse
import statistics
import argparse
import json
import csv
from typing import List, Dict, Any, Optional

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Check for aiohttp availability
AIOHTTP_AVAILABLE = False
try:
    import asyncio
    import aiohttp
    AIOHTTP_AVAILABLE = True
except ImportError:
    import concurrent.futures
    import urllib.request
    import urllib.error

# ----------------------------------------------------------------------
# Target Pages Configuration
# ----------------------------------------------------------------------
BASE_URL = "https://zyphuel.netlify.app"

try:
    from config import PAGE_ROUTES
    PAGE_PATHS = [r["path"] for r in PAGE_ROUTES]
except ImportError:
    PAGE_PATHS = [
        "/",
        "/order/",
        "/services/",
        "/about/",
        "/download/",
        "/contact/",
        "/blog/",
        "/sitemap/",
        "/privacy/",
        "/terms/",
        "/blog/future-of-fuel-delivery-lahore/",
        "/blog/download-zyphuel-apk-guide/",
        "/blog/generator-refueling-services-lahore/",
        "/blog/generator-diesel-lpg-delivery-lahore/",
        "/blog/iot-telemetry-fuel-delivery/",
        "/blog/zyphuel-calibrated-telemetry-fleet/",
        "/404.html",
        "/sitemap.xml",
        "/robots.txt",
        "/feed.xml"
    ]

# Realistic Search Terms for Zyphuel (Strict Directive: Search ONLY for Zyphuel)
SEARCH_TERMS = [
    "Zyphuel",
    "Zyphuel fuel delivery",
    "Zyphuel Lahore",
    "Zyphuel Pakistan",
    "Zyphuel doorstep fuel delivery",
    "Zyphuel generator diesel",
    "Zyphuel online fuel booking",
    "Zyphuel order portal",
    "Zyphuel apk download",
    "Zyphuel app android",
    "Zyphuel Muhammad Daniyal",
    "Zyphuel CEO Muhammad Daniyal Lahore",
    "Zyphuel calibrated telemetry fleet",
    "Zyphuel IoT fuel telemetry",
    "Zyphuel blog fuel delivery",
    "Zyphuel 24/7 helpline emergency fuel",
    "Zyphuel daily diesel rates lahore"
]

SEARCH_ENDPOINTS = [
    "/?s={query}",
    "/?search={query}",
    "/blog?search={query}",
    "/blog?q={query}",
    "/services?search={query}",
]

try:
    from config import BROWSER_USER_AGENTS as USER_AGENTS
except ImportError:
    USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Safari/605.1.15",
        "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1",
        "Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.6668.70 Mobile Safari/537.36"
    ]


def generate_request_urls(rounds: int, search_ratio: float, cache_bust: bool = False) -> List[Dict[str, Any]]:
    """Builds a balanced list of page visits and search query requests."""
    items = []
    for _ in range(rounds):
        for path in PAGE_PATHS:
            full_url = urllib.parse.urljoin(BASE_URL, path)
            if cache_bust:
                delim = "&" if "?" in full_url else "?"
                full_url += f"{delim}_cb={random.randint(100000, 999999)}"
            items.append({"url": full_url, "type": "Page View", "label": path})

        # Add searching requests proportional to search_ratio
        search_count = max(1, int(len(PAGE_PATHS) * search_ratio))
        for _ in range(search_count):
            term = random.choice(SEARCH_TERMS)
            endpoint_tmpl = random.choice(SEARCH_ENDPOINTS)
            query_path = endpoint_tmpl.format(query=urllib.parse.quote_plus(term))
            search_url = urllib.parse.urljoin(BASE_URL, query_path)
            if cache_bust:
                search_url += f"&_cb={random.randint(100000, 999999)}"
            items.append({"url": search_url, "type": "Search Query", "label": f"Search: '{term}'"})

    random.shuffle(items)
    return items

# ----------------------------------------------------------------------
# Metrics Collector
# ----------------------------------------------------------------------
class RequestRecord:
    def __init__(self, url: str, label: str, req_type: str, status: int, latency_sec: float, error: Optional[str] = None):
        self.url = url
        self.label = label
        self.req_type = req_type
        self.status = status
        self.latency = latency_sec
        self.error = error

class TestCollector:
    def __init__(self, total_expected: int):
        self.total_expected = total_expected
        self.records: List[RequestRecord] = []
        self.completed = 0
        self.start_time = 0.0

    def add(self, record: RequestRecord):
        self.records.append(record)
        self.completed += 1

    def print_progress(self):
        if self.total_expected == 0:
            return
        elapsed = max(0.001, time.perf_counter() - self.start_time)
        pct = (self.completed / self.total_expected) * 100
        rps = self.completed / elapsed
        
        last_rec = self.records[-1] if self.records else None
        last_status = str(last_rec.status) if last_rec and last_rec.status > 0 else (last_rec.error if last_rec else "INIT")
        bar_len = 25
        filled = int(bar_len * (self.completed / self.total_expected))
        bar = "█" * filled + "░" * (bar_len - filled)
        
        sys.stdout.write(
            f"\r[{bar}] {pct:5.1f}% | Done: {self.completed}/{self.total_expected} | "
            f"RPS: {rps:5.1f} | Status: {last_status:<10}   "
        )
        sys.stdout.flush()

# ----------------------------------------------------------------------
# Async Engine (aiohttp)
# ----------------------------------------------------------------------
async def async_fetch(
    session: "aiohttp.ClientSession",
    item: Dict[str, Any],
    semaphore: "asyncio.Semaphore",
    collector: TestCollector,
    timeout_sec: float,
    lock: "asyncio.Lock"
):
    url = item["url"]
    label = item["label"]
    req_type = item["type"]
    
    headers = {
        "User-Agent": random.choice(USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,ur;q=0.8",
        "Accept-Encoding": "gzip, deflate",
        "Sec-Ch-Ua": '"Not/A)Brand";v="8", "Chromium";v="128"',
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": '"Windows"',
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1",
        "Upgrade-Insecure-Requests": "1"
    }

    async with semaphore:
        t0 = time.perf_counter()
        status = 0
        error_msg = None
        try:
            client_timeout = aiohttp.ClientTimeout(total=timeout_sec)
            async with session.get(url, headers=headers, timeout=client_timeout, allow_redirects=True) as resp:
                await resp.read()
                latency = time.perf_counter() - t0
                status = resp.status
        except asyncio.TimeoutError:
            latency = time.perf_counter() - t0
            error_msg = "Timeout"
        except Exception as e:
            latency = time.perf_counter() - t0
            error_msg = type(e).__name__

        record = RequestRecord(url, label, req_type, status, latency, error_msg)
        async with lock:
            collector.add(record)
            collector.print_progress()

async def run_async_suite(items: List[Dict[str, Any]], concurrency: int, timeout: float) -> TestCollector:
    collector = TestCollector(len(items))
    collector.start_time = time.perf_counter()
    semaphore = asyncio.Semaphore(concurrency)
    lock = asyncio.Lock()

    connector = aiohttp.TCPConnector(
        limit=concurrency * 2,
        limit_per_host=concurrency,
        enable_cleanup_closed=True,
        ttl_dns_cache=300
    )

    async with aiohttp.ClientSession(connector=connector) as session:
        tasks = [
            async_fetch(session, item, semaphore, collector, timeout, lock)
            for item in items
        ]
        await asyncio.gather(*tasks)

    sys.stdout.write("\n")
    return collector

# ----------------------------------------------------------------------
# Threaded Fallback Engine (Standard Library - Zero External Deps)
# ----------------------------------------------------------------------
def threaded_worker(item: Dict[str, Any], timeout_sec: float) -> RequestRecord:
    url = item["url"]
    label = item["label"]
    req_type = item["type"]
    
    headers = {
        "User-Agent": random.choice(USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }
    
    req = urllib.request.Request(url, headers=headers)
    t0 = time.perf_counter()
    status = 0
    error_msg = None
    
    try:
        with urllib.request.urlopen(req, timeout=timeout_sec) as response:
            _ = response.read()
            latency = time.perf_counter() - t0
            status = response.status
    except urllib.error.HTTPError as e:
        latency = time.perf_counter() - t0
        status = e.code
    except urllib.error.URLError as e:
        latency = time.perf_counter() - t0
        error_msg = str(e.reason)[:30]
    except Exception as e:
        latency = time.perf_counter() - t0
        error_msg = type(e).__name__

    return RequestRecord(url, label, req_type, status, latency, error_msg)

def run_threaded_suite(items: List[Dict[str, Any]], concurrency: int, timeout: float) -> TestCollector:
    collector = TestCollector(len(items))
    collector.start_time = time.perf_counter()

    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as executor:
        futures = [executor.submit(threaded_worker, item, timeout) for item in items]
        for f in concurrent.futures.as_completed(futures):
            res = f.result()
            collector.add(res)
            collector.print_progress()

    sys.stdout.write("\n")
    return collector

# ----------------------------------------------------------------------
# Comprehensive Reporting & Netlify Crash Analysis
# ----------------------------------------------------------------------
def analyze_and_report(collector: TestCollector, total_duration: float, export_csv_path: Optional[str] = None, export_json_path: Optional[str] = None):
    results = collector.records
    total_reqs = len(results)
    
    if total_reqs == 0:
        print("\n[!] Koi request complete nahi ho saki.")
        return

    successful = [r for r in results if 200 <= r.status < 300]
    redirects = [r for r in results if 300 <= r.status < 400]
    rate_limited = [r for r in results if r.status == 429]
    client_errs = [r for r in results if 400 <= r.status < 500 and r.status != 429]
    server_errs = [r for r in results if 500 <= r.status < 600]
    failed_reqs = [r for r in results if r.status == 0]

    latencies = [r.latency * 1000 for r in results if r.status > 0]
    latencies.sort()
    
    rps = total_reqs / total_duration if total_duration > 0 else 0.0

    print("\n" + "=" * 78)
    print(" 📊 ZYPHUEL COMPREHENSIVE PERFORMANCE & STRESS TEST REPORT")
    print("=" * 78)
    print(f"🎯 Target Domain     : {BASE_URL}")
    print(f"⏱️  Total Duration    : {total_duration:.2f} seconds")
    print(f"⚡ Throughput (RPS)  : {rps:.2f} Requests/Second")
    print(f"📦 Total Requests    : {total_reqs}")
    print("-" * 78)
    
    # HTTP Status distribution
    print("📈 HTTP STATUS CODES:")
    print(f"  • [2xx Success]     : {len(successful):>5}  ({(len(successful)/total_reqs)*100:5.1f}%)")
    print(f"  • [3xx Redirect]    : {len(redirects):>5}  ({(len(redirects)/total_reqs)*100:5.1f}%)")
    print(f"  • [429 Rate Limit]  : {len(rate_limited):>5}  ({(len(rate_limited)/total_reqs)*100:5.1f}%)")
    print(f"  • [4xx Client Err]  : {len(client_errs):>5}  ({(len(client_errs)/total_reqs)*100:5.1f}%)")
    print(f"  • [5xx Server Err]  : {len(server_errs):>5}  ({(len(server_errs)/total_reqs)*100:5.1f}%)")
    print(f"  • [Failed/Timeouts] : {len(failed_reqs):>5}  ({(len(failed_reqs)/total_reqs)*100:5.1f}%)")
    print("-" * 78)

    # Latency Percentiles
    if latencies:
        avg_l = statistics.mean(latencies)
        med_l = statistics.median(latencies)
        min_l = min(latencies)
        max_l = max(latencies)
        p90_l = latencies[int(len(latencies) * 0.90)]
        p95_l = latencies[int(len(latencies) * 0.95)]
        p99_l = latencies[min(len(latencies) - 1, int(len(latencies) * 0.99))]

        print("⏱️  LATENCY BREAKDOWN (Server Response Times):")
        print(f"  • Minimum (Fastest) : {min_l:7.2f} ms")
        print(f"  • Average (Mean)    : {avg_l:7.2f} ms")
        print(f"  • Median (P50)      : {med_l:7.2f} ms")
        print(f"  • 90th Percentile   : {p90_l:7.2f} ms")
        print(f"  • 95th Percentile   : {p95_l:7.2f} ms  (5% of requests took longer)")
        print(f"  • 99th Percentile   : {p99_l:7.2f} ms  (Worst 1% tail latency)")
        print(f"  • Maximum (Slowest) : {max_l:7.2f} ms")
    print("-" * 78)

    # Per-Category Performance (Pages vs Search)
    page_reqs = [r for r in results if r.req_type == "Page View"]
    search_reqs = [r for r in results if r.req_type == "Search Query"]

    def cat_stats(records, name):
        if not records:
            return
        succ = [r for r in records if 200 <= r.status < 300]
        lats = [r.latency * 1000 for r in records if r.status > 0]
        avg = f"{statistics.mean(lats):.1f} ms" if lats else "N/A"
        p95 = f"{sorted(lats)[int(len(lats)*0.95)]:.1f} ms" if lats else "N/A"
        print(f"  • {name:<15} : Total: {len(records):>4} | Success: {len(succ):>4} ({(len(succ)/len(records))*100:5.1f}%) | Avg Lat: {avg:>9} | P95: {p95:>9}")

    print("🔍 REQUEST TYPE BREAKDOWN:")
    cat_stats(page_reqs, "Regular Pages")
    cat_stats(search_reqs, "Search Queries")
    print("-" * 78)

    # URL Breakdown Table
    print("🌐 DETAILED PER-ROUTE BREAKDOWN:")
    print(f" {'Route / Target':<42} | {'Reqs':<5} | {'Avg Lat':<10} | {'P95 Lat':<10} | {'Status Codes'}")
    print(" " + "-" * 76)
    
    url_groups: Dict[str, List[RequestRecord]] = {}
    for r in results:
        url_groups.setdefault(r.label, []).append(r)

    for label, group in url_groups.items():
        count = len(group)
        grp_lats = [x.latency * 1000 for x in group if x.status > 0]
        avg_str = f"{statistics.mean(grp_lats):.1f} ms" if grp_lats else "N/A"
        grp_lats.sort()
        p95_str = f"{grp_lats[int(len(grp_lats)*0.95)]:.1f} ms" if grp_lats else "N/A"
        statuses = set(x.status for x in group)
        status_str = ", ".join(str(s) for s in sorted(statuses))
        display_label = (label[:39] + '...') if len(label) > 42 else label
        print(f" {display_label:<42} | {count:<5} | {avg_str:<10} | {p95_str:<10} | {status_str}")

    print("=" * 78)
    
    # ------------------------------------------------------------------
    # Infrastructure Health & Crash Risk Evaluation
    # ------------------------------------------------------------------
    print("🛡️  CRASH RISK & INFRASTRUCTURE EVALUATION:")
    
    crash_risk = "LOW / EXCELLENT"
    reasons = []

    if len(server_errs) > 0:
        crash_risk = "CRITICAL / SERVER ERRORS DETECTED"
        reasons.append(f"⚠️ {len(server_errs)} HTTP 5xx errors encountered! Backend functions or SSR origin crashed or threw unhandled errors.")
    
    if len(failed_reqs) > (total_reqs * 0.05):
        crash_risk = "HIGH / HIGH CONNECTION DROPS"
        reasons.append(f"⚠️ {len(failed_reqs)} network timeouts or connection resets detected. Server queue is overflowing.")

    if len(rate_limited) > 0:
        reasons.append(f"🛡️ {len(rate_limited)} HTTP 429 (Rate Limited) requests. Netlify WAF / anti-DDoS throttled requests safely. The site DID NOT crash, but rate protection engaged.")

    if len(client_errs) > 0:
        reasons.append(f"ℹ️ {len(client_errs)} HTTP 4xx Client Error(s) detected. Check target route URLs.")

    if not reasons and len(successful) == total_reqs:
        reasons.append("✅ 100% of requests served successfully. Zyphuel's Netlify Edge CDN handles this concurrent load with zero packet drop.")
        if latencies and statistics.mean(latencies) < 350:
            reasons.append("⚡ Excellent Latency: Response times are well within global CDN standards (<350ms).")

    print(f"  Status: [{crash_risk}]")
    for reason in reasons:
        print(f"  • {reason}")
    print("=" * 78)

    # ------------------------------------------------------------------
    # File Export (CSV / JSON)
    # ------------------------------------------------------------------
    if export_csv_path:
        try:
            with open(export_csv_path, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Timestamp", "Type", "Label", "URL", "Status", "Latency_ms", "Error"])
                for r in results:
                    writer.writerow([
                        time.strftime("%Y-%m-%d %H:%M:%S"),
                        r.req_type,
                        r.label,
                        r.url,
                        r.status,
                        f"{r.latency * 1000:.2f}",
                        r.error or ""
                    ])
            print(f"📁 CSV Report saved successfully to: {export_csv_path}")
        except Exception as e:
            print(f"❌ Failed to export CSV: {e}")

    if export_json_path:
        try:
            data = {
                "target": BASE_URL,
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "total_requests": total_reqs,
                "duration_seconds": total_duration,
                "requests_per_second": rps,
                "metrics": {
                    "success_2xx": len(successful),
                    "redirect_3xx": len(redirects),
                    "rate_limited_429": len(rate_limited),
                    "client_error_4xx": len(client_errs),
                    "server_error_5xx": len(server_errs),
                    "network_failures": len(failed_reqs),
                },
                "latency_ms": {
                    "min": min_l if latencies else None,
                    "avg": avg_l if latencies else None,
                    "median": med_l if latencies else None,
                    "p95": p95_l if latencies else None,
                    "p99": p99_l if latencies else None,
                    "max": max_l if latencies else None,
                },
                "routes": {
                    lbl: {
                        "count": len(grp),
                        "status_codes": list(set(x.status for x in grp)),
                        "avg_latency_ms": statistics.mean([x.latency*1000 for x in grp if x.status > 0]) if any(x.status > 0 for x in grp) else None
                    }
                    for lbl, grp in url_groups.items()
                }
            }
            with open(export_json_path, mode="w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            print(f"📁 JSON Report saved successfully to: {export_json_path}")
        except Exception as e:
            print(f"❌ Failed to export JSON: {e}")

# ----------------------------------------------------------------------
# Main Execution Entrypoint
# ----------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Zyphuel High-Performance Load Testing & Search Stress Tester",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Quick validation test (10 concurrent users, 3 rounds):
  python zyphuel_load_test.py -c 10 -r 3

  # High stress test with 50 concurrency and 15 rounds:
  python zyphuel_load_test.py -c 50 -r 15

  # Intensive search load test (60% search queries, cache-busting):
  python zyphuel_load_test.py -c 30 -r 10 --search-ratio 0.6 --cache-bust

  # Export results to CSV and JSON:
  python zyphuel_load_test.py -c 25 -r 5 --csv report.csv --json report.json
        """
    )
    parser.add_argument("-c", "--concurrency", type=int, default=15, help="Number of concurrent connections (default: 15)")
    parser.add_argument("-r", "--rounds", type=int, default=5, help="Number of test rounds through all routes (default: 5)")
    parser.add_argument("-s", "--search-ratio", type=float, default=0.35, help="Ratio of search query requests (0.0 to 1.0, default: 0.35)")
    parser.add_argument("-t", "--timeout", type=float, default=12.0, help="Per-request timeout in seconds (default: 12.0)")
    parser.add_argument("--cache-bust", action="store_true", help="Add random cache-busting tokens to bypass CDN edge cache")
    parser.add_argument("--csv", type=str, default=None, help="Export detailed report to CSV file")
    parser.add_argument("--json", type=str, default=None, help="Export summary report to JSON file")

    args = parser.parse_args()

    items = generate_request_urls(rounds=args.rounds, search_ratio=args.search_ratio, cache_bust=args.cache_bust)

    print("\n" + "=" * 78)
    print(" 🚀 STARTING ZYPHUEL LOAD TEST & PERFORMANCE BENCHMARK")
    print("=" * 78)
    print(f"📍 Target Website      : {BASE_URL}")
    print(f"👥 Concurrency Level   : {args.concurrency} concurrent workers")
    print(f"🔄 Test Rounds         : {args.rounds} cycles")
    print(f"📊 Total Requests Plan : {len(items)} requests ({len(PAGE_PATHS) * args.rounds} pages + {len(items) - (len(PAGE_PATHS) * args.rounds)} search queries)")
    print(f"⚡ Engine Mode         : {'Asynchronous (aiohttp)' if AIOHTTP_AVAILABLE else 'Multi-Threaded (Standard Library Fallback)'}")
    print(f"⏱️  Request Timeout    : {args.timeout}s")
    print(f"🛡️  Cache Busting      : {'Enabled (Testing Origin/Edge Compute)' if args.cache_bust else 'Disabled (Testing CDN Caching Performance)'}")
    if not AIOHTTP_AVAILABLE:
        print("\n💡 TIP: For maximum throughput (thousands of concurrent requests), install aiohttp:")
        print("   pip install aiohttp\n")
    print("=" * 78 + "\n")

    t_start = time.perf_counter()

    if AIOHTTP_AVAILABLE:
        collector = asyncio.run(run_async_suite(items, args.concurrency, args.timeout))
    else:
        collector = run_threaded_suite(items, args.concurrency, args.timeout)

    total_duration = time.perf_counter() - t_start

    analyze_and_report(collector, total_duration, export_csv_path=args.csv, export_json_path=args.json)

if __name__ == "__main__":
    main()
