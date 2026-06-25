#!/usr/bin/env bash
# Seed-42 eval of the capture-retrained model (close-the-oracle-gap) + anti-farm policy.
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
OUT=backend/dev42_capture; mkdir -p "$OUT"
TRACES="fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades stable_wifi_easy office_wifi_easy"
for tr in $TRACES; do
  have=$(ls "$OUT"/*_${tr}_seed42.json 2>/dev/null|wc -l|tr -d ' ')
  [ "$have" -ge 4 ] && { echo "[cap] skip $tr"; continue; }
  echo "[cap] run $tr $(date '+%H:%M:%S')"
  find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null
  SKIP_BUILD=1 SKIP_TRACE_GEN=1 ARCHIVE_FINAL_RESULTS=0 ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full" \
    NETWORK_PROFILES="$tr" TRACE_SEEDS="42" MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
    ./scripts/run_research_from_zero.sh >> _work/logs/seed42_capture.log 2>&1
  cp backend/final_results/*.json "$OUT"/ 2>/dev/null
done
echo "[cap] COMPLETE $(ls "$OUT"/*.json|wc -l)/40 $(date '+%H:%M:%S')"
