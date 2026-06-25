#!/usr/bin/env bash
# Re-run ONLY the failing traces on the capture-retrained model + anti-farm policy.
# Newly-passing ones get copied into folder_passing_one_seed by the scorer afterward.
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
OUT=backend/dev42_failers_retrain; mkdir -p "$OUT"
for tr in fake_recovery_mobile home_evening_mild_congestion office_wifi_easy stable_wifi_easy stadium_congestion_collapse wifi_roam_congested_ap; do
  echo "[fail] run $tr $(date '+%H:%M:%S')"
  find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null
  SKIP_BUILD=1 SKIP_TRACE_GEN=1 ARCHIVE_FINAL_RESULTS=0 ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full" \
    NETWORK_PROFILES="$tr" TRACE_SEEDS="42" MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
    ./scripts/run_research_from_zero.sh >> _work/logs/seed42_failers.log 2>&1
  cp backend/final_results/*.json "$OUT"/ 2>/dev/null
  echo "[fail] done $tr $(date '+%H:%M:%S')"
done
echo "[fail] COMPLETE $(ls "$OUT"/*.json|wc -l) files $(date '+%H:%M:%S')"
