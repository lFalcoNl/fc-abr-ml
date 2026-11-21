import gzip, json, math, sys
import numpy as np
from statistics import NormalDist
sys.path.insert(0, '/home/user/fc-abr-ml/pipeline/r14/w4'); import power14 as P
nd = NormalDist(); W3 = sys.argv[1]
MAP = {"yin_qoe_bitrate": "yin_qoe", "rebuffer_ratio": "rebuffer_ratio", "vmaf_mean": "vmaf_mean"}
def rows(f): return {(r['split'], r['i']): r['m50'] for r in map(json.loads, gzip.open(f))}
comps = {c: rows(f"{W3}/round1/runs/{f}.jsonl.gz") for c, f in [("dashjs_throughput","dashjs_throughput"),("dashjs_bola","dashjs_bola"),("robustmpc","robustmpc_vq")]}
S = json.load(open(f"{W3}/round1/devtrain_sample.json")); cap = S["median_cap_kbps"]
keys = [tuple(x) for x in S["all"] + S["hard"]]
hard = np.array([cap[sp][str(i)] < 6000 for sp, i in keys])
print("hard windows in pooled:", hard.sum(), "of", len(keys), "; in 'all' stratum:", hard[:150].sum())
out = {}
for rnd, cand in (("round1","g8"),("round2","h2"),("round3","k3")):
    seeds = [rows(f"{W3}/{rnd}/runs/{cand}_s{s}.jsonl.gz") for s in range(5)]
    for h in (0.042, 0.10):
        rng = np.random.default_rng(1); tests = {}; tab = {}
        for c, cr in comps.items():
            for m, k in MAP.items():
                ml = np.array([seeds[i % 5][(sp, i)][k] for sp, i in keys]); cv = np.array([cr[(sp, i)][k] for sp, i in keys])
                d = cv - ml if m == "rebuffer_ratio" else ml - cv
                ds = {f"{c}:{m}": d}
                if m == "rebuffer_ratio": ds[f"{c}:{m}:perfectML"] = cv
                for t, x in ds.items():
                    mh, me = x[hard].mean(), x[~hard].mean(); vh, ve = x[hard].var(ddof=1), x[~hard].var(ddof=1)
                    mu = h*mh + (1-h)*me; var = h*vh + (1-h)*ve + h*(1-h)*(mh-me)**2; sd = math.sqrt(var)
                    r = {"mean": mu, "sd": sd}
                    for N in (2000, 4000, 6000):
                        for lab, a in (("a12", .05/12), ("a05", .05)):
                            r[f"pw{N}_{lab}"] = nd.cdf(mu*math.sqrt(N)/sd - nd.inv_cdf(1-a)) if sd > 0 else float(mu > 0)
                    r["N90_a12"] = math.ceil(((nd.inv_cdf(1-.05/12)+nd.inv_cdf(.9))*sd/mu)**2) if mu > 0 else None
                    tab[t] = r
                # resample mixture for joint power (real tests only)
                nh = int(round(h*6000)); idx = np.concatenate([rng.choice(np.where(hard)[0], nh), rng.choice(np.where(~hard)[0], 6000-nh)])
                tests[f"{c}:{m}"] = d[idx]
        pop = P.Pop([str(j) for j in range(6000)], tests)
        joint = {N: float(pop.simulate(N, 2000, 14060).all(1).mean()) for N in (2000, 4000, 6000)}
        out[f"{rnd}:{cand}:hard{h}"] = {"tests": tab, "joint9": joint}
        print(f"\n## {rnd}:{cand} hard share {h}: joint(9) 2000/4000/6000 = " + " / ".join(f"{v:.2f}" for v in joint.values()))
        for t, r in tab.items():
            print(f"{t} | {r['mean']:.4g} | {r['pw2000_a12']:.2f} {r['pw2000_a05']:.2f} | {r['pw6000_a12']:.2f} {r['pw6000_a05']:.2f} | N90(a/12) {r['N90_a12']}")
json.dump(out, open(sys.argv[2], "w"), indent=1)
