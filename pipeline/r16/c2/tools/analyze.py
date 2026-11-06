"""C2 coverage analysis (registered in pipeline/r16/c2/LEDGER_C2.jsonl). python3 analyze.py req.pkl FCABR_DIR OUT.json"""
import json, pickle, sys
import numpy as np
sys.path.insert(0, sys.argv[2])
from fcabr.ttp import CapacityPath, transfer_time
rows = pickle.load(open(sys.argv[1], "rb"))
Q = [0.05, 0.2, 0.5]; LOW = [0, 1]; FLOOR = 1.0
def pred(r, o, c):
    out = []
    for j, p in enumerate(r["paths"]):
        p = np.maximum(p.astype(np.float64) * c, FLOOR) if (j in LOW and c != 1.0) else p.astype(np.float64)
        out.append(transfer_time(CapacityPath(tuple(p.tolist()), r["rtt_ms"] + 1000 * o), 0.0, r["size"], (r["rtt_ms"] + 1000 * o) / 1000)[0])
    return np.asarray(out)
slow = [r for r in rows if r["stratum"] == "slow"]
H = {h: [r for r in slow if r["half"] == h] for h in "AB"}
for h in "AB":
    for r in H[h]: r["p0"] = np.asarray(r["pred"])
def exc(rs, key="br", pk="p0", sh=0.0):
    t = np.array([r[key] if key == "br" else r["sim"][sh] for r in rs]); p = np.array([r[pk] for r in rs])
    return (t[:, None] > p).mean(0)
def boot(rs, f, B=1000, seed=7):
    w = sorted({r["i"] for r in rs}); by = {i: [r for r in rs if r["i"] == i] for i in w}; rng = np.random.default_rng(seed); out = []
    for _ in range(B):
        s = [x for i in rng.choice(w, len(w)) for x in by[i]]; out.append(f(s))
    return np.percentile(np.asarray(out), [2.5, 97.5], axis=0)
res = {"n": {h: {"requests": len(H[h]), "windows": len({r['i'] for r in H[h]})} for h in "AB"}}
for h in "AB":
    rs = H[h]
    res[h] = {"browser_e": exc(rs).tolist(), "sim_e": {str(s): exc(rs, "sim", sh=s).tolist() for s in (-0.5, 0.0, 0.5)},
              "gap_ci": boot(rs, lambda s: exc(s) - exc(s, "sim")).tolist(),
              "median_br_minus_sim_s": float(np.median([r["br"] - r["sim"][0.0] for r in rs])),
              "median_ttfb_minus_rtt_s": float(np.median([r["ttfb"] - r["rtt_ms"] / 1000 for r in rs]))}
eA_sim = np.asarray(res["A"]["sim_e"]["0.0"])
worse = bool(any(res["A"]["browser_e"][j] > eA_sim[j] for j in LOW))
res["kill_i_browser_not_worse_on_A"] = not worse
if worse:
    o = res["A"]["median_br_minus_sim_s"]; o = max(o, 0.0)
    for r in slow: r["pa"] = pred(r, o, 1.0)
    c = 1.0
    if any(exc(H["A"], pk="pa")[j] > eA_sim[j] for j in LOW):
        for c in np.round(np.arange(0.99, 0.19, -0.01), 2):
            for r in H["A"]: r["pc"] = pred(r, o, c)
            if all(exc(H["A"], pk="pc")[j] <= eA_sim[j] for j in LOW): break
    c = float(c)
    for r in slow: r["pb"] = pred(r, o, c)
    res["fit"] = {"overhead_s": round(o, 4), "lower_rate_scale": c}
    for h in "AB":
        rs = H[h]; es = np.asarray(res[h]["sim_e"]["0.0"])
        g = {k: (np.abs(exc(rs, pk=k) - es)).tolist() for k in ("p0", "pa", "pb")}
        res[h]["browser_e_C2a"] = exc(rs, pk="pa").tolist(); res[h]["browser_e_C2b"] = exc(rs, pk="pb").tolist()
        res[h]["abs_gap"] = {"none": g["p0"], "C2a": g["pa"], "C2b": g["pb"]}
        res[h]["C2b_minus_none_gapP05_P20_ci"] = boot(rs, lambda s: [abs(exc(s, pk="pb")[j] - exc(s, "sim")[j]) - abs(exc(s)[j] - exc(s, "sim")[j]) for j in LOW], B=300).tolist()
    gB = res["B"]["abs_gap"]
    res["survive"] = {v: bool(all(gB[v][j] < gB["none"][j] for j in LOW)) for v in ("C2a", "C2b")}
json.dump(res, open(sys.argv[3], "w"), indent=1)
print(json.dumps(res, indent=1))
