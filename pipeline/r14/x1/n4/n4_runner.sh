#!/bin/bash
# R14 X1 N4 runner (one Claude Code cloud session = one runner).  Idempotent setup, then one job; pushes only its outputs to its own branch.
#   n4_runner.sh bank r1|r2 K N          -> branch r14-x1-n4b-<rnd>-k<K>   (bank chunks x1/n4/bank/r150n4_<rnd>_kKK_c*.npz)
#   n4_runner.sh train SEED r1|final     -> branch r14-x1-n4b-t<what>-s<SEED> (models x1/n4/models/r150n4/*)
# Inputs: r2 needs the r1 seed-0 net from branch r14-x1-n4b-tr1-s0; train needs every bank branch (fetched here).
set -e
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd); X=$ROOT/pipeline/r14/x1/n4
cd $ROOT; git fetch -q origin claude/r14-x1
git config user.email >/dev/null || git config user.email noreply@anthropic.com; git config user.name >/dev/null || git config user.name x1-n4-runner
# ---- setup
for i in 1 2 3 4 5 6; do python3 -c "import torch, scipy" 2>/dev/null && break; python3 -m pip install -q --no-cache-dir --timeout 60 --retries 20 torch scipy numpy || sleep $((20*i)); done
python3 -c "import torch, scipy" || { echo "torch install Error"; exit 1; }
python3 -c "import itu_p1203" 2>/dev/null || (git show origin/claude/r14-x1:pipeline/r14/w3/cand15/runner_p1203.sh > /tmp/runner_p1203.sh && bash /tmp/runner_p1203.sh >/dev/null)
if [ ! -d /home/user/fc-abr-fable ]; then
  git fetch -q origin claude/r14-fable
  git worktree add --no-checkout /home/user/fc-abr-fable origin/claude/r14-fable >/dev/null
  (cd /home/user/fc-abr-fable && git sparse-checkout set --no-cone '/*' '!/_work/' '!/backend/' '!/realplayer/' '!/pipeline/*_runs/' '/pipeline/*_runs/*.json' '!/abr_v2/*' '/abr_v2/src/' '/abr_v2/*.py' '/abr_v2/*.toml' '!/archive/' '!/paper*/' '!/scopus/' '!/frontend/' && git checkout -q)
fi
EXT=/home/user/train6_ext.npz
if [ ! -f $EXT ]; then
  git fetch -q origin r14-w3-data3 claude/r15-data
  git show origin/r14-w3-data3:windows6_train6_lc.npz > /home/user/train6_lc.npz
  [ -d /home/user/fc-abr-r15 ] || (git worktree add --no-checkout --detach /home/user/fc-abr-r15 origin/claude/r15-data >/dev/null && cd /home/user/fc-abr-r15 && git sparse-checkout set --no-cone '/pipeline/r15/' && git checkout -q)
  (cd /home/user/fc-abr-r15/pipeline/r15 && python3 -I load15x.py fetch /home/user/r15x >/dev/null && python3 -I load15x.py extend /home/user/train6_lc.npz /home/user/r15x $EXT.tmp.npz >/dev/null)
  mv $EXT.tmp.npz $EXT; rm -rf /home/user/r15x /home/user/train6_lc.npz
fi
sha256sum $EXT | grep -q '^c34505cd0393ea16' || { echo "EXT sha mismatch"; exit 1; }
(cd /home/user/fc-abr-fable && git sparse-checkout add '/_work/scopus/pensieve/' && git checkout -q 2>/dev/null; true)    # real segment sizes (Config().ladder)
(cd /home/user/fc-abr-fable/abr_v2 && python3 -I -c "import sys; sys.path.insert(0,'src'); from abr.config import Config; assert Config().ladder.real_sizes, 'real sizes missing'") || { echo "real sizes Error"; exit 1; }
mkdir -p /home/user/fc-abr-fable/datasets/puffer && ln -sf $EXT /home/user/fc-abr-fable/datasets/puffer/windows6_train6.npz
echo SETUP_OK
# ---- job
mode=$1; shift
if [ "$mode" = bank ]; then
  RND=$1; K=$2; N=$3; B=r14-x1-n4b-$RND-k$K
  if [ "$RND" = r2 ]; then     # pre-warmed runner: wait until the round-1 seed-0 net is pushed
    until git fetch -q origin r14-x1-n4b-tr1-s0 2>/dev/null && git cat-file -e origin/r14-x1-n4b-tr1-s0:pipeline/r14/x1/n4/models/r150n4/rc8_r150n4r1_s0.pt 2>/dev/null; do sleep 120; done
    git checkout origin/r14-x1-n4b-tr1-s0 -- pipeline/r14/x1/n4/models/r150n4/rc8_r150n4r1_s0.pt
  fi
  rm -f $X/bank/r150n4_${RND}_k$(printf %02d $K)_c*.npz
  (cd /home/user/fc-abr-fable/abr_v2 && WORKERS=$(nproc) python3 -I $X/n4_shard.py bank r150n4 $RND $K $N)
  files=$(cd $ROOT && ls pipeline/r14/x1/n4/bank/r150n4_${RND}_k$(printf %02d $K)_c*.npz)
else
  SEED=$1; WHAT=$2; B=r14-x1-n4b-t$WHAT-s$SEED
  SRCS=${N4_R1_SRCS:-$(for k in $(seq 0 15); do printf "r14-x1-n4b-r1-k%d," $k; done)}     # N4_R1_SRCS: explicit verified r1 shard branches
  if [ "$WHAT" = final ]; then        # pre-warmed trainer: wait for all 8 r2 shards
    for k in $(seq 0 7); do
      until git fetch -q origin r14-x1-n4b-r2-k$k 2>/dev/null && git ls-tree -r --name-only origin/r14-x1-n4b-r2-k$k | grep -q "x1/n4/bank/r150n4_r2_k0${k}_c00.npz"; do sleep 120; done
    done
    SRCS=${SRCS%,},$(for k in $(seq 0 7); do printf "r14-x1-n4b-r2-k%d," $k; done)
  fi
  (cd /home/user/fc-abr-fable/abr_v2 && TORCH_THREADS=$(nproc) python3 -I $X/n4_shard.py train r150n4 $SEED $WHAT ${SRCS%,})
  rm -f $X/bank/_r150n4_*
  if [ "$WHAT" = r1 ]; then files="pipeline/r14/x1/n4/models/r150n4/rc8_r150n4r1_s$SEED.pt pipeline/r14/x1/n4/models/r150n4/train_r150n4r1_s$SEED.json"
  else files="pipeline/r14/x1/n4/models/r150n4/rc8_r150n4_s$SEED.pt pipeline/r14/x1/n4/models/r150n4/rc8_lc_s$SEED.pt pipeline/r14/x1/n4/models/r150n4/train_r150n4_s$SEED.json"; fi
fi
cd $ROOT; git fetch -q origin claude/r14-x1
git checkout -q -B $B
git reset -q
for f in $files; do git add -f $f; done
git commit -q -m "x1 n4 runner: $mode $*" || true
for i in 1 2 3 4; do git push -q -f -u origin $B && break; sleep $((2**i)); done
git log --oneline -1
echo SHARD_DONE
