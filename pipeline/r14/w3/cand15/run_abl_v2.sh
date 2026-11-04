#!/bin/bash
# usage: run_abl_v2.sh K  (shard K of 2): ablation cells of the srch anchor on SEL, v2 mode.  Resumable.
cd "$(dirname "$0")"
A=srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2
python3 -I run_screen.py --v2 --list sel --variants ${A}_abhm,${A}_abhmsp,${A}_aba1,${A}_aball --shard $1/2
echo ALLDONE $1
