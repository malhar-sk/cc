# pip install psutil
# python monitor.py
# python monitor.py 5 2
#
# Resource monitoring: prints CPU, memory and disk usage a few times and raises an alert above a threshold.
import os, sys
import psutil

SAMPLES = int(sys.argv[1]) if len(sys.argv) > 1 else 3        # number of readings
EVERY = float(sys.argv[2]) if len(sys.argv) > 2 else 1        # seconds between readings
LIMIT = {"CPU": 80, "Memory": 80, "Disk": 90}                 # alert thresholds in %

for i in range(1, SAMPLES + 1):
    now = {"CPU": psutil.cpu_percent(interval=EVERY),         # averages over EVERY seconds
           "Memory": psutil.virtual_memory().percent,
           "Disk": psutil.disk_usage(os.path.abspath(os.sep)).percent}
    print(f"[{i}/{SAMPLES}] " + " | ".join(f"{k}: {v:5.1f}%" for k, v in now.items()))
    for k, v in now.items():
        if v > LIMIT[k]:
            print(f"    ALERT: {k} usage {v}% is above {LIMIT[k]}%")
