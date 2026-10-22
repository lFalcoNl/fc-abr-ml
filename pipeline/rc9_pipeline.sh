#!/bin/bash
# RC-ABR 9 end to end on open data: stall classifier, per-seed caps, dev runs and scores (every step resumable).
#
#     bash pipeline/rc9_pipeline.sh [family]      # family: 9 (stall9, 28000 windows; default) or 8b (stall8b)
#
# Inputs already built by earlier PREREG8 steps: the forecasters (p8_models/rc8_g8c_s*.pt, forecast8.py), the
# transmission-time predictors (p8_models/ttp8_parity_s5..9.npz, ttp8_train.py), the 8000-window stall bank
# (p8_models/stallbank8b.npz, stallnet8.py) and the comparators' dev rows (p8_runs/final8, iter8.py).
# Rule: LEDGER.jsonl P8-RC9-stallnet9-rule. Reads TRAIN, TRAIN-select, dev6 and devcheck only.
set -euo pipefail
FAM=${1:-9}
PIPE=$(cd "$(dirname "$0")" && pwd)
cd "$PIPE/../abr_v2"
CAPS=0.0007,0.001,0.0013,0.00175,0.0023,0.003
TARGET=11.7993                                   # bcal's TRAIN-select QoE (P8-BOLA-seedcal)

if [ "$FAM" = 9 ]; then
  python ../pipeline/stallnet9.py bank           # train6 0..7999 (converted) + 10000..29999
  [ -f ../pipeline/p8_models/stall9_s4.pt ] || python ../pipeline/stallnet9.py train
  python ../pipeline/stallnet9.py eval
fi
python ../pipeline/cal9.py "cand9_bk1_$FAM.json" "c$FAM" --caps "$CAPS"        # TRAIN-select, 5 seeds x 6 caps
python ../pipeline/seedcal8.py --prefix "c$FAM" --caps "$CAPS" --target "$TARGET" --base "cand9_bk1_$FAM.json" \
  --out "cand9_bc$FAM.json"                                                     # per-seed caps
for split in dev6 devcheck; do
  python ../pipeline/iter8.py "bc$FAM" --spec "../pipeline/p8_specs/cand9_bc$FAM.json" --split "$split"
done
python ../pipeline/bola8.py "bc$FAM"
