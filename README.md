# cc

Simple, compact Python programs for the **Cloud Computing and Architecture** (UBTCEPE304) programming practicals.
Each program is short (10-30 lines), has no menus and no arguments. To try other numbers, change the values at the top of the program.

## How to run

1. Open a terminal / cmd **inside the practical's folder** (for example `cd p1_scaling`).
2. Type the command written in the first comment lines of the program.

Needs Python 3.8 or newer. Only two programs need an extra package:

```
pip install cryptography    # p5
pip install psutil          # p7
```

## Practicals

| Folder | Practical | File | Run |
|---|---|---|---|
| `p1_scaling` | 1 - horizontal vs vertical scaling (threads = one bigger machine, processes = more machines) | `scale.py` | `python scale.py` |
| `p2_elastic` | 2 - elasticity: workers added when load grows, leave when idle | `elastic.py` | `python elastic.py` |
| `p3_vmsched` | 3 - VM scheduling simulation with threads (libvirt not needed) | `vmsched.py` | `python vmsched.py` |
| `p5_crypto` | 5 - AES-256 and RSA-2048 encrypt / decrypt | `aes_rsa.py` | `pip install cryptography`, then `python aes_rsa.py` |
| `p6_balance` | 6 - load balancing: round-robin vs least-connections | `balance.py` | `python balance.py` |
| `p7_monitor` | 7 - resource monitoring with psutil (CPU, memory, disk, alerts) | `monitor.py` | `pip install psutil`, then `python monitor.py` |
| `p10_failover` | 10 - failover from primary to backup | `failover.py` | `python failover.py` |
| `p11_replica` | 11 - data replication to 3 nodes, checksum check, corruption and repair | `replica.py` | `python replica.py` (creates a `replica_nodes` folder where you run it) |
| `p12_docker` | 12 - deploy and scale containers | `docker_run.py` | **real Docker**, Docker Desktop must be running: `python docker_run.py` |
| | | `docker_sim.py` | **stand-in, no Docker needed** (each "container" is a separate process): `python docker_sim.py` |
| `p13_sla` | 13 - SLA monitoring: response time of URLs against a limit | `sla.py` | `python sla.py` (needs internet) |

## Not included (no program to write)

- Practical 4 - launch an EC2 instance (AWS console work)
- Practical 8 - S3 buckets and versioning (AWS console work)
- Practical 9 - application load balancer and website on the cloud (cloud platform work)
- Practicals 14, 15 - "Practice Assignment", no task given in the practical list

## What was tested

Every program was run for real, and again from a fresh copy, except `docker_run.py`: no Docker engine
was available while writing it, so it was only checked against a fake `docker` command (the logic and
the commands it sends), not against real containers. `docker_sim.py` is the stand-in that runs anywhere.
