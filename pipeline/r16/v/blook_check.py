"""R16-V independent recomputation of W3's half-B look from committed rows (own code; same rule: recording-clustered bootstrap 4000, seed-independent check).
Args: browser.pkl r16_dir rows_root"""
import json, glob, pickle, sys, numpy as np
B = pickle.load(open(sys.argv[1], 'rb')); R = sys.argv[2]; ROOT = sys.argv[3]
ARMS = {"ml": "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126", "dashjs_throughput": "dashjs_throughput",
        "dashjs_bola": "dashjs_bola", "robustmpc": "released_robustmpc", "fugu": "released_fugu"}
def rows(d, key):
    o = {}
    for f in glob.glob(f'{d}/{key}.s*of*.jsonl'):
        for l in open(f): r = json.loads(l); o[r['i']] = r['m']['rebuffer_ratio']
    return o
br = {a: {i: v['m']['rebuffer_ratio'] for (i, s), v in B.items() if s == a and v['m']} for a in ARMS}
for strat in ('slow', 'normal'):
    W = json.load(open(f'{R}/lists/calibB_{strat}.json'))['windows']; ids = [w['i'] for w in W]; rec = {w['i']: w['name'].split('#')[0] for w in W}
    recs = sorted(set(rec.values())); byr = {r: [i for i in ids if rec[i] == r] for r in recs}
    for prof in ('none', 'gaps1'):
        dirs = [f'{ROOT}/p_{prof}{"" if j == 0 else f"_j{j}"}_B{strat}' for j in range(5)]
        mem = [{a: rows(d, k) for a, k in ARMS.items()} for d in dirs]
        rng = np.random.default_rng(2026)
        draws = [rng.integers(0, len(recs), len(recs)) for _ in range(4000)]
        res = {}
        for a in ARMS:
            ii = [i for i in ids if i in br[a]]
            for m in mem: assert set(ii) <= set(m[a]), (strat, prof, a)
            sim = {i: np.mean([m[a][i] for m in mem]) for i in ii}
            def agg(sample):
                jj = [i for r in sample for i in byr[recs[r]] if i in br[a]]
                return np.mean([br[a][i] for i in jj]), np.mean([sim[i] for i in jj])
            b, s = agg(range(len(recs))); bs = np.array([agg(d) for d in draws])
            res[a] = (b, s, bs)
            lo, hi = np.percentile(bs[:, 0] - bs[:, 1], [2.5, 97.5])
            print(f'{strat:6s} {prof:5s} {a:18s} n={len(ii):3d} br {b:.5f} sim {s:.5f} r {b/s if s>0 else float("nan"):.3f} diff {b-s:+.5f} [{lo:+.5f},{hi:+.5f}] covers0 {lo<=0<=hi}  member0 sim {np.mean([mem[0][a][i] for i in ii]):.5f}')
        if res['ml'][1] > 0 and res['ml'][0] > 0:
            rb = (res['ml'][2][:, 0] / res['ml'][2][:, 1]) / (res['dashjs_throughput'][2][:, 0] / res['dashjs_throughput'][2][:, 1])
            print(f'   rho {(res["ml"][0]/res["ml"][1])/(res["dashjs_throughput"][0]/res["dashjs_throughput"][1]):.3f} CI [{np.nanpercentile(rb,2.5):.3f},{np.nanpercentile(rb,97.5):.3f}]')
