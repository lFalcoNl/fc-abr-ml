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

# Deploy THIS run's graph and contract into the player, and refuse to run on a
# mismatch. The checked-in browser contract was a 32-feature build from an
# earlier generation while the current schema has 34, so without this the
# campaign would have silently produced results for a different controller.
say "deploying the run's ONNX and contract into the player"
[ -f "$ART/abr.onnx" ] || { say "BLOCKER: $ART/abr.onnx missing; run the export first"; exit 1; }
[ -f "$ART/contract.json" ] || { say "BLOCKER: $ART/contract.json missing"; exit 1; }
$PY - "$ART" <<'PY' | tee -a "$LOG"
import json, shutil, sys
from pathlib import Path
art = Path(sys.argv[1]); dst = Path("../frontend/public/models")
contract = json.loads((art / "contract.json").read_text())
want = contract["features"]["n_features"]
sys.path.insert(0, "src")
from abr.features.schema import N_FEATURES
if want != N_FEATURES:
    raise SystemExit(f"BLOCKER: contract says {want} features, schema has {N_FEATURES}")

# The player does not read schema.py. It imports featuresGenerated.js, which is
# GENERATED from schema.py and has to be regenerated when the schema moves. It was
# not: the schema went to 34 in v4, the served module stayed at 32, and the campaign
# got as far as building the image and launching Chromium before failing at policy
# init with "contract/features mismatch: 34 vs 32". Checking the served module here
# turns that into a refusal before the build.
from abr.features.codegen_js import generate_js
served = Path("../frontend/public/abr/featuresGenerated.js")
if not served.exists():
    raise SystemExit(f"BLOCKER: the player's feature module is missing at {served}")
if served.read_text(encoding="utf-8") != generate_js():
    raise SystemExit(
        "BLOCKER: ../frontend/public/abr/featuresGenerated.js is stale against "
        "schema.py; regenerate it with\n"
        "  PYTHONPATH=src ../.venv-ml/bin/python -m abr.features.codegen_js "
        "../frontend/public/abr/featuresGenerated.js")

# Two of the 34 inputs are the next segment's real size and its nominal ratio, which
# the player can only know from the manifest the contract carries. An empty list here
# means the browser would feed the model zeros for both while the simulator trained on
# real VBR sizes, so the two substrates would run different inputs.
if not contract["ladder"].get("real_sizes_kbit"):
    raise SystemExit("BLOCKER: contract carries no real_sizes_kbit; re-export it so "
                     "the player sees the same segment sizes the simulator trained on")

shutil.copy(art / "abr.onnx", dst / "fcabr_v22.onnx")
shutil.copy(art / "contract.json", dst / "fcabr_v22_contract.json")
print(f"  deployed {want}-feature graph and contract from {art}")
PY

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

# The full paper roster, in the real player. Both learned baselines now run their
# EXPORTED networks here (pensieve_trained, comyco_trained), not the weights-free
# re-implementation in pensievePolicy.js, which is a different controller and must
# never carry the same name; and fcabr_safe is the same certificate class with the
# graph withheld, which is exactly how the ablation is built in abr/cli.py.
#
# hybrid_buffer_throughput is deliberately NOT here. It is not one of the paper's six
# baselines, and in the previous campaign it held 400 kbps with the buffer at its 15 s
# cap on a 40 Mbps link, which its own BBA thresholds contradict. Reporting a win over
# it in that state would be a win over a broken controller.
ALGOS=${ALGOS:-fcabr_v22,fcabr_safe,pensieve_trained,comyco_trained,ewma_throughput,bola,robust_mpc}

say "launching the campaign (this is long; follow $LOG)"
cd ..
# Remove any container from an earlier attempt before starting. `docker compose up`
# reuses an existing container when the compose CONFIG is unchanged, and the code
# this campaign validates arrives through bind mounts, not the config: a run was
# silently reattached to a container started before a player fix, so the log showed
# "Attaching to" and replayed the OLD failure while reporting it as this run's. The
# campaign must always evaluate the code on disk right now.
docker compose down --remove-orphans -t 5 >/dev/null 2>&1 || true
# Name the service. `docker compose up` with no service starts EVERY service,
# which here means ml-tools as well: a one-shot container with restart "no" whose
# exit, under --abort-on-container-exit, tears down the player mid-campaign. It
# also made the build ship the whole repo twice as build context, over 5 GB, for
# an image the campaign never uses.
SKIP_BUILD=1 SKIP_TRACE_GEN=1 \
  ALGORITHMS="$ALGOS" \
  NETWORK_PROFILES="$PROFILES" \
  TRACE_SEEDS="$SEEDS" \
  MAX_ROUNDS=${MAX_ROUNDS:-1} \
  EXPERIMENT_DURATION_SEC=${EXPERIMENT_DURATION_SEC:-240} \
  GENERATE_TEACHERS=0 \
  docker compose up --force-recreate --abort-on-container-exit adaptive-ml-runner 2>&1 | tee -a "abr_v2/$LOG"

say "campaign finished; results under backend/final_results"
