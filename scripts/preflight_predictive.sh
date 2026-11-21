#!/usr/bin/env bash
# Pre-flight: 4-algo single-seed(42) run on the scoped predictive-advantage
# suite, then score medium/hard tier means vs best classic. SKIP_BUILD reuses
# the mounted current code (frontend/public + traces + qoe.js). GENERATE_TEACHERS=0.
set -uo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
SEED="${1:-42}"
PROFILES="stable_wifi_easy,office_wifi_easy,fake_recovery_mobile,fake_recovery_mmwave_beam,lte_5g_handover,metro_evening_peak_collapse,fake_recovery_leo_handoff,cell_edge_handover_gap,train_tunnel_fades,stadium_congestion_collapse"
echo "[preflight] clearing backend/final_results"
mkdir -p backend/final_results
find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null || true

echo "[preflight] launching 4-algo run on predictive suite, seed=$SEED"
SKIP_BUILD=1 \
ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full" \
NETWORK_PROFILES="$PROFILES" \
TRACE_SEEDS="$SEED" \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh
RC=$?
echo "[preflight] run_research exit=$RC; result files:"
ls backend/final_results/*.json 2>/dev/null | wc -l
echo "[preflight] scoring..."
ml/.venv/bin/python3 scripts/score_predictive_suite.py backend/final_results "scopus/work/predictive_suite/preflight_seed${SEED}"
