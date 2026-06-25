#!/usr/bin/env bash
# Pre-flight after a trace-only change to specific profiles: re-run the CLASSICS
# on just the changed profiles (deterministic, refresh the bank), then re-run
# advanced_full on all 10 and score against the (updated) bank.
# Usage: preflight_after_trace_change.sh "leo_profile,other" <seed> <tag>
set -uo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
CHANGED="${1:-fake_recovery_leo_handoff}"
SEED="${2:-42}"
TAG="${3:-iter}"
BANK="backend/final_results_classics_seed${SEED}"
ALL="stable_wifi_easy,office_wifi_easy,fake_recovery_mobile,fake_recovery_mmwave_beam,lte_5g_handover,metro_evening_peak_collapse,fake_recovery_leo_handoff,cell_edge_handover_gap,train_tunnel_fades,stadium_congestion_collapse"

echo "[refresh] re-running classics on changed profiles: $CHANGED (seed $SEED)"
mkdir -p backend/final_results
find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null || true
SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=0 \
ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced" \
NETWORK_PROFILES="$CHANGED" TRACE_SEEDS="$SEED" \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh
echo "[refresh] updating bank with fresh classics for changed profiles"
mkdir -p "$BANK"
for p in $(echo "$CHANGED" | tr ',' ' '); do
  rm -f "$BANK"/*_"${p}"_seed${SEED}.json 2>/dev/null
  cp -p backend/final_results/*_"${p}"_seed${SEED}.json "$BANK"/ 2>/dev/null
done
echo "[refresh] bank now: $(ls $BANK/*.json | wc -l) files"

echo "[ml] re-running advanced_full on all 10"
find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null || true
SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=0 \
ALGORITHMS="advanced_full" \
NETWORK_PROFILES="$ALL" TRACE_SEEDS="$SEED" \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh

SCORE_DIR="backend/final_results_merged_${TAG}"
rm -rf "$SCORE_DIR"; mkdir -p "$SCORE_DIR"
cp -p "$BANK"/*ewma_throughput* "$BANK"/*robust_mpc* "$BANK"/*bola_enhanced* "$SCORE_DIR"/ 2>/dev/null
cp -p backend/final_results/*advanced_full* "$SCORE_DIR"/ 2>/dev/null
echo "[score] $(ls $SCORE_DIR/*.json | wc -l) files"
ml/.venv/bin/python3 scripts/score_predictive_suite.py "$SCORE_DIR" "scopus/work/predictive_suite/preflight_${TAG}_seed${SEED}"
