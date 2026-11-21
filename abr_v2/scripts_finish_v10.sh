#!/bin/bash
# v10: select on validation by V10_SELECTION_RULE.md, commit, then score held-out once.
set -u
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"; export PYTHONPATH=src
LOG=artifacts/v10_finish.log; : > "$LOG"
say() { echo "[v10 $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }
until [ "$(grep -l 'saved: best update' artifacts/v10/seed*.log 2>/dev/null | wc -l | tr -d ' ')" -eq 3 ]; do
  grep -q "^DEAD" artifacts/v7_alerts.txt 2>/dev/null && { say "ABORT: a seed died"; exit 1; }
  sleep 60
done
$PY - <<'PYC' | tee -a "$LOG"
import json, sys
sys.path.insert(0, "src")
from abr.model.persistence import load_meta
V8 = 4.068
q = {s: load_meta(f"artifacts/v10/seed{s}.pt")["best_val_qoe"] for s in (7, 42, 123)}
best = max(q, key=q.get)
adopt = q[best] > V8 + 0.01
rec = {"rule": "V10_SELECTION_RULE.md", "v8_val_qoe": V8, "seed_val_qoe": q, "best_seed": best,
       "best_val_qoe": q[best], "adopted": adopt}
json.dump(rec, open("artifacts/v10_selection.json", "w"), indent=2)
print("SELECTION", json.dumps(rec))
PYC
mkdir -p evidence/v10 && cp artifacts/v10_selection.json evidence/v10/selection.json
( cd .. && { [ -f .git/index.lock ] && ! pgrep -x git >/dev/null && rm -f .git/index.lock; true; } \
  && git add abr_v2/evidence/v10/selection.json \
  && git commit -q -m "v10: seed and adoption decided on validation, recorded before any held-out scoring

By V10_SELECTION_RULE.md. This commit precedes every held-out number for v10.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" ) >> "$LOG" 2>&1 \
  && say "selection committed BEFORE any held-out scoring" || { say "ABORT: selection not committed"; exit 1; }
if ! grep -q '"adopted": true' artifacts/v10_selection.json; then
  say "v10 NOT adopted by the rule; nothing scored on held-out; v8 stands"; say "done"; exit 0
fi
S=$($PY -c "import json; print(json.load(open('artifacts/v10_selection.json'))['best_seed'])")
mkdir -p artifacts/v10_final
cp artifacts/v10/seed$S.pt artifacts/v10_final/model.pt
cp artifacts/v7_baselines/pensieve.pt artifacts/v7_baselines/comyco.pt artifacts/v10_final/
$PY -m abr.cli --artifacts artifacts/v10_final export > artifacts/v10_final/export.log 2>&1 \
  && grep -q "parity OK" artifacts/v10_final/export.log && say "export parity OK" || { say "ABORT: export parity failed"; exit 1; }
$PY scripts_report_both.py artifacts/v10_final > artifacts/v10_final/report_faithful.txt 2>&1 && say "faithful report written"
ABR_LEGACY_STARTUP_BLIND=1 REPORT_NAME=report_both_legacy.json $PY scripts_report_both.py artifacts/v10_final \
  > artifacts/v10_final/report_legacy.txt 2>&1 && say "legacy report written"
for a in v10_final v8; do $PY scripts_stall_reliability.py artifacts/$a > artifacts/$a/stall_reliability.txt 2>&1 && say "$a stall-head reliability written"; done
say "done"
