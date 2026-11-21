#!/usr/bin/env sh
set -eu

log() {
    printf '\n[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

run_with_heartbeat() {
    label="$1"
    shift

    log "START: $label"

    start_ts=$(date +%s)

    "$@" &
    cmd_pid=$!

    while kill -0 "$cmd_pid" 2>/dev/null; do
        now_ts=$(date +%s)
        elapsed=$((now_ts - start_ts))
        printf '[%s] still running: %s (%ss elapsed)\n' \
            "$(date '+%Y-%m-%d %H:%M:%S')" \
            "$label" \
            "$elapsed"
        sleep "${HEARTBEAT_SECONDS:-30}"
    done

    wait "$cmd_pid"
    status=$?

    now_ts=$(date +%s)
    elapsed=$((now_ts - start_ts))

    if [ "$status" -eq 0 ]; then
        log "DONE: $label (${elapsed}s)"
    else
        log "FAILED: $label (${elapsed}s, exit=$status)"
    fi

    return "$status"
}

run_foreground() {
    label="$1"
    shift

    log "START: $label"

    start_ts=$(date +%s)

    "$@"
    status=$?

    now_ts=$(date +%s)
    elapsed=$((now_ts - start_ts))

    if [ "$status" -eq 0 ]; then
        log "DONE: $label (${elapsed}s)"
    else
        log "FAILED: $label (${elapsed}s, exit=$status)"
    fi

    return "$status"
}

ROOT_DIR=$(
    CDPATH= cd -- "$(dirname -- "$0")/.." &&
    pwd
)

cd "$ROOT_DIR"

log "Repository: $ROOT_DIR"
log "Docker version: $(docker --version)"
log "Docker Compose version: $(docker compose version)"
log "Docker platform: ${DOCKER_PLATFORM:-linux/amd64}"
DEFAULT_BASE_IMAGE="mcr.microsoft.com/devcontainers/javascript-node:1-20-bookworm"

log "Base image: ${BASE_IMAGE:-$DEFAULT_BASE_IMAGE}"
log "Pull base image: ${PULL_BASE:-0}"
log "Skip build: ${SKIP_BUILD:-0}"
log "Run duration override: ${RUN_DURATION_SEC:-0}"
log "Network profiles: ${NETWORK_PROFILES:-default full matrix}"
log "Trace seeds: ${TRACE_SEEDS:-42}"
log "Max rounds: ${MAX_ROUNDS:-3}"
log "Archive final results: ${ARCHIVE_FINAL_RESULTS:-1}"

log "Checking Docker daemon"
docker info --format 'Docker daemon OK: server={{.ServerVersion}}, os={{.OperatingSystem}}, arch={{.Architecture}}'

if [ "${SKIP_BUILD:-0}" != "1" ]; then
    log "Ensuring Docker base image is available locally"

    pull_attempt=1
    max_pull_attempts="${PULL_ATTEMPTS:-3}"

    while ! docker image inspect "${BASE_IMAGE:-$DEFAULT_BASE_IMAGE}" >/dev/null 2>&1; do
        if [ "$pull_attempt" -gt "$max_pull_attempts" ]; then
            log "Base image unavailable after ${max_pull_attempts} attempts: ${BASE_IMAGE:-$DEFAULT_BASE_IMAGE}"
            log "This is a Docker Hub/network problem. Retry later or use SKIP_BUILD=1 if a local runner image already exists."
            exit 1
        fi

        run_with_heartbeat \
            "pulling base image attempt ${pull_attempt}/${max_pull_attempts}: ${BASE_IMAGE:-$DEFAULT_BASE_IMAGE}" \
            docker pull "${BASE_IMAGE:-$DEFAULT_BASE_IMAGE}" || true

        pull_attempt=$((pull_attempt + 1))
    done
fi

log "Build context size before .dockerignore"
du -sh .

log "Required HLS media size"
du -sh backend/hls

run_with_heartbeat \
    "stopping old Docker research containers" \
    docker compose down --remove-orphans --volumes

log "Removing generated research outputs"
rm -rf \
    backend/experiments/results \
    backend/experiments/artifacts \
    backend/final_results

mkdir -p \
    backend/experiments/results \
    backend/experiments/artifacts \
    backend/final_results

log "Output directories recreated"

if [ "${SKIP_BUILD:-0}" = "1" ]; then
    log "Skipping Docker build and using the existing local adaptive-ml-runner image"
else
    log "Docker build context sent to daemon is expected to include backend/hls for real playback"

    BUILD_PULL_FLAG=""

    if [ "${PULL_BASE:-0}" = "1" ]; then
        BUILD_PULL_FLAG="--pull"
    fi

    run_with_heartbeat \
        "building Docker image from zero without cache" \
        env DOCKER_BUILDKIT=0 docker compose build \
        --no-cache \
        $BUILD_PULL_FLAG \
        adaptive-ml-runner
fi

if [ "${RUN_WITH_COMPOSE_UP:-0}" = "1" ]; then
    run_foreground \
        "running deterministic Docker tests and writing JSON result files" \
        docker compose up \
        --force-recreate \
        --renew-anon-volumes \
        --no-build \
        --abort-on-container-exit \
        --exit-code-from adaptive-ml-runner \
        adaptive-ml-runner
else
    run_foreground \
        "running deterministic Docker tests and writing JSON result files" \
        docker compose run \
        --rm \
        --service-ports \
        adaptive-ml-runner
fi

if [ "${ARCHIVE_FINAL_RESULTS:-1}" = "1" ]; then
    stamp=$(date -u '+%Y%m%d_%H%M%S')
    safe_profiles=$(
        printf '%s' "${NETWORK_PROFILES:-default}" |
        tr ', /' '___' |
        tr -cd 'A-Za-z0-9_.-'
    )
    safe_seeds=$(
        printf '%s' "${TRACE_SEEDS:-42}" |
        tr ', /' '___' |
        tr -cd 'A-Za-z0-9_.-'
    )
    archive_dir="backend/final_results_archive/${stamp}_${safe_profiles}_seeds_${safe_seeds}"

    mkdir -p "$archive_dir"

    if find backend/final_results -maxdepth 1 -type f -name '*.json' | grep -q .; then
        cp -p backend/final_results/*.json "$archive_dir"/

        cat > "$archive_dir/run_manifest.json" <<EOF
{
  "archived_at_utc": "${stamp}",
  "source_dir": "backend/final_results",
  "network_profiles": "${NETWORK_PROFILES:-default}",
  "algorithms": "${ALGORITHMS:-default}",
  "trace_seeds": "${TRACE_SEEDS:-42}",
  "max_rounds": "${MAX_ROUNDS:-3}",
  "run_duration_sec": "${RUN_DURATION_SEC:-0}",
  "warmup_seconds": "${WARMUP_SECONDS:-5}",
  "qoe_note": "Archived automatically by scripts/run_research_from_zero.sh after Docker experiment completion."
}
EOF

        log "Archived final result JSONs to $archive_dir"
    else
        log "No JSON files found in backend/final_results; archive skipped"
    fi
fi

log "Research suite finished"
