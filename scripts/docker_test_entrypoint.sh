#!/usr/bin/env sh
set -eu

log() {
    printf '[container %s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

if [ "${SKIP_TRACE_GEN:-0}" = "1" ]; then
    log "stage 1/5 SKIP_TRACE_GEN=1 - using pre-installed traces in traces/generated (e.g. real held-out suite); no wipe/regen/validation"
else
    log "stage 1/5 generating deterministic traces"
    rm -rf /app/backend/experiments/traces/generated
    mkdir -p /app/backend/experiments/traces/generated
    python3 /app/backend/experiments/traces/generate_traces.py \
        --output-root /app/backend/experiments/traces/generated \
        --seeds "${TRACE_SEEDS:-42}" \
        --duration "${EXPERIMENT_DURATION_SEC:-120}"
    python3 /app/backend/experiments/traces/validate_traces.py \
        --root /app/backend/experiments/traces/generated \
        --duration "${EXPERIMENT_DURATION_SEC:-120}"
fi

log "stage 2/5 starting backend"
cd /app/backend
node server.js &

log "stage 3/5 waiting for backend health"
until curl -fsS http://localhost:4000/health >/dev/null; do
    log "backend not healthy yet; sleeping"
    sleep 1
done

DEFAULT_ALGORITHMS="ewma_throughput,hybrid_buffer_throughput,advanced_full"

case ",${ALGORITHMS:-$DEFAULT_ALGORITHMS}," in
    *,advanced,*|*,advanced_full,*|*,advanced_basic,*|*,advanced_telemetry,*|*,advanced_teacher,*|*,advanced_action_value,*)
        log "stage 3b/5 validating browser ML model contract for advanced"
        node /app/scripts/validate_frontend_model_contract.js \
            /app/frontend/public/models/v1
        ;;
    *)
        log "stage 3b/5 advanced not selected; skipping browser ML model contract check"
        ;;
esac

log "stage 4/5 running automated browser ABR tests"
log "profiles=${NETWORK_PROFILES:-default}, algorithms=${ALGORITHMS:-$DEFAULT_ALGORITHMS}, seeds=${TRACE_SEEDS:-42}, rounds=${MAX_ROUNDS:-3}, run_duration=${RUN_DURATION_SEC:-0}"
node /app/backend/experiments/researchRunner.js

log "stage 5/5 comparing generated JSON result files"
node /app/scripts/validate_result_files.js /app/backend/final_results
node /app/backend/experiments/compareResults.js

if [ "${REQUIRE_PUBLICATION_EVIDENCE:-0}" = "1" ]; then
    node /app/scripts/validate_publication_evidence.js \
        /app/backend/final_results
fi

log "Docker test pipeline complete. JSON files are in /app/backend/final_results and /app/backend/experiments/results"
