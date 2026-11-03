#!/bin/sh
# Simulator-only setup for R14 development runner sessions (no browser, no mahimahi): the pinned Python packages of
# rp9_machine_setup.sh lines 26-27, nothing else. Idempotent. Prints "R14 dev runner setup OK" at the end.
set -e
cd "$(dirname "$0")/../.."
[ -e /home/user/fc-abr ] || ln -s "$(pwd)" /home/user/fc-abr     # the r14 scripts read code and models from /home/user/fc-abr
pip install -q torch==2.14.1 numpy==2.5.3 scipy==1.18.1 pandas==3.0.5 pyyaml pytest
pip install -q "git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a"   # 1.11.0, not on PyPI
python3 -c "import torch, numpy, scipy, itu_p1203; print('torch', torch.__version__)"
pip cache purge > /dev/null 2>&1 || true
echo "R14 dev runner setup OK"
