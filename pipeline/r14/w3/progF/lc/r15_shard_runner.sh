#!/bin/bash
# R15-0 sharded forecaster stages (LEDGER R15-0).  Same as lc_shard_runner.sh, after building the extended train6 file (train6 lc-zeroed + train15x,
# pipeline/r15/load15x.py from origin/claude/r15-data, sha256-verified chunks) and pointing the fable CACHE windows6_train6.npz at it.
# Needs: /home/user/train6_lc.npz (sha 4b888d3e...), fable worktree, pip deps, itu-p1203 (runner_p1203.sh).
#   r15_shard_runner.sh bank r150 ROUND K N BRANCH | train r150 SEED WHAT BRANCH SRCS
set -e
cd "$(dirname "$0")"
LC=$(pwd); ROOT=$(cd ../../../../.. && pwd)
EXT=/home/user/train6_ext.npz
if [ ! -f $EXT ]; then
  cd $ROOT
  git fetch -q origin claude/r15-data
  [ -d /home/user/fc-abr-r15 ] || git worktree add --detach /home/user/fc-abr-r15 origin/claude/r15-data
  cd /home/user/fc-abr-r15/pipeline/r15
  python3 -I load15x.py fetch /home/user/r15x
  python3 -I load15x.py extend /home/user/train6_lc.npz /home/user/r15x $EXT.tmp.npz
  mv $EXT.tmp.npz $EXT
  rm -rf /home/user/r15x
fi
echo "EXT_SHA $(sha256sum $EXT | cut -c1-16)"
mkdir -p /home/user/fc-abr-fable/datasets/puffer
ln -sf $EXT /home/user/fc-abr-fable/datasets/puffer/windows6_train6.npz
cd $LC
exec ./lc_shard_runner.sh "$@"
