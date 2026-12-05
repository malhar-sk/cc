# python docker_sim.py
#
# STAND-IN for Docker (no Docker needed): each "container" is a separate process. Deploy 3, list them, remove them.
import subprocess, sys, time

boxes = []
for i in (1, 2, 3):                                       # scale out   (docker run -d)
    boxes.append(subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"]))
    print(f"deployed cc_instance_{i}")

time.sleep(1)
for i, p in enumerate(boxes, 1):                          # list        (docker ps)
    print(f"cc_instance_{i} - {'Up' if p.poll() is None else 'Exited'} (pid {p.pid})")

for i, p in enumerate(boxes, 1):                          # scale in    (docker rm -f)
    p.kill()
    p.wait()
    print(f"removed cc_instance_{i}")
