# python vmsched.py
# python vmsched.py 3 8
#
# VM scheduling: a scheduler creates VMs (threads), gives them tasks round-robin, and the VMs run concurrently.
import sys, threading, time

N_VMS = max(1, int(sys.argv[1])) if len(sys.argv) > 1 else 3      # number of VMs
N_TASKS = max(0, int(sys.argv[2])) if len(sys.argv) > 2 else 8    # number of tasks

class VM(threading.Thread):                    # one VM = one thread with its own task list
    def __init__(self, name):
        super().__init__(name=name)
        self.tasks, self.state = [], "created"

    def run(self):
        self.state = "running"
        for t in self.tasks:
            print(f"{self.name}: running task {t}")
            time.sleep(0.3)                    # pretend work
        self.state = "stopped"
        print(f"{self.name}: stopped")

vms = [VM(f"VM-{i + 1}") for i in range(N_VMS)]            # create
for t in range(1, N_TASKS + 1):
    vms[(t - 1) % N_VMS].tasks.append(t)                   # schedule round-robin
for vm in vms:
    vm.start()                                             # start
for vm in vms:
    vm.join()                                              # wait for all
print("summary:", ", ".join(f"{vm.name} {vm.state} ({len(vm.tasks)} tasks)" for vm in vms))
