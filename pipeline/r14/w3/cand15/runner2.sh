#!/bin/bash
# Audit-1 scale-out runner.  usage: runner2.sh K VARIANTS_JSON [N=16] [SEEDS]
#   runner K of 4 runs shards 4K..4K+3 of N (4 processes); SEEDS e.g. 0,1,2,3,4 for 5-seed cells (rows to runs/sel_v2ms), else 1 seed (runs/sel_v2).
# Needs: export R15_SELNPZ=<sel_windows.npz of branch r14-w3-data2>; /home/user/fc-abr-fable = origin/claude/r14-fable; /home/user/fc-abr = origin/main.
set -e
cd "$(dirname "$0")"
K=$1; V=$2; N=${3:-16}; SD=${4:-}
mkdir -p logs
env -u R15_PLAN_K -u R15_FC_DIR -u R15_RQ_MAP -u R15_RUNS_TAG python3 -I runner_check.py      # the check replays the stored K=50 g8c pick rows
for j in 0 1 2 3; do
  s=$((4*K+j))
  setsid nohup nice python3 -I run_screen.py --v2 ${R15_IMOD:+--imod} --list sel --variants "$V" --shard $s/$N ${SD:+--seeds $SD} > logs/r2_$s.log 2>&1 < /dev/null &
done
echo "launched shards $((4*K))..$((4*K+3)) of $N"
