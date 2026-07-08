#!/bin/bash
# Step-2b far-seed eval runner — RESUMABLE + idempotent.
# Accumulates all results in a persistent ACC dir, runs ONLY the unfinished
# scenarios (4 seeds x 4 algos = 16 each), writes a DONE marker when complete.
# Safe to invoke repeatedly (the watchdog relaunches it on death).
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming || exit 1
ACC=_work/eval_goalv2pin_acc
LOG=_work/logs/eval_goalv2pin_run.log
DONE=_work/logs/eval_goalv2pin.DONE
SCEN="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
mkdir -p "$ACC" _work/logs
echo "[$(date '+%F %T')] runner invoked (pid $$)" >> "$LOG"

absorb() {  # pull any new results into the persistent ACC (current run + newest archive + preserved-complete)
  cp backend/final_results/R1_*.json "$ACC/" 2>/dev/null
  local newest; newest=$(ls -dt backend/final_results_archive/*/ 2>/dev/null | head -1)
  [ -n "$newest" ] && cp "${newest}"R1_*.json "$ACC/" 2>/dev/null
  cp _work/eval_step2b_complete/R1_*.json "$ACC/" 2>/dev/null
}
incomplete_list() {
  local inc="" sc c
  for sc in $SCEN; do
    c=$(ls "$ACC"/R1_*"${sc}"*.json 2>/dev/null | wc -l | tr -d ' ')
    [ "${c:-0}" -lt 16 ] && inc="$inc,$sc"
  done
  echo "${inc#,}"
}

absorb
inc=$(incomplete_list)
echo "[$(date '+%F %T')] incomplete=[$inc]" >> "$LOG"
if [ -z "$inc" ]; then echo "[$(date '+%F %T')] ALL COMPLETE -> DONE" >> "$LOG"; touch "$DONE"; exit 0; fi

open -a Docker 2>/dev/null; for i in $(seq 1 25); do docker info >/dev/null 2>&1 && break; sleep 4; done
docker compose -f docker-compose.yml down --remove-orphans >/dev/null 2>&1 || true
echo "[$(date '+%F %T')] run_research start NETWORK_PROFILES=[$inc]" >> "$LOG"
SKIP_BUILD=1 TRAIN_AFTER=0 GENERATE_TEACHERS=0 \
  ALGORITHMS=ewma_throughput,robust_mpc,bola_enhanced,advanced_full \
  EVAL_ALGORITHMS=ewma_throughput,robust_mpc,bola_enhanced,advanced_full \
  NETWORK_PROFILES="$inc" TRACE_SEEDS=8,29,47,61 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 \
  bash scripts/run_research_from_zero.sh >> "$LOG" 2>&1
echo "[$(date '+%F %T')] run_research EXIT $?" >> "$LOG"

absorb
inc=$(incomplete_list)
if [ -z "$inc" ]; then echo "[$(date '+%F %T')] COMPLETE -> DONE" >> "$LOG"; touch "$DONE"; else echo "[$(date '+%F %T')] STILL incomplete=[$inc] (watchdog will retry)" >> "$LOG"; fi
