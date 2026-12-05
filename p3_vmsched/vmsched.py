# python vmsched.py
#
# VM scheduling: 3 VMs (threads) are created, tasks are handed out round-robin, and the VMs run at the same time.
import threading, time

def vm(name, tasks):
    print(f"{name} started")
    for t in tasks:
        print(f"{name} running task {t}")
        time.sleep(0.3)                              # pretend work
    print(f"{name} stopped")

tasks = range(1, 9)                                  # tasks 1..8
vms = [threading.Thread(target=vm, args=(f"VM-{i}", tasks[i - 1::3])) for i in (1, 2, 3)]   # every 3rd task per VM
for v in vms:
    v.start()
for v in vms:
    v.join()
print("all VMs finished")
