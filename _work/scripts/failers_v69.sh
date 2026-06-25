#!/usr/bin/env bash
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
OUT=backend/dev42_failers_v69; mkdir -p "$OUT"
for tr in fake_recovery_mobile home_evening_mild_congestion office_wifi_easy stable_wifi_easy stadium_congestion_collapse wifi_roam_congested_ap; do
  have=$(ls "$OUT"/*_${tr}_seed42.json 2>/dev/null|wc -l|tr -d ' ')
  [ "$have" -ge 4 ] && { echo "[v69] skip $tr"; continue; }
  echo "[v69] run $tr $(date '+%H:%M:%S')"
  find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null
  SKIP_BUILD=1 SKIP_TRACE_GEN=1 ARCHIVE_FINAL_RESULTS=0 ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full" \
    NETWORK_PROFILES="$tr" TRACE_SEEDS="42" MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
    ./scripts/run_research_from_zero.sh >> _work/logs/failers_v69.log 2>&1
  cp backend/final_results/*.json "$OUT"/ 2>/dev/null
  echo "[v69] done $tr $(date '+%H:%M:%S')"
done
echo "[v69] COMPLETE $(ls "$OUT"/*.json|wc -l)/24 $(date '+%H:%M:%S')"
