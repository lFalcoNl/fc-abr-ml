#!/bin/bash
# Cross-fitted forecaster training (scripts_real10_v4_xfit.py), fold A then fold B, detached.
cd "$(dirname "$0")"
PY=../.venv-ml/bin/python
: > real10_xfit.log
for f in A2 B2; do
  echo "=== train $f $(date '+%F %T')" >> real10_xfit.log
  OMP_NUM_THREADS=1 PYTHONPATH=src $PY scripts_real10_v4_xfit.py train $f >> real10_xfit.log 2>&1
  echo "=== exit $? $(date '+%F %T')" >> real10_xfit.log
done
echo "XFIT DONE $(date '+%F %T')" >> real10_xfit.log
