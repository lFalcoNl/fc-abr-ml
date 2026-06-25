#!/usr/bin/env bash
# FAST iteration probe: advanced_full only, on PROFILES x SEEDS (default all-12 x seed7),
# reusing the deterministic canonical-BOLA + EWMA snapshots. Directional signal for policy
# tuning (~4x faster than the 4-seed run). FINAL reported result uses all 4 seeds via rerun_advanced_v6.sh.
set -uo pipefail
cd "$(dirname "$0")/.."
PROG="$HOME/pipeline_progress.log"
PROFILES="${PROFILES:-stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,fcc_broadband_variable,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts,cell_edge_handover_gap}"
SEEDS="${SEEDS:-7}"
TAG="${TAG:-probe}"
mark(){ printf '[%s] %s\n' "$(date '+%H:%M:%S')" "$*" | tee -a "$PROG"; }
n=$(echo "$PROFILES" | tr ',' ' ' | wc -w | tr -d ' '); ns=$(echo "$SEEDS" | tr ',' ' ' | wc -w | tr -d ' ')
mark "PROBE $TAG START ($n profiles x $ns seeds = $((n*ns)) runs)"
DOCKER_API_VERSION=1.50 TRAIN_AFTER=0 GENERATE_TEACHERS=0 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=0 \
EVAL_ALGORITHMS=advanced_full ALGORITHMS=advanced_full \
NETWORK_PROFILES="$PROFILES" EVAL_NETWORK_PROFILES="$PROFILES" \
TRACE_SEEDS="$SEEDS" EVAL_TRACE_SEEDS="$SEEDS" \
MAX_ROUNDS=1 EVAL_MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 HEARTBEAT_SECONDS=30 \
  ./scripts/run_research_from_zero.sh >> run_logs/probe.log 2>&1
for p in $(echo "$PROFILES" | tr ',' ' '); do for s in $(echo "$SEEDS" | tr ',' ' '); do
  cp -p backend/diag_snapshot/canonical_bola/R*_bola_${p}_seed${s}.json backend/final_results/ 2>/dev/null || true
  cp -p backend/diag_snapshot/ewma/R*_ewma_throughput_${p}_seed${s}.json backend/final_results/ 2>/dev/null || true
done; done
bash scripts/analyze_v6.sh backend/final_results >> run_logs/probe.log 2>&1 || true
mark "PROBE $TAG DONE"
cat backend/final_results/V6_PER_BASELINE_REPORT.txt 2>/dev/null | sed -n '1,18p' | tee -a "$PROG"
