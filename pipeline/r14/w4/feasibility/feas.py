import gzip, json, math, sys
import numpy as np
from statistics import NormalDist
W3 = sys.argv[1]; OUT = sys.argv[2]
sys.path.insert(0, '/home/user/fc-abr-ml/pipeline/r14/w4')
import power14 as P
nd = NormalDist()
MAP = {"yin_qoe_bitrate": "yin_qoe", "rebuffer_ratio": "rebuffer_ratio", "vmaf_mean": "vmaf_mean"}
LOW = {"rebuffer_ratio"}
def rows(f): return {(r['split'], r['i']): r['m50'] for r in map(json.loads, gzip.open(f))}
comps = {c: rows(f"{W3}/round1/runs/{f}.jsonl.gz") for c, f in
         [("dashjs_throughput", "dashjs_throughput"), ("dashjs_bola", "dashjs_bola"), ("robustmpc", "robustmpc_vq")]}
sample = json.load(open(f"{W3}/round1/devtrain_sample.json"))
strata = {"pooled300": [tuple(x) for x in sample["all"] + sample["hard"]], "all150": [tuple(x) for x in sample["all"]]}
res = {}
for rnd, cand in (("round1", "g8"), ("round2", "h2"), ("round3", "k3")):
    seeds = [rows(f"{W3}/{rnd}/runs/{cand}_s{s}.jsonl.gz") for s in range(5)]
    for sname, keys in strata.items():
        tests, bound = {}, {}
        for c, cr in comps.items():
            for m, k in MAP.items():
                ml = np.array([seeds[i % 5][(sp, i)][k] for sp, i in keys])
                cv = np.array([cr[(sp, i)][k] for sp, i in keys])
                tests[f"{c}:{m}"] = cv - ml if m in LOW else ml - cv
                if m in LOW: bound[f"{c}:{m}"] = cv.copy()
        n = len(keys); cl = [f"{sp}{i}" for sp, i in keys]
        tab = {}
        def row(d):
            mu, sd = float(d.mean()), float(d.std(ddof=1))
            out = {"mean": mu, "sd": sd}
            for N in (2000, 4000, 6000):
                for lab, a in (("a12", 0.05/12), ("a05", 0.05)):
                    out[f"pw{N}_{lab}"] = nd.cdf(mu*math.sqrt(N)/sd - nd.inv_cdf(1-a)) if sd > 0 else float(mu > 0)
            out["N90_a12"] = math.ceil(((nd.inv_cdf(1-0.05/12)+nd.inv_cdf(.9))*sd/mu)**2) if mu > 0 else None
            return out
        for t, d in tests.items(): tab[t] = row(d)
        for t, d in bound.items(): tab[t]["perfect_ml_bound"] = row(d)
        joint = {}
        pop = P.Pop(cl, tests)
        for N in (2000, 4000, 6000):
            joint[N] = float(pop.simulate(N, 2000, 14060).all(1).mean())
        res[f"{rnd}:{cand}:{sname}"] = {"n": n, "tests": tab, "joint_9_holm": joint}
json.dump(res, open(OUT, "w"), indent=1)
for k, v in res.items():
    print(f"\n## {k} n={v['n']} joint(9, Holm over 9 tests here) 2000/4000/6000: " + " / ".join(f"{x:.2f}" for x in v['joint_9_holm'].values()))
    print("test | mean adv | pw2000 a/12 | pw2000 .05 | pw6000 a/12 | pw6000 .05 | N90 a/12 | perfect-ML bound pw6000 a/12, N90")
    for t, r in v["tests"].items():
        b = r.get("perfect_ml_bound")
        bs = f"{b['pw6000_a12']:.2f}, {b['N90_a12']}" if b else ""
        print(f"{t} | {r['mean']:.4g} | {r['pw2000_a12']:.2f} | {r['pw2000_a05']:.2f} | {r['pw6000_a12']:.2f} | {r['pw6000_a05']:.2f} | {r['N90_a12']} | {bs}")
