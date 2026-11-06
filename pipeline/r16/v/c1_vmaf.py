"""R16-V: C1 VMAF cost on SEL vs c01 (paired per window; pooled = mean over all 1200 = 50/50 slow/normal). Args: sel_rows_root w3_cand15_dir"""
import json, glob, sys, numpy as np
R, C = sys.argv[1], sys.argv[2]
strat = {w['i']: w['stratum'] for w in json.load(open(f'{C}/lists/sel.json'))['windows']}
def load(path):
    o = {}
    for f in glob.glob(path):
        for l in open(f): r = json.loads(l); o[r['i']] = r['m']
    return o
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126"
base = {'final': [load(f'{R}/c01_R15_n3cb3-{j}/rows.jsonl') for j in ('j0', 'j2')], 'none': [load(f'{C}/runs/m/sel_s2d_r150k76/{P}.s*of4.jsonl')]}
rng = np.random.default_rng(14)
for cell in ('c09_R15_bm0.3', 'c10_R15_bm0.6'):
    for prof, mem in (('final', ('j0', 'j2')), ('none', ('none_j0',))):
        c = [load(f'{R}/{cell}-{m}/rows.jsonl') for m in mem]; b = base[prof]
        ids = sorted(set.intersection(*[set(x) for x in c + b]))
        def avg(rows, k): return np.array([np.mean([r[i][k] for r in rows]) for i in ids])
        for k in ('vmaf_mean', 'rebuffer_ratio'):
            d = avg(c, k) - avg(b, k)
            bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)]
            sl = np.array([strat[i] == 'slow' for i in ids])
            print(f'{cell:14s} {prof:5s} n={len(ids)} d{k:15s} {d.mean():+.4f} [{np.percentile(bs,2.5):+.4f},{np.percentile(bs,97.5):+.4f}] slow {d[sl].mean():+.4f} normal {d[~sl].mean():+.4f}')
