# python replica.py
# python replica.py "my data" 4
#
# Data replication: copy a file to several storage nodes (folders), check with SHA-256, corrupt one copy, then repair it.
import hashlib, pathlib, sys

DATA = sys.argv[1] if len(sys.argv) > 1 else "Important cloud data"
NODES = max(2, int(sys.argv[2])) if len(sys.argv) > 2 else 3
files = [pathlib.Path("replica_nodes") / f"node{i}" / "data.txt" for i in range(1, NODES + 1)]
good = hashlib.sha256(DATA.encode()).hexdigest()               # fingerprint of the original

def report(title):
    print(title)
    for f in files:
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        print(f"  {f.parent.name}: {h[:12]}  {'OK' if h == good else 'CORRUPTED'}")

for f in files:                                                # replicate to every node
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(DATA.encode())                               # UTF-8, same bytes the fingerprint was made from
report(f"replicated to {NODES} nodes:")

with files[1].open("a") as f:                                  # simulate corruption on node2
    f.write("garbage")
report("after corrupting node2:")

for f in files:                                                # repair: copy a healthy replica over the bad one
    if hashlib.sha256(f.read_bytes()).hexdigest() != good:
        f.write_bytes(files[0].read_bytes())
report("after repair from node1:")
