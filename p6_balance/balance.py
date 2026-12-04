# python balance.py
#
# Load balancing: round-robin vs least-connections on 8 requests, where some requests are heavy (keep their connection longer).
import itertools

SERVERS = ["A", "B", "C"]
DURATIONS = [8, 1, 1, 8, 1, 1, 8, 1]      # request i arrives at time i and stays open DURATIONS[i-1] ticks

def simulate(name, pick):
    print(f"\n{name}")
    open_until, peak = {s: [] for s in SERVERS}, 0
    for t, d in enumerate(DURATIONS, 1):
        for s in SERVERS:                                          # finished requests leave
            open_until[s] = [end for end in open_until[s] if end > t]
        load = {s: len(v) for s, v in open_until.items()}
        s = pick(load)
        open_until[s].append(t + d)
        load[s] += 1
        peak = max(peak, max(load.values()))
        print(f"  request {t} -> server {s}   active: " + " ".join(f"{k}={v}" for k, v in load.items()))
    print(f"  most connections on one server: {peak}")

cycle = itertools.cycle(SERVERS)
simulate("Round robin (takes turns, ignores load)", lambda load: next(cycle))
simulate("Least connections (picks the least busy server)", lambda load: min(load, key=load.get))
