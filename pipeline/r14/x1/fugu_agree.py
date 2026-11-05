"""Score fugu_replay rows: per-segment first-request rung agreement sim vs browser (indices 1..49), ORIG vs R1, recording-clustered bootstrap (B 4000, seed 15)."""
import glob, json, sys
import numpy as np
rows = [json.loads(l) for f in sorted(glob.glob(sys.argv[1])) for l in open(f)]
out = {"windows": len(rows)}
rng = np.random.default_rng(15)
for nm, sel in (("all", lambda r: True), ("slow", lambda r: r["slow"]), ("normal", lambda r: not r["slow"])):
    R = [r for r in rows if sel(r)]
    per = {}
    for r in R:
        ix = [j for j in range(1, 50) if r["b"][j] is not None and r["orig"][j] is not None and r["r1"][j] is not None]
        b = np.array([r["b"][j] for j in ix]); o = np.array([r["orig"][j] for j in ix]); q = np.array([r["r1"][j] for j in ix])
        d = per.setdefault(r["rec"], np.zeros(5))
        d += [len(ix), (o == b).sum(), (q == b).sum(), np.abs(o - b).sum(), np.abs(q - b).sum()]
    A = np.array(list(per.values()))
    tot = A.sum(0)
    ix = rng.integers(0, len(A), (4000, len(A)))
    S = A[ix].sum(1)
    dm = (S[:, 2] - S[:, 1]) / S[:, 0]
    out[nm] = {"windows": len(R), "segments": int(tot[0]), "exact_orig": round(tot[1] / tot[0], 4), "exact_r1": round(tot[2] / tot[0], 4),
               "d_exact_r1_minus_orig": round((tot[2] - tot[1]) / tot[0], 4), "ci95": [round(float(np.percentile(dm, 2.5)), 4), round(float(np.percentile(dm, 97.5)), 4)],
               "mad_orig": round(tot[3] / tot[0], 4), "mad_r1": round(tot[4] / tot[0], 4)}
print(json.dumps(out, indent=1))
