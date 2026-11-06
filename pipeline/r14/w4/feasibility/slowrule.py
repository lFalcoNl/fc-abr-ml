#!/usr/bin/env python3
"""Fix the trace-only "slow" rule on burned data only (DECISIONS 02:35Z) and power the 12 tests on a 50/50 mix.

    python3 -B slowrule.py W3DIR RP9_NPZ OUT.json

Features per window (first 100 s of the per-second capacity series = the K = 50 session horizon): m8 = minimum of the
8-s moving mean, med = median. Burned data only: rp9 traces (datasets/puffer/windows6_rp9.npz, 2024-07) and W3's
dev-train rows (rp9 + RP13 positions; RP13 traces are not on disk, so RP13 windows are classified by their recorded
median capacity and enter only rules whose median clause alone makes them slow).
Power: power14.Pop stratified 50/50, Holm over the tests present, joint criterion, k3 candidate (ML = seed i mod 5).
Fugu: W3 has no simulator Fugu rows; proxy = released_l14 released_fugu vs ML on the 100-segment metrics ("m").
"""
import gzip, json, math, sys
import numpy as np
sys.path.insert(0, '/home/user/fc-abr-ml/pipeline/r14/w4')
import power14 as P

W3, NPZ, OUT = sys.argv[1:4]
H = 100
z = np.load(NPZ); cap = z["cap"][:, :H]
med9 = np.median(cap, 1)
m8_9 = np.array([np.convolve(r, np.ones(8) / 8, "valid").min() for r in cap])
RULES = {
    "A: m8<1500 or med<6000 (proposal)": lambda m8, md: (m8 < 1500) | (md < 6000),
    "B: med<6000": lambda m8, md: md < 6000,
    "C: m8<1500": lambda m8, md: m8 < 1500,
    "D: m8<3000 or med<6000": lambda m8, md: (m8 < 3000) | (md < 6000),
    "E: m8<1000 or med<4000": lambda m8, md: (m8 < 1000) | (md < 4000),
}
MAP = {"yin_qoe_bitrate": "yin_qoe", "rebuffer_ratio": "rebuffer_ratio", "vmaf_mean": "vmaf_mean"}
def rows(f, key="m50"):
    return {(r["split"], r["i"]): r[key] for r in map(json.loads, gzip.open(f))}
comps = {c: rows(f"{W3}/round1/runs/{f}.jsonl.gz") for c, f in
         [("dashjs_throughput", "dashjs_throughput"), ("dashjs_bola", "dashjs_bola"), ("robustmpc", "robustmpc_vq")]}
fugu100 = rows(f"{W3}/released_l14/rows/released_fugu.jsonl.gz", "m")
seeds = [rows(f"{W3}/round3/runs/k3_s{s}.jsonl.gz") for s in range(5)]
seeds100 = [rows(f"{W3}/round3/runs/k3_s{s}.jsonl.gz", "m") for s in range(5)]
S = json.load(open(f"{W3}/round1/devtrain_sample.json"))
keys = [tuple(x) for x in S["all"] + S["hard"]]
out = {"horizon_s": H, "rp9_windows": int(cap.shape[0]), "rules": {}}
rng = np.random.default_rng(14)
for name, rule in RULES.items():
    slow9 = rule(m8_9, med9)
    # stability: share in 4 hash-order quarters of rp9, bootstrap CI of the share, threshold sensitivity
    q = [float(slow9[j::4].mean()) for j in range(4)]
    bs = [float(slow9[rng.integers(0, slow9.size, slow9.size)].mean()) for _ in range(2000)]
    lab, use = [], []
    for sp, i in keys:
        if sp == "rp9":
            lab.append("slow" if rule(m8_9[i:i+1], med9[i:i+1])[0] else "normal"); use.append(True)
        else:                                   # RP13: median only (recorded, full window)
            md = S["median_cap_kbps"]["rp13"][str(i)]
            sl = bool(rule(np.array([np.inf]), np.array([md]))[0])
            lab.append("slow" if sl else "?"); use.append(sl)
    lab = [l for l, u in zip(lab, use) if u]; kk = [k for k, u in zip(keys, use) if u]
    tests, tests_pm = {}, {}
    for c, cr in comps.items():
        for m, k in MAP.items():
            ml = np.array([seeds[i % 5][(sp, i)][k] for sp, i in kk]); cv = np.array([cr[(sp, i)][k] for sp, i in kk])
            d = cv - ml if m == "rebuffer_ratio" else ml - cv
            tests[f"{c}:{m}"] = d
            tests_pm[f"{c}:{m}"] = cv if m == "rebuffer_ratio" else d
    for m, k in MAP.items():
        ml = np.array([seeds100[i % 5][(sp, i)][k] for sp, i in kk]); cv = np.array([fugu100[(sp, i)][k] for sp, i in kk])
        d = cv - ml if m == "rebuffer_ratio" else ml - cv
        tests[f"fugu(proxy):{m}"] = d
        tests_pm[f"fugu(proxy):{m}"] = cv if m == "rebuffer_ratio" else d
    cl = [f"{sp}{i}" for sp, i in kk]
    res = {"rp9_slow_share": float(slow9.mean()), "rp9_slow_share_ci95": [float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
           "rp9_slow_share_by_quarter": q, "dev_rows_slow": lab.count("slow"), "dev_rows_normal": lab.count("normal")}
    for tag, T in (("actual_k3", tests), ("perfect_ml_rebuffer", tests_pm)):
        for subset in ("12", "9"):
            TT = T if subset == "12" else {k: v for k, v in T.items() if not k.startswith("fugu")}
            r = P.plan(cl, TT, sims=2000, source="simulator", strata=lab, mix={"slow": .5, "normal": .5}, cap=12000)
            res[f"{tag}_{subset}"] = {"N_joint": r["N_joint"], "joint": {N: r["curve"][N]["all"] for N in ("2000", "4000", "6000")},
                                      "per_test_at_6000": r["curve"]["6000"]["per_test"],
                                      "dev_mean_advantage_5050": None}
    out["rules"][name] = res
    a12, p12 = res["actual_k3_12"], res["perfect_ml_rebuffer_12"]
    print(f"{name}: rp9 share {res['rp9_slow_share']:.4f} q={['%.3f' % x for x in q]} rows slow/normal "
          f"{res['dev_rows_slow']}/{res['dev_rows_normal']} | k3 12-joint N={a12['N_joint']} "
          f"{[round(v, 2) for v in a12['joint'].values()]} | 9-joint N={res['actual_k3_9']['N_joint']} | perfect-ML-rebuf 12 N={p12['N_joint']} "
          f"{[round(v, 2) for v in p12['joint'].values()]} 9 N={res['perfect_ml_rebuffer_9']['N_joint']}")
json.dump(out, open(OUT, "w"), indent=1)
