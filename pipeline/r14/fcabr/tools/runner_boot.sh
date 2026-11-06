#!/bin/bash
# Runner boot (PIPELINE_SPEED A5): preflight, resumable stages, push with DONE marker.  usage: runner_boot.sh PLAN.json K N
# Run from the directory the plan's paths are relative to (normally the experimental stack's cand15/).
set -euo pipefail
FCABR="$(cd "$(dirname "$0")/.." && pwd)"
PYTHONPATH="$FCABR${PYTHONPATH:+:$PYTHONPATH}" exec python3 -m fcabr.pipeline.boot "$@"
