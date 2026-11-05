#!/bin/bash
# Audit-2 round-2 scoring (LEDGER e6db7acc).  Rows: 5-instance cells in runs/sel_v2ms (r2a, r2b; the pick from ms1), D1 1-instance (i mod 5) cells in
# runs/sel_v2 (d1_*).  Registered estimator: merge_seeds --imod -> runs/sel_v2msimod (+ D1 rows, already imod); descriptive: seed-mean -> runs/sel_v2msavg.
# usage: r2_report.sh TAG      (writes results/sel_v2msimod/{MS_TAG.md,FRONTIER_TAG.md,STALL_TAG.md}, results/sel_v2msavg/MS_TAG.md)
set -e
cd "$(dirname "$0")"
TAG=$1
P=srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2
CELLS=$(python3 -c "import json;print(','.join(v['name'] for f in ('variants15_r2a.json','variants15_r2b.json') for v in json.load(open(f))['variants']))")
D1=$(python3 -c "print(','.join(f'd1_l{L}_blend{w}' for w in (0.25,0.5,0.75) for L in (40,80,160)))")
F80=${P/srch_l40/srch_l80}; F160=${P/srch_l40/srch_l160}
python3 -I rescore_main_keys.py runs/sel_v2ms "$CELLS" > logs/r2_${TAG}_rm.log 2>&1
python3 -I rescore_main_keys.py runs/sel_v2 "$D1" >> logs/r2_${TAG}_rm.log 2>&1
for k in 0 1 2 3; do python3 -I rescore_v4.py runs/sel_v2ms $k/4 "$CELLS" > logs/r2_${TAG}_v4_$k.log 2>&1 & done; wait
python3 -I rescore_v4.py runs/sel_v2 0/1 "$D1" > logs/r2_${TAG}_v4d1.log 2>&1
python3 -I merge_seeds.py sel 0,1,2,3,4 --bola-fix --imod --out=sel_v2msimod > logs/r2_${TAG}_merge_imod.log 2>&1
python3 -I merge_seeds.py sel 0,1,2,3,4 --bola-fix > logs/r2_${TAG}_merge_mean.log 2>&1
for k in ${D1//,/ }; do cat runs/sel_v2/$k.s*of16.jsonl > runs/sel_v2msimod/$k.jsonl; done
python3 -I score_screen.py --list sel --rows sel_v2msimod --calibrated rawsym --only "$P,$CELLS,$D1" > logs/r2_${TAG}_score_imod.log 2>&1
python3 -I score_screen.py --list sel --rows sel_v2msavg --calibrated rawsym --only "$P,$CELLS" > logs/r2_${TAG}_score_mean.log 2>&1
python3 -I ms_report.py "$TAG" "$P" "$CELLS" sel_v2msimod > /dev/null
python3 -I ms_report.py "$TAG" "$P" "$CELLS" sel_v2msavg > /dev/null
python3 -I r2_frontier.py sel_v2msimod "$P,$F80,$F160" "${CELLS/$F80,$F160,/},$D1" > results/sel_v2msimod/FRONTIER_${TAG}.md
python3 -I stall_split.py sel_v2ms "$P,$CELLS" > results/sel_v2msimod/STALL_${TAG}.md
echo R2_DONE
