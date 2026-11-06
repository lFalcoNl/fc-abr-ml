"""R16-V: rho = r_ml / r_thr (browser/sim slow-mean rebuffer ratio of ML over Thr) per half, plain sim twin rows, recording-clustered bootstrap.
Args: browser.pkl cand15_dir r16_dir"""
import json, glob, pickle, sys, numpy as np
B = pickle.load(open(sys.argv[1], 'rb')); C = sys.argv[2]; R = sys.argv[3]
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126"
sp = json.load(open(R + '/calib300_split.json')); rec = {}
for wk, off in (('rp13', 0), ('rp9', 100000)):
    for w in json.load(open(f'{C}/lists/calib300_{wk}.json'))['windows']: rec[w['i'] + off] = w['name'].split('#')[0]
def sims(key):
    o = {}
    for wk, off in (('rp13', 0), ('rp9', 100000)):
        for f in glob.glob(f'{C}/runs/m/calib300_{wk}_r150k76/{key}.s*of4.jsonl'):
            for l in open(f): r = json.loads(l); o[r['i'] + off] = r['m']['rebuffer_ratio']
    return o
sm, st = sims(P), sims('dashjs_throughput')
bm = {i: v['m']['rebuffer_ratio'] for (i, a), v in B.items() if a == 'ml' and v['m']}; bt = {i: v['m']['rebuffer_ratio'] for (i, a), v in B.items() if a == 'dashjs_throughput' and v['m']}
rng = np.random.default_rng(14)
for h in ('A', 'B', 'AB'):
    ids = [i for i in (sp['A'] + sp['B'] if h == 'AB' else sp[h]) if sp['stratum'][str(i)] == 'slow']
    X = np.array([[bm[i], sm[i], bt[i], st[i]] for i in ids]); recs = sorted({rec[i] for i in ids}); ri = {r: [k for k, i in enumerate(ids) if rec[i] == r] for r in recs}
    rho = lambda m: (m[0] / m[1]) / (m[2] / m[3])
    bs = [rho(X[np.concatenate([ri[recs[j]] for j in rng.integers(0, len(recs), len(recs))])].mean(0)) for _ in range(4000)]
    print(h, len(ids), f'rho {rho(X.mean(0)):.2f} 95% CI [{np.percentile(bs,2.5):.2f}, {np.percentile(bs,97.5):.2f}]')
