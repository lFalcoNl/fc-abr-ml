#!/bin/bash
# R16 fit-queue runner (LEDGER 'R16 browser-fidelity sim', parallel evaluation): polls origin/claude/r14-w3 pipeline/r14/w3/r16/fitq/*.json, takes the jobs
# with cksum(name) % N == K, runs the ML arm of each (4 shards, run_screen2 --fidelity <job profile>, windows from the calib300 npz of branch
# r16-w3-calibdata, sha-checked) and appends the rows to branch r16-fitq-K (plumbing commit; the working tree stays on its checkout).
# Stops when fitq/STOP exists.   bash pipeline/r14/w3/r16/fitq_runner.sh K N
set -uo pipefail
K=$1; N=$2
W3=$(cd "$(dirname "$0")/.." && pwd); ROOT=$(cd "$W3/../../.." && pwd); C=$W3/cand15
cd "$ROOT"
git fetch -q origin c505f86f 87099187 ba7aae4c 2>/dev/null || git fetch -q origin
[ -d /home/user/fc-abr ] || git worktree add -q --detach /home/user/fc-abr c505f86f
[ -d /home/user/fc-abr-fable ] || git worktree add -q --detach /home/user/fc-abr-fable 87099187
[ -d /home/user/fc-abr-w6 ] || git worktree add -q --detach /home/user/fc-abr-w6 ba7aae4c
python3 -c "import torch, numpy, scipy, itu_p1203" 2>/dev/null || { pip install -q torch==2.15.0 numpy==2.5.3 scipy==1.18.1 pandas==3.0.5 pyyaml \
  && pip install -q "git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a"; pip cache purge > /dev/null 2>&1 || true; }   # = dev box versions
python3 -c "import torch, numpy, scipy; print('versions', torch.__version__, numpy.__version__, scipy.__version__)"
NPZ=/home/user/calib300_windows.npz
if [ ! -f $NPZ ]; then git fetch -q origin r16-w3-calibdata && git show FETCH_HEAD:calib300_windows.npz > $NPZ; fi
[ "$(sha256sum $NPZ | cut -c1-16)" = 3373666176edb35d ] || { echo "calib npz sha mismatch"; exit 1; }
export R15_SELNPZ=$NPZ
# preflight: R15 on 3 calib windows, no fidelity, must equal the committed calib300 twin rows bit for bit
cd "$C"
python3 -c "
import json;d=json.load(open('lists/calibA_slow.json'));d['windows']=[w for w in d['windows'] if w['set']=='rp13'][:3];import os;os.makedirs('/tmp/pf',exist_ok=True);json.dump(d,open('/tmp/pf/calibA_slow.json','w'))"
MR=$W3/progF/lc/models/r150
python3 -I run_screen2.py --list /tmp/pf/calibA_slow.json --variants variants16_cells/c01_R15_n3cb3.json --out _r16_pf --plan-k 76 --fc-dir $MR --rq-map $MR/rq_map.json > /tmp/pf/log 2>&1
python3 -c "
import json,glob
ref={json.loads(l)['i']:json.loads(l) for g in glob.glob('runs/m/calib300_rp13_r150k76/srch_*tbk0.000126.s*of4.jsonl') for l in open(g)}
n=bad=0
for f in glob.glob('runs/m/_r16_pf/*.jsonl'):
  for l in open(f):
    r=json.loads(l); q=ref[r['i']]; n+=1; bad+=(r['m'],r['st'])!=(q['m'],q['st'])
print('PREFLIGHT',n,'rows',bad,'differ'); assert n==3 and bad==0" || exit 1
rm -rf runs/m/_r16_pf
B=r16-fitq-$K; IDX=/tmp/fitq_idx_$K
cd "$ROOT"
PARENT=$(git ls-remote origin refs/heads/$B | cut -f1)
declare -A DONE
while true; do
  git fetch -q origin claude/r14-w3 || { sleep 10; continue; }
  REF=FETCH_HEAD
  git cat-file -e $REF:pipeline/r14/w3/r16/fitq/STOP 2>/dev/null && { echo FITQ_STOP; break; }
  JOBS=$(git ls-tree --name-only $REF pipeline/r14/w3/r16/fitq/ 2>/dev/null | grep '\.json$' || true)
  ran=0
  for J in $JOBS; do
    NAME=$(basename $J .json)
    [ -n "${DONE[$NAME]:-}" ] && continue
    [ $(( $(printf '%s' "$NAME" | cksum | cut -d' ' -f1) % N )) -eq $K ] || continue
    git show $REF:$J > /tmp/job_$K.json
    read -r LIST VAR FC OUT < <(python3 -c "import json;j=json.load(open('/tmp/job_$K.json'));print(j['list'],j['variant'],j['fc'],j['out'])")
    python3 -c "import json;j=json.load(open('/tmp/job_$K.json'));json.dump(j['profile'],open('/tmp/prof_$K.json','w'))"
    M=$W3/progF/lc/models/$FC
    cd "$C"
    for k in 0 1 2 3; do
      nice python3 -I run_screen2.py --list lists/$LIST.json --variants $VAR --out $OUT --shard $k/4 --plan-k 76 --fc-dir $M --rq-map $M/rq_map.json --fidelity /tmp/prof_$K.json > /tmp/fitq_${K}_$k.log 2>&1 &
    done
    wait
    ok=1; for k in 0 1 2 3; do grep -q "^DONE" /tmp/fitq_${K}_$k.log || { ok=0; tail -3 /tmp/fitq_${K}_$k.log; }; done
    cd "$ROOT"
    [ $ok = 1 ] || { echo "JOB FAILED $NAME"; DONE[$NAME]=failed; continue; }
    export GIT_INDEX_FILE=$IDX
    if [ -n "$PARENT" ]; then git read-tree $PARENT; else rm -f $IDX; git read-tree --empty; fi
    for f in pipeline/r14/w3/cand15/runs/m/$OUT/*; do git update-index --add --cacheinfo 100644,$(git hash-object -w "$f"),"$f"; done
    T=$(git write-tree); unset GIT_INDEX_FILE
    NEW=$(printf 'R16 fitq rows: %s\n' "$NAME" | git commit-tree $T ${PARENT:+-p $PARENT})
    for i in 1 2 3 4 5; do git push -q origin $NEW:refs/heads/$B && break; sleep $((2**i)); done
    PARENT=$NEW; DONE[$NAME]=1; ran=1
    echo "$(date -u +%T) DONE $NAME"
  done
  [ $ran = 1 ] || sleep 20
done
