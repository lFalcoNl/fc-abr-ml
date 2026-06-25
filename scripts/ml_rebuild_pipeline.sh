#!/usr/bin/env bash
# Full local (terminal) rebuild-training pipeline for the 8-rung (144p-4K) model:
#   synthetic train-seed traces + 70 real training traces (disjoint from the 10 held-out)
#   -> teacher simulation -> dataset build -> CPU train (6 threads).
# Held-out eval (the 10 real-world traces) runs separately in Docker afterward.
set -Euo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
PY="$ROOT/ml/.venv/bin/python"
GEN=backend/experiments/traces/generated
TRAIN_SEEDS=2,11,13,17,23
export TRACE_SEEDS="$TRAIN_SEEDS"
export TRAIN_DEVICE=cpu TORCH_NUM_THREADS=6 OMP_NUM_THREADS=6 MKL_NUM_THREADS=6
export EPOCHS=70 MINIBATCH=1024 PATIENCE=12 PPO_UPDATES=2
log(){ printf '\n[%s] === %s ===\n' "$(date '+%H:%M:%S')" "$*"; }

log "STAGE 1/6: generate + validate synthetic train traces (seeds $TRAIN_SEEDS)"
bash scripts/run_local_ml_pipeline.sh traces

log "STAGE 2/6: inject 70 real training traces into $GEN (seed 901, disjoint from held-out)"
"$PY" - <<'PYEOF'
import json, glob, os, re
gen = "backend/experiments/traces/generated"
src = glob.glob("backend/experiments/traces/real/_archive_unused/*.json")
n = 0
for f in src:
    try:
        j = json.load(open(f))
    except Exception:
        continue
    base = re.sub(r'[^a-z0-9]+', '_', os.path.basename(f)[:-5].lower())
    name = ("real_" + base)[:48].rstrip('_')
    j['type'] = name
    m = j.setdefault('metadata', {}); m['profile'] = name; m['seed'] = 901; m['real_training'] = True
    j['seed'] = 901
    d = os.path.join(gen, name); os.makedirs(d, exist_ok=True)
    json.dump(j, open(os.path.join(d, f"{name}_seed901.json"), "w"))
    n += 1
print(f"injected {n} real training traces as profiles (seed 901)")
PYEOF

log "STAGE 3/6: teacher-gen on SYNTHETIC profiles x train seeds (clean start)"
SYN=$(ls -d $GEN/*/ 2>/dev/null | xargs -n1 basename | grep -v '^real_' | paste -sd, -)
echo "  synthetic profiles: $SYN"
"$PY" ml/generate_teacher_trajectories.py --traces-root "$GEN" --output-dir backend/teacher_results \
  --profiles "$SYN" --seeds "$TRAIN_SEEDS" --clean

log "STAGE 4/6: teacher-gen on REAL training profiles x seed 901 (append)"
REAL=$(ls -d $GEN/real_*/ 2>/dev/null | xargs -n1 basename | paste -sd, -)
if [ -n "$REAL" ]; then
  "$PY" ml/generate_teacher_trajectories.py --traces-root "$GEN" --output-dir backend/teacher_results \
    --profiles "$REAL" --seeds 901 || echo "  WARN: real teacher-gen failed; continuing with synthetic teachers only"
fi
echo "  teacher files now: $(ls backend/teacher_results/teacher_*.json 2>/dev/null | wc -l | tr -d ' ')"

log "STAGE 5/6: build dataset (abr_dataset.npz, 8-rung action space, corrected features)"
bash scripts/run_local_ml_pipeline.sh dataset

log "STAGE 6/6: train (cpu, 6 threads, epochs=$EPOCHS patience=$PATIENCE)"
bash scripts/run_local_ml_pipeline.sh train

log "PIPELINE DONE — model trained. Next: freeze + held-out eval."
