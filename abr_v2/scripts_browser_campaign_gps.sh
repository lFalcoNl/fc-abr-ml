#!/bin/bash
# AUDITED real-player campaign on the 10 GPS scenarios (evidence/gps_scenarios, eb0711a).
#
# Real player: Chromium + HLS.js fetching real encoded segments over real HTTP, its own scheduler,
# inference latency paid in the loop. Network conditions are REPLAYED from the measured recordings
# (bandwidth only; the other channels are constants). Not a live network. Real-time playback, so
# the simulator's former no-wait bug cannot occur here.
#
# Gates (the run refuses to start otherwise):
#   1. classics parity      evidence/browser_audit/classics_parity.json         verdict PASS
#   2. learned inputs       evidence/browser_audit/learned_inputs_parity.json   verdict PASS
#   3. FC-ABR decision layer evidence/browser_audit/fcabr_decision_layer_parity.json verdict PASS
#   4. served feature module == generated from schema.py; contract feature count == schema
#   5. staged traces == evidence/browser_audit/staged_traces.json (sha256 of every bandwidth series)
# Then: deploy FC-ABR, hash every served file into the run manifest, force-recreate the container.
#
# Usage: ./scripts_browser_campaign_gps.sh <tag> [seeds, default 0-9] [algorithms]
# Env: PROFILE (real_gps), ROUNDS (1), MANIFEST (evidence/browser_audit/staged_traces.json)
set -euo pipefail
cd "$(dirname "$0")"
TAG=${1:?tag}
SEEDS=${2:-0,1,2,3,4,5,6,7,8,9}
ALGOS=${3:-fcabr_v22,fcabr_safe,ewma_sim,bola_sim,robust_mpc_sim,pensieve_v12,pensieve_v11,comyco_v12}
ART=artifacts/v12_dagger/seed7
OUT=$(pwd)/evidence/browser_audit/$TAG
PROFILE=${PROFILE:-real_gps}
ROUNDS=${ROUNDS:-1}
export MANIFEST=${MANIFEST:-evidence/browser_audit/staged_traces.json}
PY="../.venv-ml/bin/python"
export PYTHONPATH=src:.
mkdir -p "$OUT"
LOG="$OUT/campaign.log"; : > "$LOG"
say() { echo "[browser $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }

docker info >/dev/null 2>&1 || { say "BLOCKER: docker daemon not running"; exit 1; }

say "gate 1-3: parity reports"
for f in classics_parity learned_inputs_parity fcabr_decision_layer_parity; do
  v=$($PY -c "import json;print(json.load(open('evidence/browser_audit/$f.json'))['verdict'])")
  [ "$v" = "PASS" ] || { say "BLOCKER: $f verdict $v"; exit 1; }
  say "  $f: PASS"
done

say "gate 4-5 + deploy FC-ABR ($ART)"
$PY - "$ART" "$OUT" <<'PY' | tee -a "$LOG"
import hashlib, json, shutil, sys
from pathlib import Path
art, out = Path(sys.argv[1]), Path(sys.argv[2])
models, pub = Path("../frontend/public/models"), Path("../frontend/public")
contract = json.loads((art / "contract.json").read_text())
from abr.features.schema import N_FEATURES
from abr.features.codegen_js import generate_js
if contract["features"]["n_features"] != N_FEATURES:
    raise SystemExit("BLOCKER: contract/schema feature count mismatch")
if (pub / "abr/featuresGenerated.js").read_text(encoding="utf-8") != generate_js():
    raise SystemExit("BLOCKER: served featuresGenerated.js is stale")
if not contract["ladder"].get("real_sizes_kbit"):
    raise SystemExit("BLOCKER: contract carries no real segment sizes")
import os
want = json.loads(Path(os.environ["MANIFEST"]).read_text())
for m in want:
    data = json.loads(Path("..", m["file"]).read_text())["data"]
    h = hashlib.sha256(json.dumps([d["bw"] for d in data]).encode()).hexdigest()
    if h != m["sha256_bw"]:
        raise SystemExit(f"BLOCKER: staged trace {m['file']} changed")
print(f"  {len(want)} staged traces match their manifest")
shutil.copy(art / "abr.onnx", models / "fcabr_v22.onnx")
shutil.copy(art / "contract.json", models / "fcabr_v22_contract.json")
served = {}
for p in sorted(list(models.glob("*.onnx")) + list(models.glob("*.json"))
                + list((pub / "abr").glob("*.js")) + list((pub / "js").rglob("*.js"))):
    served[str(p.relative_to(pub))] = hashlib.sha256(p.read_bytes()).hexdigest()
src = {"fcabr_v22.onnx": hashlib.sha256((art / "abr.onnx").read_bytes()).hexdigest()}
assert served["models/fcabr_v22.onnx"] == src["fcabr_v22.onnx"]
(out / "served_files_sha256.json").write_text(json.dumps({"fcabr_source": str(art), "served": served}, indent=1))
print(f"  deployed FC-ABR from {art}; hashed {len(served)} served files")
PY

say "launching: algorithms=$ALGOS seeds=$SEEDS profile=$PROFILE rounds=$ROUNDS"
cd ..
docker compose down --remove-orphans -t 5 >/dev/null 2>&1 || true
SKIP_BUILD=1 SKIP_TRACE_GEN=1 \
  ALGORITHMS="$ALGOS" NETWORK_PROFILES="$PROFILE" TRACE_SEEDS="$SEEDS" \
  MAX_ROUNDS=$ROUNDS EXPERIMENT_DURATION_SEC=${EXPERIMENT_DURATION_SEC:-240} GENERATE_TEACHERS=0 TRAIN_AFTER=0 \
  docker compose up --force-recreate --abort-on-container-exit adaptive-ml-runner 2>&1 | tee -a "$LOG"
say "campaign finished"
