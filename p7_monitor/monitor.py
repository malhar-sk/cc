# pip install psutil
# python monitor.py
#
# Resource monitoring: reads CPU, memory and disk usage 3 times and raises an alert above a limit.
import os, psutil

for _ in range(3):
    cpu = psutil.cpu_percent(interval=1)                  # averaged over 1 second
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage(os.path.abspath(os.sep)).percent
    print(f"CPU {cpu}% | Memory {mem}% | Disk {disk}%")
    for name, value, limit in (("CPU", cpu, 80), ("Memory", mem, 80), ("Disk", disk, 90)):
        if value > limit:
            print(f"  ALERT: {name} is above {limit}%")
