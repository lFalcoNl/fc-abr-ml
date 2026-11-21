#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=$(
    CDPATH= cd -- "$(dirname -- "$0")/.." &&
    pwd
)

cd "$ROOT_DIR"

TRAIN_PIDS="${TRAIN_PIDS:-}"
TRAIN_CONTAINER="${TRAIN_CONTAINER:-}"
STAMP="${STAMP:-$(date -u '+%Y%m%d_%H%M%S')}"

LOG_DIR="${LOG_DIR:-$ROOT_DIR/run_logs}"
mkdir -p "$LOG_DIR"

log() {
    printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

pid_alive() {
    local pid="$1"
    kill -0 "$pid" >/dev/null 2>&1
}

container_running() {
    local cid="$1"
    [ -n "$cid" ] || return 1
    local state
    state=$(docker inspect -f '{{.State.Running}}' "$cid" 2>/dev/null || true)
    [ "$state" = "true" ]
}

log "Watcher started"
log "Project root: $ROOT_DIR"
log "Training pids: ${TRAIN_PIDS:-none}"
log "Training container: ${TRAIN_CONTAINER:-none}"

while :; do
    any_running=0

    for pid in $TRAIN_PIDS; do
        if pid_alive "$pid"; then
            any_running=1
        fi
    done

    if container_running "$TRAIN_CONTAINER"; then
        any_running=1
    fi

    if [ "$any_running" -eq 0 ]; then
        break
    fi

    log "Training still running; waiting 60s"
    sleep 60
done

log "Training appears finished"

log "Validating frontend model contract"
node scripts/validate_frontend_model_contract.js

log "Validating ML pipeline contract"
docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py

if find backend/final_results -maxdepth 1 -type f -name '*.json' | grep -q .; then
    preserve_dir="backend/final_results_archive/${STAMP}_before_full_eval_preserve"
    mkdir -p "$preserve_dir"
    cp -p backend/final_results/*.json "$preserve_dir"/
    log "Preserved existing backend/final_results JSONs to $preserve_dir"
fi

log "Starting full deterministic benchmark"

HEARTBEAT_SECONDS="${HEARTBEAT_SECONDS:-30}" \
SKIP_BUILD="${SKIP_BUILD:-1}" \
ARCHIVE_FINAL_RESULTS="${ARCHIVE_FINAL_RESULTS:-1}" \
ALGORITHMS="${ALGORITHMS:-ewma_throughput,hybrid_buffer_throughput,advanced_full}" \
NETWORK_PROFILES="${NETWORK_PROFILES:-stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts}" \
TRACE_SEEDS="${TRACE_SEEDS:-7,42,123,999}" \
MAX_ROUNDS="${MAX_ROUNDS:-1}" \
EXPERIMENT_DURATION_SEC="${EXPERIMENT_DURATION_SEC:-120}" \
RUN_DURATION_SEC="${RUN_DURATION_SEC:-120}" \
./scripts/run_research_from_zero.sh

log "Full benchmark finished; validating result JSONs"
node scripts/validate_result_files.js backend/final_results

log "Analyzing final results"
node scripts/analyze_final_results.js backend/final_results

log "Watcher completed successfully"
