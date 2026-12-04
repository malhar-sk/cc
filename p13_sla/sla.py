# python sla.py
# python sla.py 300 https://www.python.org https://github.com
#
# SLA monitoring: measures the response time of each URL and flags a violation when it is above the limit (ms).
import sys, time, urllib.request

LIMIT_MS = float(sys.argv[1]) if len(sys.argv) > 1 else 500
URLS = sys.argv[2:] or ["https://www.python.org", "https://www.google.com", "https://github.com"]

violations = 0
for url in URLS:
    start = time.time()
    try:
        urllib.request.urlopen(url, timeout=5).read(1)         # wait until the first byte arrives
        ms = (time.time() - start) * 1000
        ok = ms <= LIMIT_MS
        print(f"{'OK       ' if ok else 'VIOLATION'}  {ms:8.1f} ms  {url}")
    except Exception as e:                                     # a failed / unreachable URL is a violation too
        ok = False
        print(f"VIOLATION  failed ({type(e).__name__})  {url}")
    violations += not ok
print(f"{violations} of {len(URLS)} checks violated the SLA limit of {LIMIT_MS:g} ms")
