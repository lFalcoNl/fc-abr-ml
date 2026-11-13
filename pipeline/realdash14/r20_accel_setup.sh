#!/bin/sh
# R20 latency fix: the compiled batch-search transfer kernel (realdash14/fcabr_accel.py) needs numba. Installs the declared environment explicitly
# (numba 0.68.1 + llvmlite 0.50.0 on numpy 2.5.3, the runner_setup.sh / R19 numpy pin, which numba 0.68.1 supports), then checks the kernel bit for
# bit against the original. Idempotent. Prints "R20 accel OK", or "R20 accel FAILED ..." and exits 1.
#   sh pipeline/realdash14/r20_accel_setup.sh
cd "$(dirname "$0")/../.." || exit 1
python3 -c "import numpy, numba, sys; sys.exit(0 if (numpy.__version__, numba.__version__) == ('2.5.3', '0.68.1') else 1)" 2>/dev/null \
  || pip install -q --root-user-action=ignore "numpy==2.5.3" "numba==0.68.1" "llvmlite==0.50.0" || { echo "R20 accel FAILED pip install"; exit 1; }
python3 -c "import numpy, numba, sys; sys.exit(0 if (numpy.__version__, numba.__version__) == ('2.5.3', '0.68.1') else 1)" || { echo "R20 accel FAILED versions (need numpy 2.5.3, numba 0.68.1)"; exit 1; }
OUT=$(cd abr_v2 && PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14 python3 ../realdash14/tests/test_fcabr_accel.py 2>&1)
echo "$OUT" | grep -q "FCABR_ACCEL_IDENTITY_OK" || { echo "R20 accel FAILED identity test: $(echo "$OUT" | tail -2 | tr '\n' ' ')"; exit 1; }
echo "$OUT" | tail -1
echo "R20 accel OK"
