#!/usr/bin/env bash
# Re-run ONLY bola (now canonical BOLA-BASIC) and reuse the existing, unchanged
# advanced_full + ewma results (deterministic; only bolaPolicy.js changed). Valid
# iteration. Produces the final comparison: tuned advanced vs CANONICAL bola vs ewma.
set -uo pipefail
cd "$(dirname "$0")/.."
PROG="$HOME/pipeline_progress.log"
PROFILES="stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,fcc_broadband_variable,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts,cell_edge_handover_gap"
mark() { printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" | tee -a "$PROG"; }

mark "RERUN-BOLA (canonical) START"

# preserve the enhanced-bola comparison snapshot before overwriting bola
if [ ! -d backend/final_results_v6_enhancedbola ] && ls backend/final_results/R*_bola_*.json >/dev/null 2>&1; then
    cp -R backend/final_results backend/final_results_v6_enhancedbola
    mark "snapshot of (advanced + enhanced-bola + ewma) -> final_results_v6_enhancedbola"
fi

# cache the algos we KEEP (advanced_full + ewma) outside final_results
CACHE="backend/keep_cache_v6"; rm -rf "$CACHE"; mkdir -p "$CACHE"
cp -p backend/final_results/R*_advanced_full_*.json "$CACHE"/ 2>/dev/null || true
cp -p backend/final_results/R*_ewma_throughput_*.json "$CACHE"/ 2>/dev/null || true
KEEP=$(ls "$CACHE" 2>/dev/null | wc -l | tr -d ' ')
mark "cached $KEEP keep files (advanced+ewma)"
if [ "$KEEP" -lt 90 ]; then mark "ABORT: too few keep files ($KEEP)"; exit 1; fi

# bola-only eval (canonical) — wipes final_results, writes 48 bola JSONs
mark "running canonical bola-only eval (12 traces x 4 seeds = 48 runs)"
DOCKER_API_VERSION=1.50 TRAIN_AFTER=0 GENERATE_TEACHERS=0 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=0 \
EVAL_ALGORITHMS=bola ALGORITHMS=bola \
NETWORK_PROFILES="$PROFILES" EVAL_NETWORK_PROFILES="$PROFILES" \
TRACE_SEEDS=7,42,123,999 EVAL_TRACE_SEEDS=7,42,123,999 \
MAX_ROUNDS=1 EVAL_MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 HEARTBEAT_SECONDS=30 \
  ./scripts/run_research_from_zero.sh >> run_logs/rerun_bola.log 2>&1
mark "bola eval done (bola files: $(ls backend/final_results/R*_bola_*.json 2>/dev/null | wc -l | tr -d ' '))"

# restore advanced + ewma
cp -p "$CACHE"/*.json backend/final_results/ 2>/dev/null || true
mark "restored keep files; final_results now has $(ls backend/final_results/R*_*.json 2>/dev/null | wc -l | tr -d ' ') files"

bash scripts/analyze_v6.sh backend/final_results >> run_logs/rerun_bola.log 2>&1 || true
mark "RERUN-BOLA (canonical) DONE"
{ echo "===== FINAL: tuned advanced vs CANONICAL bola vs ewma ====="; cat backend/final_results/V6_PER_BASELINE_REPORT.txt 2>/dev/null | sed -n '1,40p'; } | tee -a "$PROG"
