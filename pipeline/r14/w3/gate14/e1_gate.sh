#!/bin/bash
# E1 gate table (audit R3, coordinator 14:34Z/14:54Z/15:22Z): every cell of cand15/variants15_e1.json on SEL 1200 imod K76 with forecaster f100.
#   1. fetch the 8 runner branches r14-w3-f100sel-K, check out their rows into cand15/runs/sel_v2imod_f100k76
#   2. rescore_main_keys + rescore_v4 for the ML keys (comparators: thr/bola/rmpc from runs/sel_v2k76imod, Fugu mode c from runs/sel_v2_x1ck76)
#   3. per cell: results_standin/f100_<short>/<arm>.jsonl.gz, score_gate14 (analysis14 from origin/main, B 10000) in parallel
#   4. e1_table.py -> results_standin/E1_GATE_f100.md
# usage: e1_gate.sh [B=10000]
set -e
cd "$(dirname "$0")"
G=$(pwd); C=$G/../cand15; ROOT=$(git rev-parse --show-toplevel); B=${1:-10000}
D=runs/sel_v2imod_f100k76
cd $ROOT
for k in 0 1 2 3 4 5 6 7; do
  git fetch -q origin r14-w3-f100sel-$k
  git checkout origin/r14-w3-f100sel-$k -- $(git ls-tree -r --name-only origin/r14-w3-f100sel-$k | grep "pipeline/r14/w3/cand15/$D/")
done
cd $C
KEYS=$(python3 -c "import json;print(','.join(v['name'] for v in json.load(open('variants15_e1.json'))['variants']))")
python3 -I rescore_main_keys.py $D $KEYS
for k in 0 1 2 3; do python3 -I rescore_v4.py $D $k/4 $KEYS & done; wait
cd $G
for key in ${KEYS//,/ }; do
  n=f100_$(echo $key | sed 's/srch_l\([0-9]*\)_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_/l\1_/')
  python3 - "$key" "$n" <<'PY'
import json, glob, gzip, os, sys
k, n = sys.argv[1:]
R = '../cand15/runs/'
src = {'ml': R + 'sel_v2imod_f100k76/' + k + '.s*of32.jsonl', 'dashjs_throughput': R + 'sel_v2k76imod/dashjs_throughput.s*', 'dashjs_bola': R + 'sel_v2k76imod/dashjs_bola.s*',
       'released_robustmpc': R + 'sel_v2k76imod/released_robustmpc.s*', 'released_fugu': R + 'sel_v2_x1ck76/released_fugu.s*'}
d = 'results_standin/' + n
os.makedirs(d, exist_ok=True)
for a, p in src.items():
    rows = {json.loads(l)['i']: json.loads(l) for f in sorted(glob.glob(p)) for l in open(f)}
    assert len(rows) == 1200, (a, len(rows))
    assert not any(r['m'].get('unscored') for r in rows.values()), (a, 'unscored rows')
    with gzip.open(f'{d}/{a}.jsonl.gz', 'wt') as g:
        for i in sorted(rows):
            r = rows[i]; r['slow'] = r['stratum'] == 'slow'; g.write(json.dumps(r) + '\n')
PY
  python3 -I score_gate14.py --cand $n --standin --b $B > results_standin/$n.log 2>&1 &
done
wait
tail -n 1 results_standin/f100_*.log
python3 -I e1_table.py
