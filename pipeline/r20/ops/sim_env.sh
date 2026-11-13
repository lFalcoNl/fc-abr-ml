#!/bin/sh
# R20 simulator shard environment: a venv on top of the system packages (torch etc. from runner_setup.sh / fcabr_setup.sh) whose site-packages
# carries a .pth with the kit source paths, so that `python3 -I` (isolated: no PYTHONPATH, no user site) still imports abr, the pipeline modules
# and the vendored P.1203. The system Python is not changed. Idempotent.
#   sh pipeline/r20/ops/sim_env.sh            -> prints the interpreter to use: /home/user/r20venv/bin/python3
set -e
R=$(cd "$(dirname "$0")/../../.." && pwd)
V=${R20_VENV:-/home/user/r20venv}
[ -x "$V/bin/python3" ] || python3 -m venv --system-site-packages "$V"
SP=$("$V/bin/python3" -c "import sysconfig; print(sysconfig.get_paths()['purelib'])")
printf '%s\n' "$R/abr_v2/src" "$R/pipeline" "$R/pipeline/r14" "$R/third_party/itu_p1203" > "$SP/fcabr_r20_kit.pth"
"$V/bin/python3" -I -c "import abr, torch; print('R20 sim env OK', torch.__version__)" >&2
echo "$V/bin/python3"
