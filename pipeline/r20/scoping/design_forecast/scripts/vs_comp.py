"""Variant vs the committed simulator rows of R19n and the four comparators on the variant's windows, slow stratum by capacity bin.  python3 scripts/vs_comp.py out/runs/X.jsonl"""
import glob, json, sys
import numpy as np
def load(k):
    d = {}
    for f in glob.glob(f'/home/user/desc_work/sim/{k}*.jsonl'):
        for l in open(f):
            r = json.loads(l); d[r['i']] = r['m']
    return d
A = {k: load(k) for k in ('r19n', 'dashjs_throughput', 'dashjs_bola', 'released_robustmpc', 'released_fugu')}
rows = [json.loads(l) for l in open(sys.argv[1])]
cap = np.load('/home/user/r20_work/design_forecast/tree/pipeline/r19/draw/draw19_windows.npz', allow_pickle=True)['cap']
for s in ('slow', 'normal'):
    for lo, hi in ((0, 1e9), (0, 1500), (1500, 4500), (4500, 6600), (6600, 10000), (10000, 20000), (20000, 1e9)):
        S = [r for r in rows if r['stratum'] == s and lo <= cap[r['i']][:100].mean() < hi and all(r['i'] in A[k] for k in A)]
        if len(S) < 15: continue
        out = f"{s} cap {lo:.0f}-{hi:.0f} n={len(S)}"
        for m in ('yin_qoe_bitrate', 'vmaf_mean', 'stall_count'):
            out += f" | {m[:8]}: var {np.mean([r['m'][m] for r in S]):.2f}" + ''.join(f" {k.split('_')[-1][:5]} {np.mean([A[k][r['i']][m] for r in S]):.2f}" for k in A)
        print(out)
