# python failover.py
#
# Failover: requests go to the primary server; when it fails they switch to the backup automatically.
import random

def primary(n):
    if random.random() < 0.3:                             # the primary fails 30% of the time
        raise ConnectionError("primary is down")
    return f"primary handled request {n}"

def backup(n):
    return f"backup handled request {n}"

for n in range(1, 9):
    try:
        print(primary(n))
    except ConnectionError as e:
        print(f"request {n}: {e} -> switching to backup")
        print(backup(n))
