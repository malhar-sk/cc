# python docker_sim.py
# python docker_sim.py 5
#
# STAND-IN for Docker (no Docker needed): each "container" is a separate OS process; deploy N, list them, scale down.
import subprocess, sys, time

N = max(1, int(sys.argv[1])) if len(sys.argv) > 1 else 3
boxes, started = {}, {}                          # name -> process, name -> start time

for i in range(1, N + 1):                        # scale out  (like: docker run -d)
    name = f"cc_instance_{i}"
    boxes[name] = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
    started[name] = time.time()
    print("deployed", name)

time.sleep(1)
print("running:")                                # like: docker ps
for name, p in boxes.items():
    state = "Up" if p.poll() is None else "Exited"
    print(f"  {name} - {state} {time.time() - started[name]:.0f} seconds (pid {p.pid})")

for name, p in boxes.items():                    # scale in  (like: docker rm -f)
    p.kill()
    p.wait()
    print("removed", name)
