#!/bin/bash
# R16 runner setup: pinned worktrees + the dev box's Python package versions. Idempotent. Ends with "SETUP16_OK" or "SETUP16_FAIL <step>".
#   bash pipeline/r14/w3/r16/setup16.sh > /tmp/setup16.log 2>&1
set -uo pipefail
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd); cd "$ROOT"
git fetch -q origin c505f86f 87099187 ba7aae4c 2>/dev/null || git fetch -q origin || { echo "SETUP16_FAIL fetch"; exit 1; }
[ -d /home/user/fc-abr ] || git worktree add -q --detach /home/user/fc-abr c505f86f || { echo "SETUP16_FAIL worktree main"; exit 1; }
[ -d /home/user/fc-abr-fable ] || git worktree add -q --detach /home/user/fc-abr-fable 87099187 || { echo "SETUP16_FAIL worktree fable"; exit 1; }
[ -d /home/user/fc-abr-w6 ] || git worktree add -q --detach /home/user/fc-abr-w6 ba7aae4c || { echo "SETUP16_FAIL worktree fcabr"; exit 1; }
df -h / | tail -1
python3 --version
if ! python3 -c "import torch, numpy, scipy, pandas, yaml" 2>/dev/null; then
  pip install --no-cache-dir --progress-bar off torch==2.15.0+cpu --index-url https://download.pytorch.org/whl/cpu || { echo "SETUP16_FAIL pip torch cpu"; exit 1; }   # CPU wheel (owner 12:49Z); identity checked by data (identity50.sh)
  pip install --no-cache-dir --progress-bar off numpy==2.5.3 scipy==1.18.1 pandas==3.0.5 pyyaml || { echo "SETUP16_FAIL pip core"; exit 1; }
fi
if ! python3 -c "import itu_p1203" 2>/dev/null; then
  pip install --progress-bar off "git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a" || { echo "SETUP16_FAIL pip itu"; exit 1; }
fi
pip cache purge > /dev/null 2>&1 || true
python3 -c "import torch, numpy, scipy, itu_p1203; print('versions', torch.__version__, numpy.__version__, scipy.__version__)" || { echo "SETUP16_FAIL import"; exit 1; }
df -h / | tail -1
echo SETUP16_OK
