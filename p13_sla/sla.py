# python sla.py
#
# SLA monitoring: measures the response time of each URL and flags a violation when it is above the limit.
import time, urllib.request

LIMIT_MS = 500
URLS = ["https://www.python.org", "https://www.google.com", "https://github.com"]

for url in URLS:
    start = time.time()
    try:
        urllib.request.urlopen(url, timeout=5).read(1)          # wait for the first byte
        ms = (time.time() - start) * 1000
        print(f"{'OK       ' if ms <= LIMIT_MS else 'VIOLATION'}  {ms:7.1f} ms  {url}")
    except Exception as e:                                      # a failed URL is a violation too
        print(f"VIOLATION  failed ({type(e).__name__})  {url}")
