# python replica.py
#
# Data replication: copy a file to 3 storage nodes (folders), check with SHA-256, corrupt one copy, then repair it.
import hashlib, pathlib

DATA = b"Important cloud data"
nodes = [pathlib.Path(f"replica_nodes/node{i}/data.txt") for i in (1, 2, 3)]

def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()[:10]

good = hashlib.sha256(DATA).hexdigest()[:10]             # fingerprint of the original

def report(title):
    print(title)
    for f in nodes:
        print(f"  {f.parent.name}: {sha(f)}  {'OK' if sha(f) == good else 'CORRUPTED'}")

for f in nodes:                                           # replicate
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(DATA)
report("replicated to 3 nodes:")

nodes[1].write_bytes(b"garbage")                          # node2 gets corrupted
report("after corrupting node2:")

for f in nodes:                                           # repair from a healthy copy
    if sha(f) != good:
        f.write_bytes(nodes[0].read_bytes())
report("after repair:")
