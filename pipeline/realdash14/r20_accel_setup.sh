#!/bin/sh
# R20 latency fix: the compiled batch-search transfer kernel (realdash14/fcabr_accel.py) needs numba (pinned). Idempotent; prints "R20 accel OK".
#   sh pipeline/realdash14/r20_accel_setup.sh
set -e
cd "$(dirname "$0")/../.."
python3 -c "import numba, sys; sys.exit(0 if numba.__version__ == '0.61.2' else 1)" 2>/dev/null || pip install -q --root-user-action=ignore "numba==0.61.2" "llvmlite==0.44.0"
cd abr_v2 && PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14 python3 ../realdash14/tests/test_fcabr_accel.py | tail -1
echo "R20 accel OK"
