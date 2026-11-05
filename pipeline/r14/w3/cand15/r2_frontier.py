"""Audit-2: lambda-frontier comparison at matched VMAF.  Frontier = the pick at lambda 40/80/160 (registered imod estimator, results/<D>/SCREEN*.json).
For a cell with VMAF-vs-Fugu advantage a, the frontier's reb-vs-BOLA z at a is linearly interpolated between the two frontier points that bracket a
(extrapolated from the nearest segment outside).  A cell beats the frontier iff its reb-vs-BOLA z exceeds the frontier's at its own a, raw AND sym.
Also printed: all 12 z (raw | sym) per cell.     python3 -I r2_frontier.py D PICK40,PICK80,PICK160 CELL[,CELL...]"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
D, fr, cells = sys.argv[1], sys.argv[2].split(","), sys.argv[3].split(",")
R = {m: json.loads((HERE / f"results/{D}/{f}").read_text())["variants"] for m, f in (("raw", "SCREEN.json"), ("sym", "SCREEN_sym.json"))}


def tests(k, m):
    v = R[m][k]
    z = v["z"] if isinstance(v["z"], list) else list(v["z"].values())
    return {(t["comparator"], t["metric"]): (t, x) for t, x in zip(v["primary"], z)}, v["primary_passed"]


_DESC: dict = {}


def desc(k, m, comp, metric):
    """Descriptive (not primary since the 10-test family, DECISIONS 14:10Z): ML advantage over comp on metric (VMAF: ML - comp; rebuffer: comp - ML),
    pooled 50/50 slow/normal over the windows, recording-clustered bootstrap (B 2000, seed 14) SE, z = est / SE; sym = score_screen.calibrate_row with
    v1bola SYM_CAL ratios on both arms (as score_screen --calibrated sym)."""
    key = (k, m, comp, metric)
    if key in _DESC:
        return _DESC[key]
    import glob
    import numpy as np
    import score_screen as SS
    rows = lambda pat: {json.loads(l)["i"]: json.loads(l) for f in glob.glob(str(HERE / "runs" / D / pat)) for l in open(f)}  # noqa: E731
    ml, cp = rows(f"{k}.jsonl"), rows(f"{'released_fugu' if comp == 'fugu' else comp}*.jsonl")
    if m == "sym":
        sc = json.loads((HERE.parent / "v1bola" / "results" / "SYM_CAL.json").read_text())
        rat = {a: {"slow": {"rebuffer": v["slow"], "stall_count": v["slow"]}, "normal": {"rebuffer": 1.0, "stall_count": 1.0}} for a, v in sc.items()}
        ml = {i: SS.calibrate_row(r, rat["ml"]) for i, r in ml.items()}
        cp = {i: SS.calibrate_row(r, rat["released_fugu" if comp == "fugu" else comp]) for i, r in cp.items()}
    ids = sorted(set(ml) & set(cp))
    sgn = -1.0 if metric == "rebuffer_ratio" else 1.0
    d = np.array([sgn * (ml[i]["m"][metric] - cp[i]["m"][metric]) for i in ids])
    slow = np.array([ml[i]["stratum"] == "slow" for i in ids])
    rec = [ml[i]["name"].split("#")[0] for i in ids]
    recs = sorted(set(rec))
    ri = {r: j for j, r in enumerate(recs)}
    idx = np.array([ri[r] for r in rec])
    def stat(w):
        return 0.5 * (w[slow] @ d[slow]) / max(w[slow].sum(), 1e-12) + 0.5 * (w[~slow] @ d[~slow]) / max(w[~slow].sum(), 1e-12)
    est = stat(np.ones(len(d)))
    rng = np.random.default_rng(14)
    bs = []
    for _ in range(2000):
        cnt = np.bincount(rng.integers(0, len(recs), len(recs)), minlength=len(recs)).astype(float)
        bs.append(stat(cnt[idx]))
    se = float(np.std(bs))
    _DESC[key] = (float(est), float(est / se) if se > 0 else float("nan"))
    return _DESC[key]


def point(k, m):
    T, _ = tests(k, m)
    vf = T[("fugu", "vmaf_mean")][0]["advantage"] if ("fugu", "vmaf_mean") in T else desc(k, m, "fugu", "vmaf_mean")[0]
    rb = T[("dashjs_bola", "rebuffer_ratio")][1] if ("dashjs_bola", "rebuffer_ratio") in T else desc(k, m, "dashjs_bola", "rebuffer_ratio")[1]
    return vf, rb


def interp(a, pts):
    pts = sorted(pts)
    for (a0, z0), (a1, z1) in zip(pts, pts[1:]):
        if a <= a1 or (a1, z1) == pts[-1]:
            if a < pts[0][0]:
                (a0, z0), (a1, z1) = pts[0], pts[1]
            return z0 + (z1 - z0) * (a - a0) / (a1 - a0) if abs(a1 - a0) > 1e-12 else max(z0, z1)
    return pts[-1][1]


SHORT = {"dashjs_throughput": "Thr", "dashjs_bola": "BOLA", "released_robustmpc": "RMPC", "fugu": "Fugu"}
print("| cell | pass raw/sym | VF adv | reb/BOLA z raw / sym | frontier z at VF raw / sym | beats frontier | 12 z raw (Thr Y,R,V; BOLA; RMPC; Fugu) |")
print("|---|---|---|---|---|---|---|")
F = {m: [point(k, m) for k in fr] for m in ("raw", "sym")}
for k in fr + cells:
    a, zr = point(k, "raw")
    _, zs = point(k, "sym")
    fz = [interp(a, F["raw"]), interp(a, F["sym"])]
    beat = "frontier" if k in fr else ("YES" if zr > fz[0] and zs > fz[1] else "no")
    Tr, pr = tests(k, "raw")
    _, ps = tests(k, "sym")
    order = [(c, m) for c in ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu") for m in ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")]
    zs12 = " ".join(f"{Tr[o][1]:.2f}" if o in Tr else f"({desc(k, 'raw', 'released_robustmpc' if o[0] == 'robustmpc' else o[0], o[1])[1]:.2f})" for o in order)
    print(f"| {k} | {pr}/{ps} | {a:+.3f} | {zr:.2f} / {zs:.2f} | {fz[0]:.2f} / {fz[1]:.2f} | {beat} | {zs12} |")
