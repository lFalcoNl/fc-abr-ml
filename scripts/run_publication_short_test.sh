#!/usr/bin/env sh
set -eu

ROOT_DIR=$(
    CDPATH= cd -- "$(dirname -- "$0")/.." &&
    pwd
)

cd "$ROOT_DIR"

: "${SHORT_TEST_DURATION_SEC:=60}"
: "${SHORT_TEST_SEEDS:=7}"
: "${SHORT_TEST_ALGORITHMS:=ewma_throughput,hybrid_buffer_throughput,advanced_full}"
: "${SHORT_TEST_PROFILES:=home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts}"

DOCKER_API_VERSION="${DOCKER_API_VERSION:-1.50}" \
SKIP_BUILD="${SKIP_BUILD:-1}" \
ARCHIVE_FINAL_RESULTS="${ARCHIVE_FINAL_RESULTS:-1}" \
ALGORITHMS="$SHORT_TEST_ALGORITHMS" \
NETWORK_PROFILES="$SHORT_TEST_PROFILES" \
TRACE_SEEDS="$SHORT_TEST_SEEDS" \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
RUN_DURATION_SEC="$SHORT_TEST_DURATION_SEC" \
HEARTBEAT_SECONDS="${HEARTBEAT_SECONDS:-30}" \
GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh
