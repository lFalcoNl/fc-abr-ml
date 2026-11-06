#!/bin/bash
# R16 SEL re-rank runner (LEDGER 'R16 SEL re-rank'): one cell x ensemble member(s) on SEL 1200 under the fitted browser-fidelity profile.
#   bash pipeline/r14/w3/r16/runner16.sh CELL "MEMBERS"        e.g.  runner16.sh c01_R15_n3cb3 "0 2"
# Steps: worktrees at pinned commits (main c505f86f, fable 87099187, fcabr ba7aae4c) + pip deps; SEL windows npz (r14-w3-data2, sha256 checked); PREFLIGHT:
# c01 without fidelity on 8 SEL windows must equal the committed R15 SEL rows (runs/m/sel_s2d_r150k76) bit for bit, else abort; then per member 4 shards of
# run_screen2 --fidelity r16/profiles/final_j<m>.json (polled from origin/claude/r14-w3 until it exists; written only once the fit has finished); rows pushed to branch r16-w3-sel-<cell>-j<m> (rows + manifests only).  Resumable (manifests).
set -euo pipefail
W3=$(cd "$(dirname "$0")/.." && pwd); ROOT=$(cd "$W3/../../.." && pwd); C=$W3/cand15
CELL=$1; MEMBERS=$2
cd "$ROOT"
git fetch -q origin c505f86f 87099187 ba7aae4c r14-w3-data2 2>/dev/null || git fetch -q origin
[ -d /home/user/fc-abr ] || git worktree add -q --detach /home/user/fc-abr c505f86f
[ -d /home/user/fc-abr-fable ] || git worktree add -q --detach /home/user/fc-abr-fable 87099187
[ -d /home/user/fc-abr-w6 ] || git worktree add -q --detach /home/user/fc-abr-w6 ba7aae4c
python3 -c "import torch, numpy, scipy, itu_p1203" 2>/dev/null || { pip install -q torch==2.15.0 numpy==2.5.3 scipy==1.18.1 pandas==3.0.5 pyyaml \
  && pip install -q "git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a"; pip cache purge > /dev/null 2>&1 || true; }   # = dev box versions
python3 -c "import torch, numpy, scipy; print('versions', torch.__version__, numpy.__version__, scipy.__version__)"
NPZ=/home/user/sel_windows.npz
[ -f $NPZ ] || git show FETCH_HEAD:sel_windows.npz > $NPZ 2>/dev/null || git show origin/r14-w3-data2:sel_windows.npz > $NPZ
[ "$(sha256sum $NPZ | cut -c1-16)" = adbffa00cd9f9e8a ] || { echo "SEL npz sha mismatch"; exit 1; }
export R15_SELNPZ=$NPZ
df -BG --output=avail / | tail -1
cd "$C"
FC=$(python3 -c "import json;print([c['fc'] for c in json.load(open('$W3/r16/cells16.json'))['cells'] if c['cell']=='$CELL'][0])")
M=$W3/progF/lc/models/$FC
# preflight: bit identity with the committed R15 SEL rows (no fidelity)
python3 -c "
import json;d=json.load(open('lists/sel.json'));d['windows']=[w for w in d['windows'] if w['i']<8];json.dump(d,open('/tmp/sel8.json','w'))"
MR=$W3/progF/lc/models/r150
python3 -I run_screen2.py --list /tmp/sel8.json --variants variants16_cells/c01_R15_n3cb3.json --out _r16_preflight --plan-k 76 --fc-dir $MR --rq-map $MR/rq_map.json > /tmp/preflight.log 2>&1
python3 -c "
import json,glob
ref={}
for g in glob.glob('runs/m/sel_s2d_r150k76/*tbk0.000126.s*of4.jsonl'):
    for l in open(g):
        r=json.loads(l); ref[r['i']]=r
n=bad=0
for f in glob.glob('runs/m/_r16_preflight/*.jsonl'):
    for l in open(f):
        r=json.loads(l); q=ref[r['i']]; n+=1; bad+=(r['m'],r['st'])!=(q['m'],q['st'])
print('PREFLIGHT',n,'rows',bad,'differ'); assert n==8 and bad==0
"
rm -rf runs/m/_r16_preflight
for J in $MEMBERS; do
  OUT=r16sel_${CELL}_j$J
  PF=/tmp/final_j$J.json
  until (cd "$ROOT" && git fetch -q origin claude/r14-w3 && git show FETCH_HEAD:pipeline/r14/w3/r16/profiles/final_j$J.json > $PF 2>/dev/null); do sleep 30; done   # waits for the fitted profile
  echo "PROFILE final_j$J $(sha256sum $PF | cut -c1-16)"
  for k in 0 1 2 3; do
    nice python3 -I run_screen2.py --list lists/sel.json --variants variants16_cells/$CELL.json --out $OUT --shard $k/4 --plan-k 76 --fc-dir $M --rq-map $M/rq_map.json \
      --fidelity $PF > /tmp/${OUT}_$k.log 2>&1 &
  done
  wait
  for k in 0 1 2 3; do grep -q "^DONE" /tmp/${OUT}_$k.log || { tail -5 /tmp/${OUT}_$k.log; exit 1; }; done
  cd "$ROOT"
  B=r16-w3-sel-${CELL}-j$J
  git checkout -q -B $B
  git add -f pipeline/r14/w3/cand15/runs/m/$OUT
  git commit -q -m "R16 SEL re-rank rows: $CELL member $J (fitted fidelity profile final_j$J)" || true
  for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
  git log --oneline -1
  cd "$C"
done
echo R16_RUNNER_DONE $CELL $MEMBERS
