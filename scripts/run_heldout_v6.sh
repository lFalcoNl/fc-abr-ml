#!/usr/bin/env bash
# HELD-OUT evaluation of the FROZEN policy on FRESH eval seeds the policy never saw.
#   train seeds        : 2,11,13,17,23   (teacher trajectories / model training)
#   tuning-eval seeds  : 7,42,123,999    (used during the policy tuning loop)
#   HELD-OUT seeds     : 5,19,31,53      (NEW noise realizations — never seen)
# Baselines (EWMA/BOLA) must be computed fresh for these seeds, so this is a full
# 3-algorithm benchmark. This is the PUBLISHABLE headline (no test-set tuning).
set -uo pipefail
cd "$(dirname "$0")/.."
PROG="$HOME/pipeline_progress.log"
PY=".venv-ml/bin/python3"
PROFILES="stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,fcc_broadband_variable,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts,cell_edge_handover_gap"
SEEDS="5,19,31,53"
mark(){ printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" | tee -a "$PROG"; }

mark "HELD-OUT START (frozen policyK) seeds=$SEEDS"

# 1. generate + validate the held-out trace realizations (adds to generated dir)
$PY backend/experiments/traces/generate_traces.py \
    --output-root backend/experiments/traces/generated --seeds "$SEEDS" >> run_logs/heldout.log 2>&1
$PY backend/experiments/traces/validate_traces.py \
    --root backend/experiments/traces/generated >> run_logs/heldout.log 2>&1 && mark "held-out traces validated"

# 2. full 3-algorithm benchmark on the held-out seeds (baselines computed fresh)
DOCKER_API_VERSION=1.50 TRAIN_AFTER=0 GENERATE_TEACHERS=0 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,bola,advanced_full EVAL_ALGORITHMS=ewma_throughput,bola,advanced_full \
NETWORK_PROFILES="$PROFILES" EVAL_NETWORK_PROFILES="$PROFILES" \
TRACE_SEEDS="$SEEDS" EVAL_TRACE_SEEDS="$SEEDS" \
MAX_ROUNDS=1 EVAL_MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 HEARTBEAT_SECONDS=30 \
  ./scripts/run_research_from_zero.sh >> run_logs/heldout.log 2>&1
mark "held-out benchmark done (files: $(ls backend/final_results/R*_*.json 2>/dev/null | wc -l | tr -d ' '))"

# 3. preserve held-out results separately + analyze
rm -rf backend/final_results_heldout; mkdir -p backend/final_results_heldout
cp -p backend/final_results/R*_*.json backend/final_results_heldout/ 2>/dev/null || true
bash scripts/analyze_v6.sh backend/final_results_heldout >> run_logs/heldout.log 2>&1 || true
mark "HELD-OUT DONE"
{ echo "===== HELD-OUT (fresh seeds 5,19,31,53) — frozen policyK ====="; cat backend/final_results_heldout/V6_PER_BASELINE_REPORT.txt 2>/dev/null | sed -n '1,40p'; } | tee -a "$PROG"
