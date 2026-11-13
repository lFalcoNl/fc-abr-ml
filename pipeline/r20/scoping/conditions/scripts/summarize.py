"""Summary of mini-sim runs: python3 -I summarize.py RUNS_DIR OUT_JSON"""
import sys, json, glob, os
import numpy as np
out = {}
for f in sorted(glob.glob(sys.argv[1] + "/*.jsonl")):
    rows = [json.loads(l) for l in open(f)]
    tag = os.path.basename(f)[:-6]
    arms = sorted({r["arm"] for r in rows}); by = {a: {r["i"]: r for r in rows if r["arm"] == a} for a in arms}
    common = sorted(set.intersection(*[set(by[a]) for a in arms]))
    if len(arms) < 2 or not common: continue
    o = {"n": len(common)}
    for a in arms:
        R = [by[a][i] for i in common]
        g = lambda k: float(np.mean([r[k] for r in R]))
        o[a] = {"yin_qoe": round(g("yin_qoe")), "mean_nominal_kbps": round(g("mean_nominal_kbps")), "vmaf": round(g("vmaf_mean"), 2), "stall_s": round(g("stall_s"), 3),
                "sessions_with_stall_pct": round(100 * float(np.mean([r["stall_s"] > 1e-6 for r in R])), 1), "startup_s": round(g("startup_s"), 3),
                "switches": round(g("switches"), 2), "top_share_pct": round(100 * g("top_share"), 1), "ge6000_share_pct": round(100 * g("ge6000_share"), 1),
                "never_top_pct": round(100 * float(np.mean([r["t_top_seg"] is None for r in R])), 1),
                "median_first_top_seg": float(np.median([r["t_top_seg"] if r["t_top_seg"] is not None else 76 for r in R])),
                "total_mbit": round(g("total_mbit"), 1)}
    a, b = by["r19n"], by["thr"]
    d = np.array([a[i]["yin_qoe"] - b[i]["yin_qoe"] for i in common])
    o["r19n_minus_thr"] = {"yin_qoe_mean": round(float(d.mean())), "yin_qoe_pct": round(100 * float(d.mean()) / o["thr"]["yin_qoe"], 1), "windows_r19n_better_pct": round(100 * float((d > 1).mean()), 1),
                           "windows_differ_pct": round(100 * float(np.mean([a[i]["final"] != b[i]["final"] for i in common])), 1),
                           "vmaf": round(o["r19n"]["vmaf"] - o["thr"]["vmaf"], 2)}
    out[tag] = o
    print(tag, "n", o["n"])
    for a_ in arms: print("   ", a_, o[a_])
    print("    diff", o["r19n_minus_thr"])
json.dump(out, open(sys.argv[2], "w"), indent=1)
