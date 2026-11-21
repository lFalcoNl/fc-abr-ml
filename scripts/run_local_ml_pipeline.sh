#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="${PYTHON:-$ROOT/ml/.venv/bin/python}"

SEEDS="${TRACE_SEEDS:-42,7,123,999}"
DURATION="${TRACE_DURATION_SEC:-120}"
RESULTS_DIRS_VALUE="${RESULTS_DIRS:-../backend/teacher_results}"

THREADS="${TORCH_NUM_THREADS:-8}"
EPOCHS_VALUE="${EPOCHS:-80}"
MINIBATCH_VALUE="${MINIBATCH:-1024}"
PPO_UPDATES_VALUE="${PPO_UPDATES:-2}"
PATIENCE_VALUE="${PATIENCE:-14}"

export OMP_NUM_THREADS="${OMP_NUM_THREADS:-$THREADS}"
export MKL_NUM_THREADS="${MKL_NUM_THREADS:-$THREADS}"
export VECLIB_MAXIMUM_THREADS="${VECLIB_MAXIMUM_THREADS:-$THREADS}"
export NUMEXPR_NUM_THREADS="${NUMEXPR_NUM_THREADS:-$THREADS}"
export TORCH_NUM_THREADS="$THREADS"

log() {
    printf '\n[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

require_local_python() {
    if [[ ! -x "$PY" ]]; then
        echo "ERROR: local Python not found or not executable: $PY" >&2
        echo "Create the local venv first, or pass PYTHON=/path/to/python." >&2
        exit 1
    fi
    "$PY" - <<'PY'
import platform
import sys
import numpy
import torch
print(f"python={sys.executable}")
print(f"version={sys.version.split()[0]} arch={platform.machine()}")
print(f"numpy={numpy.__version__}")
print(f"torch={torch.__version__}")
print(f"cuda={torch.cuda.is_available()}")
print(f"mps={torch.backends.mps.is_available() if hasattr(torch.backends, 'mps') else False}")
print(f"threads={torch.get_num_threads()}")
PY
}

generate_traces() {
    log "Generating deterministic traces locally for seeds=$SEEDS duration=${DURATION}s"
    cd "$ROOT"
    "$PY" backend/experiments/traces/generate_traces.py \
        --seeds "$SEEDS" \
        --duration "$DURATION"
    "$PY" backend/experiments/traces/validate_traces.py \
        --root backend/experiments/traces/generated \
        --duration "$DURATION"
}

generate_teachers() {
    log "Generating teacher trajectories locally"
    cd "$ROOT"
    "$PY" ml/generate_teacher_trajectories.py \
        --traces-root backend/experiments/traces/generated \
        --output-dir backend/teacher_results \
        --seeds "$SEEDS" \
        --clean
}

build_dataset() {
    log "Building dataset locally from RESULTS_DIRS=$RESULTS_DIRS_VALUE"
    cd "$ROOT/ml"
    RESULTS_DIRS="$RESULTS_DIRS_VALUE" "$PY" dataset_builder.py
}

train_model() {
    log "Training locally: device=${TRAIN_DEVICE:-cpu} epochs=$EPOCHS_VALUE minibatch=$MINIBATCH_VALUE ppo_updates=$PPO_UPDATES_VALUE patience=$PATIENCE_VALUE threads=$THREADS"
    cd "$ROOT/ml"
    TRAIN_DEVICE="${TRAIN_DEVICE:-cpu}" \
    EPOCHS="$EPOCHS_VALUE" \
    MINIBATCH="$MINIBATCH_VALUE" \
    PPO_UPDATES="$PPO_UPDATES_VALUE" \
    PATIENCE="$PATIENCE_VALUE" \
    "$PY" train_models.py
}

validate_model() {
    log "Validating browser and ML pipeline contracts locally"
    cd "$ROOT"
    node scripts/validate_frontend_model_contract.js
    "$PY" scripts/validate_ml_pipeline.py
}

usage() {
    cat <<'EOF'
Usage:
  scripts/run_local_ml_pipeline.sh [stage ...]

Stages:
  env        show local Python/PyTorch environment
  traces     generate and validate deterministic traces
  teachers   generate teacher trajectories
  dataset    build abr_dataset.npz from RESULTS_DIRS
  train      train/export/deploy the model locally
  validate   validate frontend + ML metadata contracts locally
  all        env + traces + teachers + dataset + train + validate

Useful environment variables:
  TRACE_SEEDS=42,7,123,999
  TRACE_DURATION_SEC=120
  RESULTS_DIRS=../backend/teacher_results
  TRAIN_DEVICE=cpu
  TORCH_NUM_THREADS=8
  EPOCHS=80
  MINIBATCH=1024
  PPO_UPDATES=2
  PATIENCE=14
  PYTHON=/absolute/path/to/python
EOF
}

if [[ $# -eq 0 ]]; then
    usage
    exit 0
fi

for stage in "$@"; do
    case "$stage" in
        env)
            require_local_python
            ;;
        traces)
            require_local_python
            generate_traces
            ;;
        teachers)
            require_local_python
            generate_teachers
            ;;
        dataset)
            require_local_python
            build_dataset
            ;;
        train)
            require_local_python
            train_model
            ;;
        validate)
            require_local_python
            validate_model
            ;;
        all)
            require_local_python
            generate_traces
            generate_teachers
            build_dataset
            train_model
            validate_model
            ;;
        -h|--help|help)
            usage
            ;;
        *)
            echo "ERROR: unknown stage: $stage" >&2
            usage >&2
            exit 1
            ;;
    esac
done
