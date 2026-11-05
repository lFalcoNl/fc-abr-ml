#!/bin/bash
# Held-out-instance re-check (LEDGER ce250e50): rescore CELL's 5-instance rows, merge pick + CELL with --heldout, score raw+sym, MS report.
# usage: ho_report.sh TAG PICK CELL
set -e
cd "$(dirname "$0")"
TAG=$1; P=$2; W=$3
python3 -I rescore_main_keys.py runs/sel_v2ms "$W" > logs/ho_${TAG}_rm.log 2>&1
for k in 0 1 2 3; do python3 -I rescore_v4.py runs/sel_v2ms $k/4 "$W" > logs/ho_${TAG}_v4_$k.log 2>&1 & done; wait
python3 -I merge_seeds.py sel 0,1,2,3,4 --bola-fix --heldout --out=sel_v2msho > logs/ho_${TAG}_merge.log 2>&1
python3 -I score_screen.py --list sel --rows sel_v2msho --calibrated rawsym --only "$P,$W" > logs/ho_${TAG}_score.log 2>&1
python3 -I ms_report.py "$TAG" "$P" "$W" sel_v2msho
echo HO_DONE
