#!/usr/bin/env bash
# FROZEN held-out evaluation: 4 algorithms x 10 predictive-suite traces x 4
# UNSEEN seeds (8/29/47/61, disjoint from train seeds 42/7/123/999). Writes all
# 160 result JSONs to a dedicated held-out dir, then scores per-trace + per-tier
# + per-archetype vs EACH classic AND vs best-of. ~8 h sequential.
set -uo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
SEEDS="${1:-8,29,47,61}"
STAMP=$(date '+%Y%m%d_%H%M%S')
OUTDIR="backend/heldout_results_SAFE/PREDICTIVE_heldout_${STAMP}"
ALL="stable_wifi_easy,office_wifi_easy,fake_recovery_mobile,fake_recovery_mmwave_beam,lte_5g_handover,metro_evening_peak_collapse,fake_recovery_leo_handoff,cell_edge_handover_gap,train_tunnel_fades,stadium_congestion_collapse"
mkdir -p "$OUTDIR"
echo "[heldout] frozen model: $(shasum -a 256 frontend/public/models/v1/advanced_lstm.onnx | cut -c1-12) | seeds $SEEDS"
echo "[heldout] policy sha: $(shasum -a 256 frontend/public/abr/advancedPolicy.js | cut -c1-12)"
echo "[heldout] clearing backend/final_results"
mkdir -p backend/final_results
find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null || true

SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=0 \
ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full" \
NETWORK_PROFILES="$ALL" TRACE_SEEDS="$SEEDS" \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh
RC=$?
echo "[heldout] run exit=$RC; collecting results -> $OUTDIR"
cp -p backend/final_results/*.json "$OUTDIR"/ 2>/dev/null
N=$(ls "$OUTDIR"/*.json 2>/dev/null | wc -l | tr -d ' ')
echo "[heldout] collected $N JSONs (expect 160)"
echo "$OUTDIR" > /tmp/predictive_heldout_dir.txt
ml/.venv/bin/python3 scripts/score_predictive_suite.py "$OUTDIR" "scopus/work/predictive_suite/HELDOUT_${STAMP}"
echo "[heldout] DONE — scored to scopus/work/predictive_suite/HELDOUT_${STAMP}.md"
