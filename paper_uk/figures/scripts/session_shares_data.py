"""Share of browser sessions above plain thresholds (descriptive): at least one stall, total stall time over 2 s and
over 10 s, start-up over 2 s and over 5 s. Finished sessions only (no imputation); 95% CI from a recording-clustered
bootstrap (B=2000, seed 19050). Usage: session_shares_data.py scores.jsonl.gz windows.json out.json"""
import gzip, json, sys
import numpy as np
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
W = {w["i"]: w for w in json.load(open(sys.argv[2]))}
rows = [json.loads(l) for l in gzip.open(sys.argv[1], "rt")]
rec = [W[r["i"]]["recording"] for r in rows]; ids = {r: i for i, r in enumerate(dict.fromkeys(rec))}; cl = np.array([ids[r] for r in rec]); nc = len(ids)
rng = np.random.default_rng(19050); cnt = np.stack([np.bincount(rng.integers(0, nc, nc), minlength=nc) for _ in range(2000)])[:, cl].astype(float)
TH = {"any_stall": ("stall_count", 0.5), "stall_over_2s": ("stall_duration_s", 2.0), "stall_over_10s": ("stall_duration_s", 10.0), "startup_over_2s": ("startup_time_s", 2.0), "startup_over_5s": ("startup_time_s", 5.0)}
out = {"method": __doc__, "shares": {}}
for key, (m, th) in TH.items():
    out["shares"][key] = {}
    for a in ARMS:
        v = np.array([(r["arms"].get(a) or {}).get(m, np.nan) for r in rows], dtype=float); ok = ~np.isnan(v); x = (v > th) & ok
        bs = (cnt @ x.astype(float)) / (cnt @ ok.astype(float))
        out["shares"][key][a] = {"share": float(x.sum() / ok.sum()), "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], "n": int(ok.sum())}
json.dump(out, open(sys.argv[3], "w"), indent=1)
for k, d in out["shares"].items(): print(k, {a: round(100 * d[a]["share"], 1) for a in ARMS})
