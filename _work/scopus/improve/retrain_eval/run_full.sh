#!/usr/bin/env bash
# 8-seed confirmatory run of advanced_improved (retrained+guard) in the retrain-eval image.
# ewma_throughput runs first in each container as a cold-start absorber (the smoke found
# the FIRST ML arm in a fresh container cold-starts; the campaign ran ML warm as arm 5).
set -u
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
export OUT_DIR=_work/scopus/improve/retrain_eval/results
export SMOKE_ALGOS="ewma_throughput,advanced_improved"
export SMOKE_PROFILES="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
mkdir -p "$OUT_DIR"
for seed in 8 29 47 61 13 37 71 91; do
  echo "=== SEED $seed $(date '+%H:%M:%S') ==="
  SMOKE_SEED=$seed bash _work/scopus/improve/retrain_eval/run_smoke.sh
done
echo "FULL CONFIRM DONE $(date '+%H:%M:%S'): $(ls "$OUT_DIR"/*advanced_improved*.json 2>/dev/null | wc -l) advanced_improved files"
