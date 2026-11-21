#!/bin/bash
# Run all FEASIBLE (fast, offline) tests for the ABR ML system.
# Does NOT run the browser benchmark (that is the long local test).
cd "$(dirname "$0")/.."
PY=.venv-ml/bin/python3
fail=0

echo "================ 1. QoE sanity (JS) ================"
node scripts/validate_qoe_sanity.js || fail=1

echo "================ 2. Per-step QoE Python==JS alignment ================"
$PY - <<'EOF'
import os, subprocess, json
os.chdir('ml'); from shared.qoe import compute_qoe; os.chdir('..')
cases=[(7435,7435,8000,8,50,0),(3937,3937,4000,8,50,0),(707,707,1000,8,50,0),(7435,7435,8000,0,50,2.0)]
py=[round(compute_qoe(*c),2) for c in cases]
js=json.loads(subprocess.check_output(['node','-e','''
const q=require("./backend/experiments/qoe");
const c=[[7435,7435,8000,8,50,0],[3937,3937,4000,8,50,0],[707,707,1000,8,50,0],[7435,7435,8000,0,50,2.0]];
console.log(JSON.stringify(c.map(([b,p,t,bu,r,s])=>Number(q.computeQoE({bitrate:b,prevBitrate:p,throughput:t,buffer:bu,rtt:r,stallTime:s}).toFixed(2)))));
''']))
print("py:",py,"js:",js,"MATCH:",py==js)
import sys; sys.exit(0 if py==js else 1)
EOF
[ $? -ne 0 ] && fail=1

echo "================ 3. Decision-logic scenario tests ================"
$PY ml/tests/test_scenarios.py || fail=1

echo "================ 4. Retrospective labeler distribution ================"
$PY ml/retrospective_labeler.py | tail -8

echo "================ 5. Trained-model held-out inference ================"
$PY ml/tests/test_model_inference.py || fail=1

echo "================ 6. Frontend model contract ================"
node scripts/validate_frontend_model_contract.js || fail=1

echo ""
if [ $fail -eq 0 ]; then echo "ALL FEASIBLE TESTS PASSED"; else echo "SOME TESTS FAILED (see above)"; fi
exit $fail
