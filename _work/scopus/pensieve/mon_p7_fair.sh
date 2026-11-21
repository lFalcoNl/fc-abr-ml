#!/bin/zsh
# FAIR P7 control: retrain a mu=16 Pensieve with the EXACT recipe that produced
# the mu=4.3 baseline actor.pt (from pensieve_model_card.json), differing ONLY in
# MU_REBUF=16. Best-of-3 over torch seeds {0,1,2}, matching the baseline's
# best-of-3 selection, so the classic gets its strongest fair shot. Then run the
# final gate and the FC-ABR control at MU_REBUF=16.
set -u
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/pensieve
PY=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/.venv-ml/bin/python3
MARK=P7_FAIR_DONE.marker
rm -f "$MARK"
echo "[fair] start $(date)" > "$MARK"

# Exact baseline recipe (pensieve_model_card.json), MU_REBUF=16, threads=2 so the
# three runs share the 6-core box (LSTM CPU train pulls ~2.2 cores each).
run_seed () {
  local S=$1
  MU_REBUF=16 TORCH_NUM_THREADS=2 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 \
  "$PY" train.py \
    --updates 5000 --n-envs 16 --gamma 0.99 \
    --lr-actor 3e-4 --lr-critic 1e-3 \
    --beta-start 0.5 --beta-end 0.02 \
    --reward-scale 10.0 --norm-adv --clip 10 --threads 2 \
    --seed "$S" --train-seeds 7,42,123 --gate-seeds 999 \
    --out "actor_mu16_s${S}.pt" --log "train_mu16_s${S}.csv" \
    > "train_mu16_s${S}.log" 2>&1
  echo "[fair] seed $S exit=$? $(date)" >> "$MARK"
}

run_seed 0 &
P0=$!
run_seed 1 &
P1=$!
run_seed 2 &
P2=$!
wait $P0 $P1 $P2
echo "[fair] all three trainings done $(date)" >> "$MARK"

# Best-of-3 by gate agent_reward_per_chunk (matches baseline selection rule).
BEST=$("$PY" - <<'PYEOF'
import json, os
best_s, best_r = None, -1e9
for s in (0, 1, 2):
    g = f"actor_mu16_s{s}_gate.json"
    if not os.path.exists(g):
        continue
    d = json.load(open(g))
    r = d.get("agent_reward_per_chunk", -1e9)
    if r > best_r:
        best_r, best_s = r, s
print(best_s if best_s is not None else "")
PYEOF
)
echo "[fair] best-of-3 seed = ${BEST}" >> "$MARK"
if [ -z "$BEST" ]; then
  echo "[fair] ERROR no gate json found; aborting" >> "$MARK"
  exit 1
fi
cp "actor_mu16_s${BEST}.pt" actor_mu16.pt
cp "critic_mu16_s${BEST}.pt" critic_mu16.pt 2>/dev/null || true
cp "actor_mu16_s${BEST}_gate.json" actor_mu16_gate.json

# Final headline gate on unseen offsets, at mu=16.
echo "[fair] final gate at MU_REBUF=16" >> "$MARK"
MU_REBUF=16 TORCH_NUM_THREADS=6 OMP_NUM_THREADS=6 "$PY" gate_final.py \
  --ckpt actor_mu16.pt --gate-seeds 999 --out gate_final_mu16.json \
  > gate_final_mu16.log 2>&1
echo "[fair] gate exit=$? -> gate_final_mu16.json" >> "$MARK"

# FC-ABR control at mu=16 (loads the fair actor_mu16.pt).
echo "[fair] FC-ABR control at MU_REBUF=16" >> "$MARK"
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr
MU_REBUF=16 TORCH_NUM_THREADS=6 OMP_NUM_THREADS=6 "$PY" p7_control_mu16.py \
  > analysis/p7_control_mu16.log 2>&1
echo "[fair] control exit=$? -> analysis/p7_control_mu16.json" \
  >> /Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/pensieve/"$MARK"
echo "[fair] ALL DONE $(date)" \
  >> /Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/pensieve/"$MARK"
