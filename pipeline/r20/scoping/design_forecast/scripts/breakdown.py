"""Paired breakdown of a variant against committed R19n simulator rows by mean window capacity (first 100 s) and stratum.
  python3 scripts/breakdown.py out/runs/fc_bufw_A.jsonl"""
import glob, json, sys
import numpy as np
ref = {}
for f in glob.glob('/home/user/desc_work/sim/r19n*.jsonl'):
    for l in open(f):
        r = json.loads(l); ref[r['i']] = r
rows = [json.loads(l) for l in open(sys.argv[1])]
cap = np.load('/home/user/r20_work/design_forecast/tree/pipeline/r19/draw/draw19_windows.npz', allow_pickle=True)['cap']
K = ['yin_qoe_bitrate', 'vmaf_mean', 'delivered_bitrate_kbps', 'stall_duration_s', 'stall_count', 'switch_count', 'total_bytes']
K = [k for k in K if k in rows[0]['m']]
print('metrics', K, '| available:', sorted(rows[0]['m'])[:40])
def tab(sel, label):
    if len(sel) < 15: return
    d = np.array([[r['m'][k] - ref[r['i']]['m'][k] for k in K] for r in sel]); b = np.array([[ref[r['i']]['m'][k] for k in K] for r in sel])
    top = np.mean([np.mean([c[-1][0] == 7 for c in r['st']['copies'] if c]) for r in sel]); top0 = np.mean([np.mean([c[-1][0] == 7 for c in ref[r['i']]['st']['copies'] if c]) for r in sel])
    print(f"{label:28s} n={len(sel):4d} " + ' '.join(f"{k[:12]}: {b[:, j].mean():.2f} {d[:, j].mean():+.2f}" for j, k in enumerate(K)) + f" | top-rung share {top0:.3f}->{top:.3f} | windows changed {np.mean(np.abs(d).sum(1) > 0):.2f}")
for s in ('slow', 'normal'):
    S = [r for r in rows if r['stratum'] == s]; tab(S, s + ' all')
    for lo, hi in ((0, 500), (500, 1500), (1500, 3000), (3000, 4500), (4500, 6600), (6600, 10000), (10000, 20000), (20000, 1e9)):
        tab([r for r in S if lo <= cap[r['i']][:100].mean() < hi], f"  mean cap {lo}-{hi:.0f}")
    q = np.array([r['m']['stall_duration_s'] for r in S]); q0 = np.array([ref[r['i']]['m']['stall_duration_s'] for r in S])
    print(f"  stall_s: sessions >2 s {np.mean(q0 > 2):.3f}->{np.mean(q > 2):.3f}; >5 s {np.mean(q0 > 5):.3f}->{np.mean(q > 5):.3f}; p95 {np.quantile(q0, .95):.2f}->{np.quantile(q, .95):.2f}; worse by >1 s in {np.mean(q - q0 > 1):.3f}, better by >1 s in {np.mean(q0 - q > 1):.3f}")
