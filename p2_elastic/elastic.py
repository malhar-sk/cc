# python elastic.py
#
# Elasticity: workers are added when the load grows (scale out) and leave by themselves when idle (scale in).
import queue, threading, time

tasks, workers = queue.Queue(), []

def worker(n):
    while True:
        try:
            t = tasks.get(timeout=1)                 # idle for 1 s -> leave
        except queue.Empty:
            print(f"worker-{n} leaves (scale in)")
            return
        time.sleep(0.3)                              # pretend work
        print(f"worker-{n} finished task {t}")

def add_workers(count):
    for _ in range(count):
        workers.append(threading.Thread(target=worker, args=(len(workers) + 1,)))
        workers[-1].start()

for t in range(1, 6):                                # small load
    tasks.put(t)
add_workers(2)
time.sleep(0.5)

print("load increases -> adding 3 workers (scale out)")
for t in range(6, 16):                               # big load
    tasks.put(t)
add_workers(3)

for w in workers:
    w.join()
