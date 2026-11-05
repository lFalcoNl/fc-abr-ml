#!/bin/bash
# Audit-2 D1 information-ladder runner.  usage: runner_d1.sh K [N=16]  -> shards 4K..4K+3 of N of progF/run_d1.py (rows to runs/sel_v2/d1_*).
set -e
cd "$(dirname "$0")"
K=$1; N=${2:-16}
mkdir -p logs
python3 -I runner_check.py
for j in 0 1 2 3; do
  s=$((4*K+j))
  setsid nohup nice python3 -I ../progF/run_d1.py $s/$N > logs/r2_$s.log 2>&1 < /dev/null &
done
echo "launched shards $((4*K))..$((4*K+3)) of $N"
