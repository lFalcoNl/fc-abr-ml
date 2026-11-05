#!/bin/bash
# Learning-curve measure b (LEDGER a800fd28): the pick (K50) with each subset's forecaster on SEL 1200 imod, scored by score_gate14 against the
# registered K50 comparator rows (cand15/runs/sel_v2msimod; Fugu there = pre-mode-c, as registered at 13:14Z).  usage: lc_gate.sh [B=2000]
set -e
cd "$(dirname "$0")"
B=${1:-2000}
P=srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2
for t in f25a f25b f50a f50b f100; do
  python3 - "$t" "$P" <<'PY'
import json, glob, gzip, os, sys
t, k = sys.argv[1:]
R = '../cand15/runs/'
src = {'ml': R + f'sel_v2imod_lc{t}/' + k + '.s*of4.jsonl', 'dashjs_throughput': R + 'sel_v2msimod/dashjs_throughput.s*', 'dashjs_bola': R + 'sel_v2msimod/dashjs_bola.s*',
       'released_robustmpc': R + 'sel_v2msimod/released_robustmpc*', 'released_fugu': R + 'sel_v2msimod/released_fugu*'}
d = f'results_standin/lc_{t}'
os.makedirs(d, exist_ok=True)
for a, p in src.items():
    rows = {json.loads(l)['i']: json.loads(l) for f in sorted(glob.glob(p)) for l in open(f)}
    assert len(rows) == 1200, (a, len(rows))
    with gzip.open(f'{d}/{a}.jsonl.gz', 'wt') as g:
        for i in sorted(rows):
            r = rows[i]; r['slow'] = r['stratum'] == 'slow'; g.write(json.dumps(r) + '\n')
PY
  python3 -I score_gate14.py --cand lc_$t --standin --b $B > results_standin/lc_$t.log 2>&1 &
done
wait
tail -qn1 results_standin/lc_*.log
