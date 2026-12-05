# python docker_run.py
#
# Container scaling with the REAL Docker CLI: deploy 3 containers, list them, remove them. Docker Desktop must be running.
import subprocess

def docker(*args):
    return subprocess.run(["docker", *args], capture_output=True, text=True, check=True).stdout.strip()

names = [f"cc_instance_{i}" for i in (1, 2, 3)]
subprocess.run(["docker", "rm", "-f", *names], capture_output=True)       # clean up leftovers of an earlier run

for n in names:                                                           # scale out
    docker("run", "-d", "--name", n, "alpine", "sleep", "60")
    print("deployed", n)
print(docker("ps", "--filter", "name=cc_instance", "--format", "{{.Names}} - {{.Status}}"))
for n in names:                                                           # scale in
    docker("rm", "-f", n)
    print("removed", n)
