# python balance.py
#
# Load balancing: round-robin vs least-connections. Heavy requests keep their connection open longer.
import itertools

HOLD = [8, 1, 1, 8, 1, 1, 8, 1]             # request i arrives at time i and stays open HOLD[i-1] ticks

def simulate(name, pick):
    print(name)
    ends = {"A": [], "B": [], "C": []}       # when each open connection of each server ends
    for t, hold in enumerate(HOLD, 1):
        for s in ends:
            ends[s] = [e for e in ends[s] if e > t]       # finished requests leave
        load = {s: len(e) for s, e in ends.items()}       # open connections right now
        server = pick(load)
        ends[server].append(t + hold)
        print(f"  request {t} -> {server}   (open before: {load})")

turn = itertools.cycle("ABC")
simulate("Round robin - takes turns, ignores load", lambda load: next(turn))
simulate("Least connections - picks the least busy server", lambda load: min(load, key=load.get))
