#!/usr/bin/env bash
# Eval-only Docker benchmark for the 12-trace v6 targeted-demonstration suite.
# TRAIN_AFTER=0 -> evaluates the host-deployed ONNX (no in-container retrain).
# EVAL_ALGORITHMS includes bola so the strong buffer-based baseline is compared.
# Eval seeds (7,42,123,999) are DISJOINT from the training seeds (2,11,13,17,23).
# run_research_from_zero.sh wipes only the live backend/final_results working dir
# and writes a NEW timestamped folder under backend/final_results_archive/.
set -uo pipefail
cd "$(dirname "$0")/.."

PROFILES="stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,fcc_broadband_variable,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts,cell_edge_handover_gap"
ALGOS="ewma_throughput,bola,advanced_full"

echo "[run_v6_benchmark] starting $(date '+%Y-%m-%d %H:%M:%S')"
echo "[run_v6_benchmark] profiles=$PROFILES"
echo "[run_v6_benchmark] algorithms=$ALGOS  eval_seeds=7,42,123,999  train_seeds=2,11,13,17,23(disjoint)"

DOCKER_API_VERSION="${DOCKER_API_VERSION:-1.50}" \
TRAIN_AFTER=0 \
GENERATE_TEACHERS=0 \
SKIP_BUILD=1 \
ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS="$ALGOS" \
EVAL_ALGORITHMS="$ALGOS" \
NETWORK_PROFILES="$PROFILES" \
EVAL_NETWORK_PROFILES="$PROFILES" \
TRACE_SEEDS="7,42,123,999" \
EVAL_TRACE_SEEDS="7,42,123,999" \
MAX_ROUNDS=1 \
EVAL_MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 \
  ./scripts/run_research_from_zero.sh

rc=$?
echo "[run_v6_benchmark] run_research_from_zero exit=$rc  $(date '+%Y-%m-%d %H:%M:%S')"
exit $rc
