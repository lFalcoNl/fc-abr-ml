#!/usr/bin/env bash
# Fast, non-interactive verification of the freshly deployed v6 model.
# Runs held-out inference gate check + frontend contract + QoE sanity.
# Prints a clear PASS/FAIL banner so we can gate the long Docker benchmark.
set -uo pipefail
cd "$(dirname "$0")/.."

echo "=================================================="
echo " V6 MODEL VERIFICATION  ($(date '+%Y-%m-%d %H:%M:%S'))"
echo "=================================================="

echo; echo "----- [1/3] held-out ONNX inference gates -----"
.venv-ml/bin/python3 ml/tests/test_model_inference.py
infer_rc=$?

echo; echo "----- [2/3] frontend model contract -----"
node scripts/validate_frontend_model_contract.js frontend/public/models/v1
contract_rc=$?

echo; echo "----- [3/3] QoE sanity (Python<->JS, monotonicity) -----"
node scripts/validate_qoe_sanity.js
qoe_rc=$?

echo; echo "=================================================="
echo " VERIFICATION SUMMARY"
echo "   inference gates : $([ $infer_rc -eq 0 ] && echo PASS || echo FAIL) (rc=$infer_rc)"
echo "   model contract  : $([ $contract_rc -eq 0 ] && echo PASS || echo FAIL) (rc=$contract_rc)"
echo "   qoe sanity      : $([ $qoe_rc -eq 0 ] && echo PASS || echo FAIL) (rc=$qoe_rc)"
echo "=================================================="
if [ $infer_rc -eq 0 ] && [ $contract_rc -eq 0 ] && [ $qoe_rc -eq 0 ]; then
  echo "ALL VERIFICATION PASSED — safe to run the Docker benchmark."
  exit 0
else
  echo "VERIFICATION HAD FAILURES — inspect above before benchmarking."
  exit 1
fi
