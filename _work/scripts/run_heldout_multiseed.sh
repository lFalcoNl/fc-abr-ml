#!/usr/bin/env bash
# Multi-seed HELD-OUT evaluation (generalisation evidence for Scopus): all 4
# algorithms x 10 traces x 4 held-out seeds (8/29/47/61, disjoint from the
# 42/7/123/999 training seeds), 1 round each. Resumable per (trace,seed):
# a kill costs at most one session. caffeinate-wrapped against macOS sleep.
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
OUT=backend/heldout_lin; mkdir -p "$OUT"
TRACES="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
ALGOS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full"
# wait for docker
for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done
for seed in 8 29 47 61; do
  for tr in $TRACES; do
    have=$(ls "$OUT"/*_${tr}_seed${seed}.json 2>/dev/null | wc -l | tr -d ' ')
    if [ "$have" -ge 4 ]; then echo "[heldout] skip ${tr} seed${seed} ($have/4)"; continue; fi
    echo "[heldout] run ${tr} seed${seed} $(date '+%H:%M:%S')"
    find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null
    SKIP_BUILD=1 SKIP_TRACE_GEN=1 ARCHIVE_FINAL_RESULTS=0 ALGORITHMS="$ALGOS" \
      NETWORK_PROFILES="$tr" TRACE_SEEDS="$seed" MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 \
      GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh >> _work/logs/heldout.log 2>&1
    cp backend/final_results/*.json "$OUT"/ 2>/dev/null
    echo "[heldout] done ${tr} seed${seed} $(ls "$OUT"/*_${tr}_seed${seed}.json 2>/dev/null|wc -l|tr -d ' ')/4 $(date '+%H:%M:%S')"
  done
done
echo "[heldout] COMPLETE $(date '+%H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) files"
