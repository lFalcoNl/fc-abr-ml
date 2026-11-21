#!/usr/bin/env bash
# All-3-fail suite eval (preliminary 1-seed). Clean-regenerate the new suite,
# run 4 algos on the 6 NEW scenarios, merge with the 4 KEPT scenarios
# (stable/office/fake_recovery_mobile/stadium) reused from the restored-iter4
# config, score per-scenario vs best-of-3 (+15% flag).
set -uo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
PY="$ROOT/ml/.venv/bin/python"
SEED="${1:-42}"
TAG="${2:-all3fail}"
KEPTDIR="${3:-backend/final_results_merged_iter6_verify}"
NEW="slow_start_overshoot,competing_flow_buildup,wifi_interference_sawtooth,bufferbloat_blind_cliff,scheduler_starvation_cliff,deep_tunnel_blackout"

echo "[a3f] clean-regenerate the new suite (host) so the in-container validator sees only the 10 new"
rm -rf backend/experiments/traces/generated
"$PY" backend/experiments/traces/generate_traces.py --seeds 42,7,123,999,8,29,47,61 >/dev/null 2>&1
"$PY" backend/experiments/traces/validate_traces.py --root backend/experiments/traces/generated | tail -1

echo "[a3f] 4-algo eval on 6 NEW scenarios (seed $SEED)"
find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null || true
SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=0 \
ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full" \
NETWORK_PROFILES="$NEW" TRACE_SEEDS="$SEED" \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh

MERGE="backend/final_results_${TAG}_seed${SEED}"; rm -rf "$MERGE"; mkdir -p "$MERGE"
cp -p backend/final_results/*.json "$MERGE"/ 2>/dev/null
echo "[a3f] merging 4 KEPT scenarios from $KEPTDIR"
for t in stable_wifi_easy office_wifi_easy fake_recovery_mobile stadium_congestion_collapse; do
  cp -p "$KEPTDIR"/*_"${t}"_seed${SEED}.json "$MERGE"/ 2>/dev/null && echo "   kept $t" || echo "   MISSING $t in $KEPTDIR"
done
echo "[a3f] merged $(ls $MERGE/*.json | wc -l) files (expect 40)"
"$PY" scripts/score_all3fail.py "$MERGE" "scopus/work/predictive_suite/${TAG}_seed${SEED}"
