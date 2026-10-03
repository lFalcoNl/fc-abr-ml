#!/bin/bash
# After v7 and both baseline retrains finish: choose H on VALIDATION (pre-committed rule),
# record the choice, THEN score both variants on held-out, faithful and legacy metric.
set -u
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"; export PYTHONPATH=src
LOG=artifacts/v7_finish.log; : > "$LOG"
say() { echo "[finish-v7 $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }

say "waiting for all four jobs"
while true; do
  n=0
  grep -q "\[v7\] saved" artifacts/v7_h10_train.log 2>/dev/null && n=$((n+1))
  grep -q "\[v7\] saved" artifacts/v7_h15_train.log 2>/dev/null && n=$((n+1))
  grep -q "\[pensieve\] SELECTED" artifacts/v7_baselines/pensieve.log 2>/dev/null && n=$((n+1))
  grep -q "\[comyco\] SELECTED" artifacts/v7_baselines/comyco.log 2>/dev/null && n=$((n+1))
  [ $n -eq 4 ] && break
  grep -q "^DEAD" artifacts/v7_alerts.txt 2>/dev/null && { say "ABORT: a job died; see artifacts/v7_alerts.txt"; exit 1; }
  sleep 120
done
say "all four finished"

# 1. the choice, on validation only, BEFORE any held-out number exists
$PY - <<'PYC' | tee -a "$LOG"
import json
m = {h: json.load(open(f"artifacts/v7_h{h}/train_meta.json")) for h in (10, 15)}
q = {h: m[h]["best_val_qoe"] for h in m}
pick = 10 if q[10] >= q[15] - 0.01 else 15          # ties within 0.01 to the shorter horizon
rec = {"rule": "V7_SELECTION_RULE.md (amended)", "metric": "faithful validation QoE",
       "val_qoe": q, "selected_round": {h: m[h]["selected_round"] for h in m}, "chosen_H": pick}
json.dump(rec, open("artifacts/v7_selection.json", "w"), indent=2)
print("SELECTION", json.dumps(rec))
PYC
mkdir -p evidence/v7 && cp artifacts/v7_selection.json evidence/v7/selection.json
# commit the choice BEFORE any held-out number exists, so git history proves the order
( cd .. && { [ -f .git/index.lock ] && ! pgrep -x git >/dev/null && rm -f .git/index.lock; true; } \
  && git add abr_v2/evidence/v7/selection.json \
  && git commit -q -m "v7: horizon chosen on validation, recorded before any held-out scoring

Selected by the amended V7_SELECTION_RULE.md on faithful validation QoE. This commit precedes
every held-out number for v7, which is the point of making it.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" ) >> "$LOG" 2>&1 \
  && say "selection committed to git before any held-out scoring" \
  || { say "ABORT: could not commit the selection; not scoring held-out without it"; exit 1; }

# 2. the retrained, faithful-objective baselines go beside both candidates
for h in 10 15; do
  cp artifacts/v7_baselines/pensieve.pt artifacts/v7_baselines/comyco.pt artifacts/v7_h$h/
done
say "retrained baselines copied into both run directories"

# 3. held-out scoring of BOTH variants, both metrics; the chosen one is v7
for h in 10 15; do
  ART=artifacts/v7_h$h
  $PY -m abr.cli --artifacts $ART export >> "$LOG" 2>&1 || say "export FAILED H=$h"
  $PY scripts_report_both.py $ART >> "$LOG" 2>&1 && say "H=$h faithful report written"
  ABR_LEGACY_STARTUP_BLIND=1 REPORT_NAME=report_both_legacy.json $PY scripts_report_both.py $ART >> "$LOG" 2>&1 \
    && say "H=$h legacy report written"
  $PY scripts_per_episode.py $ART >> "$LOG" 2>&1 && say "H=$h per-episode written"
done
say "done"
