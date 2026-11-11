"""Descriptive split of R19n's Yin-QoE advantage into its four terms (bitrate, switching penalty, stall penalty,
start-up penalty) from the per-session scores of the R19 browser run. Windows where all five algorithms finished
(complete case). The penalties use the registered weights (lambda 1, mu 3000, mu_s 3000) and N = 50 segments per
session (100 s of 2-s segments); the bitrate term is the remainder, so the split is approximate.
Usage: qoe_decomposition_data.py scores.jsonl.gz windows.json out.json"""
import gzip, json, sys
import numpy as np
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]; N = 50.0
W = {w["i"]: w for w in json.load(open(sys.argv[2]))}
rows = [json.loads(l) for l in gzip.open(sys.argv[1], "rt")]
def comp(d):
    sm = d["switch_magnitude_kbps"] / N; rb = 3000 * d["stall_duration_s"] / N; st = 3000 * d["startup_time_s"] / N
    return np.array([d["yin_qoe_bitrate"] + sm + rb + st, -sm, -rb, -st, d["yin_qoe_bitrate"]])
out = {"method": __doc__, "terms": ["bitrate", "switching", "stalls", "startup", "total"], "strata": {}}
for name, sel in (("pooled", None), ("slow", "slow"), ("normal", "normal")):
    acc = {a: [] for a in ARMS}
    for r in rows:
        if sel and W[r["i"]]["stratum"] != sel: continue
        if all("yin_qoe_bitrate" in (r["arms"].get(a) or {}) for a in ARMS):
            for a in ARMS: acc[a].append(comp(r["arms"][a]))
    m = {a: np.mean(acc[a], 0) for a in ARMS}
    out["strata"][name] = {"n_windows": len(acc["ml"]), "arm_means": {a: m[a].tolist() for a in ARMS}, "advantage": {c: (m["ml"] - m[c]).tolist() for c in ARMS[1:]}}
json.dump(out, open(sys.argv[3], "w"), indent=1)
print({k: v["n_windows"] for k, v in out["strata"].items()})
