#!/bin/bash
# Sharded f100 stages on a runner (coordinator 14:02Z).  Needs the lc runner setup (fable/main worktrees, train6_lc at the fable CACHE path, pip).
#   lc_shard_runner.sh bank TAG ROUND K N BRANCH          build bank shard K of N, push bank/TAG_ROUND_kKK_* to BRANCH
#   lc_shard_runner.sh train TAG SEED WHAT BRANCH SRCS    fetch bank chunks (and the r1 s0 net for nothing else) from the comma-separated branches SRCS,
#                                                         train (WHAT r1|final), push models/TAG/* of this seed to BRANCH
set -e
cd "$(dirname "$0")"
LC=$(pwd); ROOT=$(cd ../../../../.. && pwd)
mode=$1; shift
if [ "$mode" = bank ]; then
  TAG=$1; RND=$2; K=$3; N=$4; B=$5
  if [ "$RND" = r2 ]; then (cd $ROOT && git fetch -q origin ${R1S0_BRANCH:-r14-w3-lcm-r1s0} && git checkout origin/${R1S0_BRANCH:-r14-w3-lcm-r1s0} -- pipeline/r14/w3/progF/lc/models/$TAG/rc8_${TAG}r1_s0.pt); fi
  (cd /home/user/fc-abr-fable/abr_v2 && WORKERS=4 python3 -I $LC/lc_shard.py bank $TAG $RND $K $N)
  files=$(ls bank/${TAG}_${RND}_k$(printf %02d $K)_c*.npz)
else
  TAG=$1; SEED=$2; WHAT=$3; B=$4; SRCS=$5
  cd $ROOT
  if [ -n "$R15_STREAM" ]; then SRCS_SKIP=1; fi
  [ -n "$SRCS_SKIP" ] || for s in ${SRCS//,/ }; do
    git fetch -q origin $s
    git checkout origin/$s -- $(git ls-tree -r --name-only origin/$s | grep -E "progF/lc/bank/${TAG}_r[12]_k[0-9]+_c[0-9]+\.npz$")
  done
  cd $LC
  (cd /home/user/fc-abr-fable/abr_v2 && TORCH_THREADS=4 ${R15_STREAM:+env R15_BANK_SRCS=$SRCS} python3 -I $LC/lc_shard.py train $TAG $SEED $WHAT)
  rm -f bank/_${TAG}_r*_merged.npz bank/_${TAG}_*_sub.npz
  if [ "$WHAT" = r1 ]; then files="models/$TAG/rc8_${TAG}r1_s$SEED.pt models/$TAG/train_${TAG}r1_s$SEED.json"; else files="models/$TAG/rc8_${TAG}_s$SEED.pt models/$TAG/rc8_lc_s$SEED.pt models/$TAG/train_${TAG}_s$SEED.json"; fi
fi
cd $ROOT
if [ "$(git branch --show-current)" != "$B" ]; then git checkout -q -b $B; fi
git reset -q
for f in $files; do git add -f pipeline/r14/w3/progF/lc/$f; done
git commit -q -m "lc shard: $mode $* " || true
for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
git log --oneline -1
echo SHARD_DONE
