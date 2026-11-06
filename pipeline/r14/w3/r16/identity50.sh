#!/bin/bash
# R16 runner identity check (coordinator 12:49Z): R15 (c01, no fidelity) on SEL windows i < 50 must equal the committed rows runs/m/sel_s2d_r150k76 in every
# field (m, st, alt, metrics, m_mode, name, stratum, key, v).  Run after setup16.sh.  Ends with IDENTITY50_OK n / IDENTITY50_FAIL.
set -uo pipefail
W3=$(cd "$(dirname "$0")/.." && pwd); ROOT=$(cd "$W3/../../.." && pwd); C=$W3/cand15
cd "$ROOT"
NPZ=/home/user/sel_windows.npz
[ -f $NPZ ] || { git fetch -q origin r14-w3-data2 && git show FETCH_HEAD:sel_windows.npz > $NPZ; }
[ "$(sha256sum $NPZ | cut -c1-16)" = adbffa00cd9f9e8a ] || { echo "IDENTITY50_FAIL npz sha"; exit 1; }
export R15_SELNPZ=$NPZ
cd "$C"
mkdir -p /tmp/sel50
python3 -c "import json;d=json.load(open('lists/sel.json'));d['windows']=[w for w in d['windows'] if w['i']<50];json.dump(d,open('/tmp/sel50/sel.json','w'))"
M=$W3/progF/lc/models/r150
for k in 0 1 2 3; do python3 -I run_screen2.py --list /tmp/sel50/sel.json --variants variants16_cells/c01_R15_n3cb3.json --out _r16_id50 --shard $k/4 --plan-k 76 --fc-dir $M --rq-map $M/rq_map.json > /tmp/id50_$k.log 2>&1 & done; wait
python3 -c "
import json,glob
ref={}
for g in glob.glob('runs/m/sel_s2d_r150k76/*tbk0.000126.s*of4.jsonl'):
    for l in open(g):
        r=json.loads(l); ref[r['i']]=r
F=('m','st','alt','metrics','m_mode','name','stratum','key','v')
n=bad=0
for f in glob.glob('runs/m/_r16_id50/*.jsonl'):
    for l in open(f):
        r=json.loads(l); q=ref[r['i']]; n+=1
        d=[k for k in F if r.get(k)!=q.get(k)]
        if d: bad+=1; print('DIFF', r['i'], d)
print('IDENTITY50_OK' if (n==50 and bad==0) else 'IDENTITY50_FAIL', n, 'rows', bad, 'differ')"
rm -rf runs/m/_r16_id50
python3 -c "import torch; print('torch', torch.__version__)"
