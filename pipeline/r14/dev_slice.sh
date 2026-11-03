#!/bin/sh
# dev_slice.sh EXP K N [WORKERS]: play slice K of N of a resumable R14 dev experiment (EXP = d3 | d4), detached, nice 19.
# Rows go to the experiment's usual results dir; merge the slices' jsonl files per label before scoring.
EXP=$1; K=$2; N=$3; W=${4:-4}
R=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$R/../.." && pwd)
mkdir -p "$R/dev_queue"
case "$EXP" in
  d3) CMD="python $R/exp_comparator_hardening.py --full --go --workers $W" ;;
  d4) CMD="python $R/exp_tcpinfo_planner.py --full --go --workers $W --splits rp9"; export R14_PLAY_ONLY=1 ;;
  *) echo "usage: dev_slice.sh d3|d4 K N [WORKERS]"; exit 2 ;;
esac
cd "$REPO/abr_v2" && R14_SLICE="$K/$N" nohup setsid nice -n 19 $CMD > "$R/dev_queue/${EXP}_slice$K.log" 2>&1 < /dev/null &
echo "started $EXP slice $K/$N (log $R/dev_queue/${EXP}_slice$K.log)"
