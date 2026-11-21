#!/usr/bin/env bash
# Fast pre-flight ITERATION: re-run ONLY advanced_full on the predictive suite
# (classics are deterministic per trace+seed, banked once by the full pre-flight),
# then score ML(fresh) + banked classics together. ~25 min vs ~2 h.
# Usage: preflight_ml_only.sh [seed] [tag]
set -uo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
SEED="${1:-42}"
TAG="${2:-iter}"
BANK="backend/final_results_classics_seed${SEED}"
PROFILES="stable_wifi_easy,office_wifi_easy,fake_recovery_mobile,fake_recovery_mmwave_beam,lte_5g_handover,metro_evening_peak_collapse,fake_recovery_leo_handoff,cell_edge_handover_gap,train_tunnel_fades,stadium_congestion_collapse"

if [ ! -d "$BANK" ] || [ -z "$(ls $BANK/*advanced_full* 2>/dev/null; ls $BANK/*ewma* 2>/dev/null)" ]; then
  echo "[ml-only] ERROR: no banked classics at $BANK — run the full preflight_predictive.sh first"; exit 2
fi

echo "[ml-only] clearing backend/final_results, re-running advanced_full only (seed $SEED)"
mkdir -p backend/final_results
find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null || true

SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=0 \
ALGORITHMS="advanced_full" \
NETWORK_PROFILES="$PROFILES" TRACE_SEEDS="$SEED" \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh
echo "[ml-only] merging banked classics into a scoring dir"
SCORE_DIR="backend/final_results_merged_${TAG}"
rm -rf "$SCORE_DIR"; mkdir -p "$SCORE_DIR"
cp -p "$BANK"/*ewma_throughput* "$BANK"/*robust_mpc* "$BANK"/*bola_enhanced* "$SCORE_DIR"/ 2>/dev/null
cp -p backend/final_results/*advanced_full* "$SCORE_DIR"/ 2>/dev/null
echo "[ml-only] scoring $(ls $SCORE_DIR/*.json | wc -l) files"
ml/.venv/bin/python3 scripts/score_predictive_suite.py "$SCORE_DIR" "scopus/work/predictive_suite/preflight_${TAG}_seed${SEED}"
