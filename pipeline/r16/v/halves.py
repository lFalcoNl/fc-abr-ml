"""R16-V: browser vs sim slow-mean rebuffer per arm per half, with recording-clustered bootstrap CI of (browser - sim) and of r. Args: browser.pkl simdir[,simdir2] r16dir"""
import json, pickle, sys, glob, numpy as np
B = pickle.load(open(sys.argv[1], 'rb')); simdirs = sys.argv[2].split(','); R = sys.argv[3]
ARMS = {"ml": "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126", "dashjs_throughput": "dashjs_throughput",
        "dashjs_bola": "dashjs_bola", "robustmpc": "released_robustmpc", "fugu": "released_fugu"}
sp = json.load(open(R + '/calib300_split.json'))
rec = {}
for wk, off in (('rp13', 0), ('rp9', 100000)):
    for w in json.load(open(R + f'/../cand15/lists/calib300_{wk}.json'))['windows']: rec[w['i'] + off] = w['name'].split('#')[0]
def simrows(d, key, off):
    o = {}
    for f in glob.glob(f'{d}/{key}.s*of4.jsonl'):
        for l in open(f): r = json.loads(l); o[r['i'] + off] = r['m']['rebuffer_ratio']
    return o
rng = np.random.default_rng(14)
for h in ('A', 'B'):
    ids = [i for i in sp[h] if sp['stratum'][str(i)] == 'slow']
    for a, key in ARMS.items():
        sm = {}
        for d in simdirs:
            off = 100000 if 'rp9' in d else 0
            sm.update(simrows(d, key, off))
        br = {i: v['m']['rebuffer_ratio'] for (i, s), v in B.items() if s == a and v['m']}
        ii = [i for i in ids if i in br and i in sm]
        b = np.array([br[i] for i in ii]); s = np.array([sm[i] for i in ii])
        recs = sorted({rec[i] for i in ii}); ri = {r: [k for k, i in enumerate(ii) if rec[i] == r] for r in recs}
        dd, rr = [], []
        for _ in range(4000):
            pick = np.concatenate([ri[recs[j]] for j in rng.integers(0, len(recs), len(recs))])
            dd.append(b[pick].mean() - s[pick].mean()); rr.append(b[pick].mean() / s[pick].mean() if s[pick].mean() > 0 else np.nan)
        print(h, f'{a:18s} n={len(ii):3d} br={b.mean():.5f} sim={s.mean():.5f} r={b.mean()/s.mean():.2f} [{np.nanpercentile(rr,2.5):.2f},{np.nanpercentile(rr,97.5):.2f}] diff CI [{np.percentile(dd,2.5):+.5f},{np.percentile(dd,97.5):+.5f}]')
