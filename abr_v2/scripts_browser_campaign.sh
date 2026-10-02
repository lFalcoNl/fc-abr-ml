#!/bin/bash
# Validate the deployed controller in the REAL player on REAL traces.
#
# What this is and is not. The Chromium plus HLS.js testbed is a real player
# over real HTTP against real encoded segments, so it exercises transport
# timing, the player's own scheduler and genuine inference latency. The network
# conditions are REPLAYED from the measured Norway and Belgium recordings, which
# the staging step writes into the testbed's trace layout. That makes this a
# real-player run on real measured conditions, not a run on a live network, and
# the papers must say so in exactly those words.
#
# Usage: ./scripts_browser_campaign.sh <artifacts-dir> [windows-per-dataset]
set -euo pipefail
cd "$(dirname "$0")"
ART=${1:-artifacts/v5}
LIMIT=${2:-4}
PY="../.venv-ml/bin/python"
export PYTHONPATH=src
LOG="$ART/browser_campaign.log"
mkdir -p "$ART"; : > "$LOG"
say() { echo "[browser $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }

command -v docker >/dev/null || { say "BLOCKER: docker not installed"; exit 1; }
docker info >/dev/null 2>&1 || { say "BLOCKER: docker daemon not running (open -a Docker)"; exit 1; }

say "staging real traces into the testbed layout"
$PY scripts_stage_real_traces.py --limit "$LIMIT" | tee -a "$LOG"

PROFILES=$($PY - <<'PY'
from pathlib import Path
d = Path("../backend/experiments/traces/generated")
print(",".join(sorted(p.name for p in d.iterdir() if p.is_dir() and p.name.startswith("real_"))))
PY
)
SEEDS=$(seq -s, 0 $((LIMIT-1)))
say "profiles: $PROFILES"
say "seeds:    $SEEDS"

# The roster the browser can run: the deployed certificate plus the classical
# controllers the player already implements. The learned baselines run in the
# trace-level evaluation, not here, and the papers must not imply otherwise.
ALGOS=${ALGOS:-fcabr_v22,ewma_throughput,hybrid_buffer_throughput}

say "launching the campaign (this is long; follow $LOG)"
cd ..
SKIP_BUILD=1 SKIP_TRACE_GEN=1 \
  ALGORITHMS="$ALGOS" \
  NETWORK_PROFILES="$PROFILES" \
  TRACE_SEEDS="$SEEDS" \
  MAX_ROUNDS=${MAX_ROUNDS:-1} \
  EXPERIMENT_DURATION_SEC=${EXPERIMENT_DURATION_SEC:-240} \
  GENERATE_TEACHERS=0 \
  docker compose up --abort-on-container-exit 2>&1 | tee -a "abr_v2/$LOG"

say "campaign finished; results under backend/final_results"
