# python scale.py
#
# Vertical vs horizontal scaling: the same 8 jobs on 1 worker, 4 threads (one bigger machine) and 4 processes (more machines).
import time
from multiprocessing import Pool
from multiprocessing.pool import ThreadPool

def job(_):
    time.sleep(0.2)                           # pretend work

def timed(pool_class, workers):
    with pool_class(workers) as pool:
        pool.map(abs, range(workers))         # warm-up: start the workers first
        start = time.time()
        pool.map(job, range(8))               # run the 8 jobs
        return time.time() - start

if __name__ == "__main__":
    print(f"1 worker                : {timed(ThreadPool, 1):.2f} s")
    print(f"vertical   (4 threads)  : {timed(ThreadPool, 4):.2f} s   one bigger machine")
    print(f"horizontal (4 processes): {timed(Pool, 4):.2f} s   more machines")
