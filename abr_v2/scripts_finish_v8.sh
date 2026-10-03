#!/bin/bash
# Held-out verdict for v7 (H=10, H=15) and v8. Choices are made on VALIDATION by the two
# pre-registered rules and committed BEFORE any held-out number exists; then every candidate is
# scored and every score is kept.
set -u
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"; export PYTHONPATH=src
LOG=artifacts/v8_finish.log; : > "$LOG"
say() { echo "[finish $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }

say "waiting for v8 and the Pensieve retrain"
until grep -q "\[v7\] saved" artifacts/v8_train.log 2>/dev/null && grep -q "\[pensieve\] SELECTED" artifacts/v7_baselines/pensieve.log 2>/dev/null; do
  grep -q "^DEAD" artifacts/v7_alerts.txt 2>/dev/null && { say "ABORT: a job died; see artifacts/v7_alerts.txt"; exit 1; }
  sleep 60
done
say "all training finished"

# 1. both choices, on validation only
$PY - <<'PYC' | tee -a "$LOG"
import json
m = {k: json.load(open(f"artifacts/{k}/train_meta.json")) for k in ("v7_h10", "v7_h15", "v8")}
q = {k: m[k]["best_val_qoe"] for k in m}
h = "v7_h10" if q["v7_h10"] >= q["v7_h15"] - 0.01 else "v7_h15"          # v7 rule
cand = "v8" if q["v8"] > q[h] + 0.01 else h                                  # v8 rule: ties to v7
rec = {"metric": "faithful validation QoE at mu = 16 (startup priced)",
       "rules": ["V7_SELECTION_RULE.md (amended)", "V8_SELECTION_RULE.md"],
       "val_qoe": q, "selected_round": {k: m[k]["selected_round"] for k in m},
       "v7_horizon_choice": h, "deployment_candidate": cand}
json.dump(rec, open("artifacts/v8_selection.json", "w"), indent=2)
print("SELECTION", json.dumps(rec))
PYC
mkdir -p evidence/v8 && cp artifacts/v8_selection.json evidence/v8/selection.json
( cd .. && { [ -f .git/index.lock ] && ! pgrep -x git >/dev/null && rm -f .git/index.lock; true; } \
  && git add abr_v2/evidence/v8/selection.json \
  && git commit -q -m "v7/v8: candidate chosen on validation, recorded before any held-out scoring

Chosen by the pre-registered V7 (amended) and V8 rules on faithful validation QoE. This commit
precedes every held-out number for v7 and v8.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" ) >> "$LOG" 2>&1 \
  && say "selection committed to git BEFORE any held-out scoring" \
  || { say "ABORT: could not commit the selection; refusing to score held-out"; exit 1; }

# 2. the retrained baselines go beside every candidate, then 3. export and score each
score() {
  local ART=artifacts/$1
  cp artifacts/v7_baselines/pensieve.pt artifacts/v7_baselines/comyco.pt $ART/
  $PY -m abr.cli --artifacts $ART export > $ART/export.log 2>&1 \
    && grep -q "parity OK" $ART/export.log || { echo "[$1] export or parity FAILED" >> "$LOG"; return 1; }
  $PY scripts_report_both.py $ART > $ART/report_faithful.txt 2>&1 || echo "[$1] faithful report FAILED" >> "$LOG"
  ABR_LEGACY_STARTUP_BLIND=1 REPORT_NAME=report_both_legacy.json $PY scripts_report_both.py $ART \
    > $ART/report_legacy.txt 2>&1 || echo "[$1] legacy report FAILED" >> "$LOG"
  echo "[$1] scored $(date +%H:%M:%S)" >> "$LOG"
}
for k in v8 v7_h10 v7_h15; do score $k & done
wait
say "done"
