#!/usr/bin/env bash
# ============================================================================
# Ф8 step-3 RETRAIN recipe — STUB. Prints the plan by default; only executes
# when CONFIRM=1 AND the CPU-free precondition passes. NEVER run while the policy
# eval holds the CPU (native training would corrupt the in-flight browser eval).
#
#   bash retrain_env.sh            # dry: print plan + precondition check, do nothing
#   CONFIRM=1 bash retrain_env.sh  # rebuild dataset -> Gate A -> train -> export -> parity
#
# Design doc: _work/scopus/improve/retrain_design.md
# Prereq: apply _work/scopus/improve/retrain/clean_high_cap_top_rung.py.stub to
#         ml/dataset_builder.py first (the §2.2 marginal-top-rung label fix).
# ============================================================================
set -uo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
PY="$ROOT/ml/.venv/bin/python"; [ -x "$PY" ] || PY="$ROOT/.venv-ml/bin/python3"

# ── label / teacher knobs (the retrain DELTA vs the paper model 968f1aa8) ────
export USE_ROBUST3_TEACHER=1     # precursor-aware + sticky DP oracle = label source
export TEACHER_MU=16.0           # reference mu — do NOT lower (global over-commit knob)
export ROBUST_K=3                # validated lookahead-min horizon (memory: K3 fixes Starlink)
export CLEAN_HIGH_CAP=1          # abundant-link rescue on
export CLEAN_HIGH_CAP_TOP=1              # NEW: marginal-capacity top-rung steady branch
export CLEAN_HIGH_CAP_TOP_TP_MULT=1.0    # relax 1.3x->1.0x for the DP-certified top rung
export CLEAN_HIGH_CAP_TOP_STALL_EPS=0.0  # only where the DP certifies 0 stall for the rung
export CLEAN_HIGH_CAP_TOP_MAX_TP_CV_LONG=0.08  # tight volatility gate (steady links only)
# retrospective blend + everything else keep their committed defaults
export USE_RETROSPECTIVE_LABELS=1

# ── training knobs (fast native recipe + commitment sharpening, §2.3) ────────
export TRAIN_DEVICE=cpu TORCH_NUM_THREADS=6 OMP_NUM_THREADS=6 MKL_NUM_THREADS=6
export MINIBATCH=1024 PPO_UPDATES=2 EPOCHS=60 PATIENCE=18
export ACTION_SCORE_TEMP=1.10 SUPERVISED_ACTOR_COEF=3.60
export ENTROPY_START=0.018 ENTROPY_END=0.004
# UNCHANGED (safety heads intact): ACTION_VALUE_COEF=4.60, STALL_RISK_COEF=2.50,
# STALL_RISK_POS_WEIGHT=3.0, PPO_ACTOR_COEF=0.12  (leave to train_models.py defaults)

echo "=== Ф8 step-3 retrain plan ==="
echo "labels : USE_ROBUST3_TEACHER=1 TEACHER_MU=16 ROBUST_K=3 + CLEAN_HIGH_CAP_TOP(1.0x,cv<=0.08,DP-cert 0-stall)"
echo "train  : MINIBATCH=1024 PPO_UPDATES=2 EPOCHS=60 PATIENCE=18 temp=1.10 sup=3.60 ent=0.018->0.004 (aot_eager)"
echo "seeds  : train {7,42,123,999} only (teacher_results is train-seed-only on disk); gate {8,29,47,61,13,37,71,91}"
echo "heads  : stall-risk + action-value UNCHANGED (veto preserved)"

# ── CPU-free precondition (refuse to compete with the running eval) ──────────
BUSY="$(pgrep -fl 'run_campaign|run_ablation|researchRunner|dataset_builder.py|train_models.py' 2>/dev/null || true)"
DOCKER_BUSY="$(docker ps --format '{{.Names}}' 2>/dev/null | grep -Ei 'runner|adaptive' || true)"
if [ -n "$BUSY" ] || [ -n "$DOCKER_BUSY" ]; then
  echo "PRECONDITION FAIL — CPU/eval busy; refusing to start:"; echo "$BUSY"; echo "$DOCKER_BUSY"
  exit 3
fi
echo "PRECONDITION OK — no eval/train/dataset process detected."

if [ "${CONFIRM:-0}" != "1" ]; then
  echo; echo "DRY RUN (set CONFIRM=1 to execute). Recommended first: python retrain/dryrun_inspect_labels.py"
  exit 0
fi

# ── 0. dry-run label sanity (read-only) ──────────────────────────────────────
"$PY" "$ROOT/_work/scopus/improve/retrain/dryrun_inspect_labels.py" || { echo "label dry-run failed"; exit 1; }

# ── 1. dataset rebuild with the DP teacher + top-rung label fix ──────────────
( cd ml && "$PY" dataset_builder.py ) || { echo "dataset rebuild failed"; exit 1; }

# ── 1b. Gate A (label sanity) — reuse the committed chain's Gate A ───────────
#     (iter2_full_chain.sh STEP 1 block; run it standalone or copy its 5 checks)
echo "Run Gate A (iter2_full_chain.sh STEP 1) against ml/abr_dataset.npz before training."

# ── 2. train (native, 6 cores, aot_eager) ───────────────────────────────────
( cd ml && "$PY" train_models.py ) || { echo "training failed"; exit 1; }

# ── 3. export parity ─────────────────────────────────────────────────────────
node scripts/validate_frontend_model_contract.js || { echo "contract validation failed"; exit 1; }
node scripts/test_feature_parity.mjs || { echo "feature parity broke"; exit 1; }
echo "RETRAIN COMPLETE — new model: $(shasum -a 256 frontend/public/models/v1/advanced_lstm.onnx | cut -c1-16)"
echo "NEXT: bash _work/scopus/improve/retrain/gate_heldout.sh   (held-out accept/reject gate)"
