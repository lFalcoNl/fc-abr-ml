#!/bin/bash
# Score the validation-chosen v7 run on held-out data, ONCE, after the choice is made.
# Usage: ./scripts_chain_v7.sh artifacts/v7_hNN
set -u
cd "$(dirname "$0")"
ART=${1:?usage: scripts_chain_v7.sh <chosen artifacts dir>}
PY="../.venv-ml/bin/python"
export PYTHONPATH=src
LOG="$ART/chain.log"
: > "$LOG"
say() { echo "[chain-v7 $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }

[ -f "$ART/model.pt" ] || { say "ABORT: no model in $ART"; exit 1; }
say "chosen run: $ART ($(grep -o '"teacher_horizon": [0-9]*' $ART/train_meta.json))"
say "exporting ONNX through the parity gate"
$PY -m abr.cli --artifacts "$ART" export >> "$LOG" 2>&1 && say "export OK" || { say "export FAILED"; exit 1; }
say "scoring both substrates on HELD-OUT data"
$PY scripts_report_both.py "$ART" >> "$LOG" 2>&1 && say "report written" || { say "report FAILED"; exit 1; }
$PY scripts_per_episode.py "$ART" >> "$LOG" 2>&1 && say "per-episode written"
$PY scripts_probe_horizon.py "$ART/model.pt" > "$ART/horizon_probe.txt" 2>&1 && say "premise probe written"
say "done"
