# python elastic.py
# python elastic.py 20 3
#
# Elasticity: workers are added when the workload grows and leave by themselves when there is nothing left to do.
import queue, sys, threading, time

TASKS = max(0, int(sys.argv[1])) if len(sys.argv) > 1 else 15    # total tasks
START = max(0, int(sys.argv[2])) if len(sys.argv) > 2 else 2     # workers at the start

tasks, done, threads = queue.Queue(), [], []

def worker(wid):
    while True:
        try:
            t = tasks.get(timeout=1)               # nothing for 1 s -> scale in
        except queue.Empty:
            print(f"worker-{wid}: queue empty, leaving (scale in)")
            return
        time.sleep(0.3)                            # pretend work
        done.append(t)
        print(f"worker-{wid}: finished task {t}")

def add_workers(n):
    for _ in range(n):
        threads.append(threading.Thread(target=worker, args=(len(threads) + 1,)))
        threads[-1].start()

first = min(5, TASKS)
for t in range(1, first + 1):
    tasks.put(t)
print(f"start: {first} tasks, {START} workers")
add_workers(START)
time.sleep(0.5)

print(f"workload increases: {TASKS - first} more tasks")
for t in range(first + 1, TASKS + 1):
    tasks.put(t)
if tasks.qsize():
    extra = max(1, tasks.qsize() // 3)             # add workers in proportion to the backlog
    print(f"adding {extra} workers (scale out)")
    add_workers(extra)

for t in threads:
    t.join()
print(f"done: {len(done)} of {TASKS} tasks finished, {len(threads)} workers used in total")
