"""Score fugu_replay rows: per-segment first-request rung agreement sim vs browser (indices 1..49), ORIG vs R1, recording-clustered bootstrap (B 4000, seed 15)."""
import glob, json, sys
import numpy as np
rows = [json.loads(l) for f in sorted(glob.glob(sys.argv[1])) for l in open(f)]
MA, MB = (sys.argv[2], sys.argv[3]) if len(sys.argv) > 3 else ("orig", "r1")
out = {"windows": len(rows)}
rng = np.random.default_rng(15)
for nm, sel in (("all", lambda r: True), ("slow", lambda r: r["slow"]), ("normal", lambda r: not r["slow"])):
    R = [r for r in rows if sel(r)]
    per = {}
    for r in R:
        ix = [j for j in range(1, 50) if r["b"][j] is not None and r[MA][j] is not None and r[MB][j] is not None]
        b = np.array([r["b"][j] for j in ix]); o = np.array([r[MA][j] for j in ix]); q = np.array([r[MB][j] for j in ix])
        d = per.setdefault(r["rec"], np.zeros(5))
        d += [len(ix), (o == b).sum(), (q == b).sum(), np.abs(o - b).sum(), np.abs(q - b).sum()]
    ARR = np.array(list(per.values()))
    tot = ARR.sum(0)
    ix = rng.integers(0, len(ARR), (4000, len(ARR)))
    S = ARR[ix].sum(1)
    dm = (S[:, 2] - S[:, 1]) / S[:, 0]
    out[nm] = {"windows": len(R), "segments": int(tot[0]), f"exact_{MA}": round(tot[1] / tot[0], 4), f"exact_{MB}": round(tot[2] / tot[0], 4),
               f"d_exact_{MB}_minus_{MA}": round((tot[2] - tot[1]) / tot[0], 4), "ci95": [round(float(np.percentile(dm, 2.5)), 4), round(float(np.percentile(dm, 97.5)), 4)],
               f"mad_{MA}": round(tot[3] / tot[0], 4), f"mad_{MB}": round(tot[4] / tot[0], 4)}
print(json.dumps(out, indent=1))
