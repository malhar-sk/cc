# python scale.py
# python scale.py 12 4
#
# Vertical vs horizontal scaling: the same jobs on 1 worker, on 1 bigger machine (threads) and on several machines (processes).
import sys, time
from multiprocessing import Pool
from multiprocessing.pool import ThreadPool

JOBS = max(0, int(sys.argv[1])) if len(sys.argv) > 1 else 8    # number of jobs
SIZE = max(1, int(sys.argv[2])) if len(sys.argv) > 2 else 4    # how far we scale up / out

def job(_):
    time.sleep(0.2)                       # pretend work (0.2 s)

def timed(pool_class, workers):
    with pool_class(workers) as pool:
        pool.map(abs, range(workers))     # warm-up: start every worker first
        start = time.time()
        pool.map(job, range(JOBS))        # all jobs run on the workers
        return time.time() - start

if __name__ == "__main__":
    print(f"{JOBS} jobs of 0.2 s each (worker start-up time not counted)")
    print(f"baseline   : 1 worker                          {timed(ThreadPool, 1):.2f} s")
    print(f"vertical   : 1 machine, {SIZE} threads (bigger box)  {timed(ThreadPool, SIZE):.2f} s")
    print(f"horizontal : {SIZE} machines (processes)            {timed(Pool, SIZE):.2f} s")
