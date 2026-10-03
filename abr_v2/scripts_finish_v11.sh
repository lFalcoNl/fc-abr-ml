#!/bin/bash
# v11: select on validation by V11_SELECTION_RULE.md, commit, then score held-out once.
set -u
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"; export PYTHONPATH=src ABR_REAL_SPLIT=expanded_norway
LOG=artifacts/v11_finish.log; : > "$LOG"
say() { echo "[v11 $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }
say "waiting for three v11 seeds and both baselines"
until [ "$(grep -l '\[v7\] saved' artifacts/v11/seed*_train.log 2>/dev/null | wc -l | tr -d ' ')" -eq 3 ] \
   && grep -q "\[pensieve\] SELECTED" artifacts/v11_baselines/pensieve.log 2>/dev/null \
   && grep -q "\[comyco\] SELECTED" artifacts/v11_baselines/comyco.log 2>/dev/null; do
  grep -q "^DEAD" artifacts/v7_alerts.txt 2>/dev/null && { say "ABORT: a job died; see artifacts/v7_alerts.txt"; exit 1; }
  sleep 60
done
say "all training finished; scoring validation"
$PY scripts_val_score_v11.py artifacts/v11_val_seeds.json artifacts/v11/seed7/model.pt \
  artifacts/v11/seed42/model.pt artifacts/v11/seed123/model.pt >> "$LOG" 2>&1 || { say "ABORT: validation scoring failed"; exit 1; }
$PY - <<'PYC' | tee -a "$LOG"
import json
pri = json.load(open("artifacts/v11_val_priors.json"))["checkpoints"]
sd = json.load(open("artifacts/v11_val_seeds.json"))["checkpoints"]
q = {k.split("/")[2]: v["val_qoe"] for k, v in sd.items()}
bar = max(pri["artifacts/v8/model.pt"]["val_qoe"], pri["artifacts/v10_final/model.pt"]["val_qoe"])
best = max(q, key=q.get)
meta = {s: json.load(open(f"artifacts/v11/{s}/train_meta.json")) for s in q}
rec = {"rule": "V11_SELECTION_RULE.md", "split": "expanded_norway",
       "priors_val_qoe": {k: v["val_qoe"] for k, v in pri.items()}, "adoption_bar": bar,
       "seed_val_qoe": q, "seed_detail": sd,
       "selected_round": {s: meta[s]["selected_round"] for s in q},
       "knobs": {s: {k: meta[s][k] for k in ("max_up", "delta", "resid_window", "stall_veto_threshold")} for s in q},
       "best_seed": best, "best_val_qoe": q[best], "adopted": q[best] > bar + 0.01}
json.dump(rec, open("artifacts/v11_selection.json", "w"), indent=2)
print("SELECTION", json.dumps({k: rec[k] for k in ("seed_val_qoe", "adoption_bar", "best_seed", "adopted", "selected_round")}))
PYC
mkdir -p evidence/v11 && cp artifacts/v11_selection.json evidence/v11/selection.json
cp artifacts/v11_baselines/pensieve_meta.json artifacts/v11_baselines/comyco_meta.json evidence/v11/
for s in 7 42 123; do cp artifacts/v11/seed$s/train_meta.json evidence/v11/seed${s}_train_meta.json; done
( cd .. && { [ -f .git/index.lock ] && ! pgrep -x git >/dev/null && rm -f .git/index.lock; true; } \
  && git add abr_v2/evidence/v11 \
  && git commit -q -m "v11: seed and adoption decided on validation, recorded before any held-out scoring

By V11_SELECTION_RULE.md. This commit precedes every held-out number for v11 and for the
baselines retrained on the expanded Norway split.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" ) >> "$LOG" 2>&1 \
  && say "selection committed BEFORE any held-out scoring" || { say "ABORT: selection not committed"; exit 1; }
S=$($PY -c "import json; print(json.load(open('artifacts/v11_selection.json'))['best_seed'])")
mkdir -p artifacts/v11_final
cp artifacts/v11/$S/model.pt artifacts/v11/$S/train_meta.json artifacts/v11_final/
cp artifacts/v11_baselines/pensieve.pt artifacts/v11_baselines/comyco.pt artifacts/v11_final/
$PY -m abr.cli --artifacts artifacts/v11_final export > artifacts/v11_final/export.log 2>&1 \
  && grep -q "parity OK" artifacts/v11_final/export.log && say "export parity OK" || { say "ABORT: export parity failed"; exit 1; }
$PY scripts_report_both.py artifacts/v11_final > artifacts/v11_final/report_faithful.txt 2>&1 && say "faithful report written"
ABR_LEGACY_STARTUP_BLIND=1 REPORT_NAME=report_both_legacy.json $PY scripts_report_both.py artifacts/v11_final \
  > artifacts/v11_final/report_legacy.txt 2>&1 && say "legacy report written"
$PY scripts_stall_reliability.py artifacts/v11_final > artifacts/v11_final/stall_reliability.txt 2>&1 && say "stall-head reliability written"
$PY scripts_verdict.py artifacts/v11_final > artifacts/v11_final/verdict.txt 2>&1 && say "verdict written"
say "done"
