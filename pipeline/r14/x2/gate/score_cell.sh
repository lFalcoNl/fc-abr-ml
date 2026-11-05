#!/bin/bash
# score one GATE cell: rescore its rows, assemble with W3's comparator rows, score_gate14 (stand-in, B=1000), summary line
set -e
C=$1
cd "$(dirname "$0")/../../w3/cand15"
python3 -I rescore_main_keys.py runs/x2gate x2g_$C > /dev/null
python3 -I rescore_v4.py runs/x2gate 0/1 x2g_$C > /dev/null
python3 -I ../../x2/gate/assemble.py x2g_$C "x2gate/x2g_$C.s*of4.jsonl"
cd ../gate14 && python3 -I score_gate14.py --cand x2g_$C --standin --b 1000 | tail -1
python3 - <<PY
import json
d=json.load(open("results_standin/x2g_$C/gate.json"))
z=d["primary_z"]; print("gate_holds",d["gate_holds"],"min z %.2f"%d["primary_min_z"], "primary passed",d["primary_passed"])
print("secondary violations:", d["w3_secondary_losses_informational"])
PY
grep "ssim_db_abs_change (lower" results_standin/x2g_$C/GATE.md
