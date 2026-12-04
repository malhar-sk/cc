# python failover.py
# python failover.py 10 0.5
#
# Failover: requests go to the primary server; when it fails they switch to the backup automatically.
import random, sys

REQUESTS = int(sys.argv[1]) if len(sys.argv) > 1 else 8          # number of requests
P_FAIL = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3        # chance (0-1) that the primary is down

def primary(n):
    if random.random() < P_FAIL:
        raise ConnectionError("primary is down")
    return f"primary handled request {n}"

def backup(n):
    return f"backup handled request {n}"

switched = 0
for n in range(1, REQUESTS + 1):
    try:
        print(primary(n))
    except ConnectionError as e:
        switched += 1
        print(f"request {n}: {e} -> switching to backup")
        print(backup(n))
print(f"{REQUESTS} requests served, {switched} of them failed over to the backup")
