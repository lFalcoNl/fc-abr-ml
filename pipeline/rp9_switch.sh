#!/bin/sh
# Amendment 5 (AMENDMENT_RP9_5.md): move machine K to the new assignment without losing a window in flight.
# - waits until machine K's shard has just pushed a segment (nothing is in flight then), or until its keeper has
#   stopped (all its old windows played);
# - then stops the keeper and every RP9 process (rp9_kill.py), pulls the branch, checks the locks and starts the keeper
#   again, so the shard runs the new code and also plays the windows the plan moved to machine K.
# Operational only, like rp9_machine_keeper.sh; logs the switch to rp9_ops/mK/interruptions.log.
#
#     setsid nohup sh pipeline/rp9_switch.sh K > /dev/null 2>&1 < /dev/null &      # from the repository root
K=$1
[ -n "$K" ] || { echo "usage: rp9_switch.sh MACHINE"; exit 2; }
R=$(cd "$(dirname "$0")/.." && pwd)
cd "$R" || exit 2
OPS=$R/pipeline/p9_runs/rp9_ops/m$K
BRANCH=$(git branch --show-current)
mkdir -p "$OPS"
keepers() { ps -eo pid,args | awk -v k="$K" '$2 == "sh" && $3 ~ /rp9_machine_keeper\.sh$/ && $4 == k {print $1}'; }
pushed() { git log -1 --format=%H --grep="^RP9 machine $K: its windows below" "origin/$BRANCH"; }
first=$(pushed)
while [ -n "$(keepers)" ] && [ "$(pushed)" = "$first" ]; do sleep 10; done
for p in $(keepers); do kill "$p" 2> /dev/null; done
python3 pipeline/rp9_kill.py > /dev/null 2>&1
flock .git/rp9_git.lock git pull -q --rebase --autostash origin "$BRANCH"
if ! python3 pipeline/lock_rp9.py check > /dev/null 2>&1 || ! grep -q '"moves"' pipeline/p9_runs/rp9_shards.json; then
  echo "$(date -u +%FT%TZ) machine $K: switch to Amendment 5 refused (lock check or plan); keeper NOT restarted" >> "$OPS/interruptions.log"
  exit 1
fi
echo "$(date -u +%FT%TZ) machine $K switched to Amendment 5 (keeper and shard restarted on the new code)" >> "$OPS/interruptions.log"
setsid nohup sh pipeline/rp9_machine_keeper.sh "$K" > /dev/null 2>&1 < /dev/null &
