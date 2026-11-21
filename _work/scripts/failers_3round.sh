#!/usr/bin/env bash
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
OUT=backend/dev42_failers_3round; mkdir -p "$OUT"
for tr in fake_recovery_mobile home_evening_mild_congestion office_wifi_easy stable_wifi_easy stadium_congestion_collapse wifi_roam_congested_ap; do
  have=$(ls "$OUT"/*_${tr}_seed42.json 2>/dev/null|wc -l|tr -d ' ')
  [ "$have" -ge 12 ] && { echo "[3r] skip $tr ($have)"; continue; }
  echo "[3r] run $tr x3 $(date '+%H:%M:%S')"
  find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null
  SKIP_BUILD=1 SKIP_TRACE_GEN=1 ARCHIVE_FINAL_RESULTS=0 ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full" \
    NETWORK_PROFILES="$tr" TRACE_SEEDS="42" MAX_ROUNDS=3 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
    ./scripts/run_research_from_zero.sh >> _work/logs/failers_3round.log 2>&1
  cp backend/final_results/*.json "$OUT"/ 2>/dev/null
  echo "[3r] done $tr: $(ls "$OUT"/*_${tr}_seed42.json 2>/dev/null|wc -l) files $(date '+%H:%M:%S')"
done
echo "[3r] COMPLETE $(date '+%H:%M:%S')"
