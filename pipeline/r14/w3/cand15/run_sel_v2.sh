#!/bin/bash
# usage: run_sel_v2.sh K   (shard K of 3).  Comparators first, then the 6 named ML cells + 8 L5 cells.  Resumable.
cd "$(dirname "$0")"
K=$1
python3 -I run_screen.py --v2 --list sel --variants comparators --shard $K/3
python3 -I run_screen.py --v2 --list sel --variants variants15_sel_v2.json --shard $K/3
echo ALLDONE $K
