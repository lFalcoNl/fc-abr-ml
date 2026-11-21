#!/usr/bin/env bash
# Cheap, VALID iteration: only the policy (advancedPolicy.js runtime) changed, so
# EWMA/BOLA results are unchanged & deterministic -> reuse them. Re-run only the
# 48 advanced_full jobs, restore cached baselines, re-analyze. ~2h vs ~6h.
# (Only valid when traces + model + baselines are UNCHANGED since the last full run.)
set -uo pipefail
cd "$(dirname "$0")/.."
PROG="$HOME/pipeline_progress.log"
PROFILES="stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,fcc_broadband_variable,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts,cell_edge_handover_gap"
mark() { printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" | tee -a "$PROG"; }

TAG="${TAG:-policyA}"
mark "RERUN-ADVANCED ($TAG) START"

# 0. preserve the previous full result (baseline reference for publishing)
if [ ! -d "backend/final_results_v6_baseline" ] && ls backend/final_results/R*_bola_*.json >/dev/null 2>&1; then
    cp -R backend/final_results backend/final_results_v6_baseline
    mark "preserved previous full run -> backend/final_results_v6_baseline"
fi

# 1. cache deterministic baselines (ewma + bola) OUTSIDE final_results
CACHE="backend/baseline_cache_v6"
rm -rf "$CACHE"; mkdir -p "$CACHE"
cp -p backend/final_results/R*_ewma_throughput_*.json "$CACHE"/ 2>/dev/null || true
cp -p backend/final_results/R*_bola_*.json "$CACHE"/ 2>/dev/null || true
mark "cached $(ls "$CACHE" 2>/dev/null | wc -l | tr -d ' ') baseline files (ewma+bola)"
if [ "$(ls "$CACHE" 2>/dev/null | wc -l | tr -d ' ')" -lt 90 ]; then
    mark "ABORT: expected ~96 baseline files, found too few — not safe to reuse"; exit 1
fi

# 2. advanced_full-only eval (wipes final_results, writes 48 advanced JSONs)
mark "running advanced_full-only eval (12 traces x 4 seeds = 48 runs)"
DOCKER_API_VERSION=1.50 TRAIN_AFTER=0 GENERATE_TEACHERS=0 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=0 \
EVAL_ALGORITHMS=advanced_full ALGORITHMS=advanced_full \
NETWORK_PROFILES="$PROFILES" EVAL_NETWORK_PROFILES="$PROFILES" \
TRACE_SEEDS=7,42,123,999 EVAL_TRACE_SEEDS=7,42,123,999 \
MAX_ROUNDS=1 EVAL_MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 HEARTBEAT_SECONDS=30 \
  ./scripts/run_research_from_zero.sh >> run_logs/rerun_advanced.log 2>&1
mark "advanced eval done (advanced files: $(ls backend/final_results/R*_advanced_full_*.json 2>/dev/null | wc -l | tr -d ' '))"

# 3. restore deterministic baselines
cp -p "$CACHE"/*.json backend/final_results/ 2>/dev/null || true
mark "restored baselines; final_results now has $(ls backend/final_results/R*_*.json 2>/dev/null | wc -l | tr -d ' ') files"

# 4. analyze
bash scripts/analyze_v6.sh backend/final_results >> run_logs/rerun_advanced.log 2>&1 || true
mark "RERUN-ADVANCED ($TAG) DONE"
{
  echo "===== RERUN $TAG RESULT ====="
  cat backend/final_results/V6_PER_BASELINE_REPORT.txt 2>/dev/null | sed -n '1,40p'
} | tee -a "$PROG"
