# python docker_run.py
# python docker_run.py 5
#
# Container scaling with the REAL Docker CLI via subprocess: deploy N containers, list them, scale down. Docker Desktop must be running.
import subprocess, sys

N = max(1, int(sys.argv[1])) if len(sys.argv) > 1 else 3
NAMES = [f"cc_instance_{i}" for i in range(1, N + 1)]

def docker(*args, check=True):
    return subprocess.run(["docker", *args], capture_output=True, text=True, check=check).stdout.rstrip()

try:
    for name in NAMES:
        docker("rm", "-f", name, check=False)                       # remove leftovers of an earlier run
    for name in NAMES:                                              # scale out
        docker("run", "-d", "--name", name, "alpine", "sleep", "60")
        print("deployed", name)
    print("running:")
    print(docker("ps", "--filter", "name=cc_instance", "--format", "  {{.Names}} - {{.Status}}"))
    for name in NAMES:                                              # scale in
        docker("rm", "-f", name)
        print("removed", name)
except (subprocess.CalledProcessError, FileNotFoundError) as e:
    detail = str(getattr(e, "stderr", "") or e).strip().splitlines()[0]
    sys.exit(f"Docker problem - is Docker Desktop running?  ({detail})")
