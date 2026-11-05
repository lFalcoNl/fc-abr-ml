"""Audit-2: lambda-frontier comparison at matched VMAF.  Frontier = the pick at lambda 40/80/160 (registered imod estimator, results/<D>/SCREEN*.json).
For a cell with VMAF-vs-Fugu advantage a, the frontier's reb-vs-BOLA z at a is linearly interpolated between the two frontier points that bracket a
(extrapolated from the nearest segment outside).  A cell beats the frontier iff its reb-vs-BOLA z exceeds the frontier's at its own a, raw AND sym.
Also printed: all 12 z (raw | sym) per cell.     python3 -I r2_frontier.py D PICK40,PICK80,PICK160 CELL[,CELL...]"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
D, fr, cells = sys.argv[1], sys.argv[2].split(","), sys.argv[3].split(",")
R = {m: json.loads((HERE / f"results/{D}/{f}").read_text())["variants"] for m, f in (("raw", "SCREEN.json"), ("sym", "SCREEN_sym.json"))}


def tests(k, m):
    v = R[m][k]
    z = v["z"] if isinstance(v["z"], list) else list(v["z"].values())
    return {(t["comparator"], t["metric"]): (t, x) for t, x in zip(v["primary"], z)}, v["primary_passed"]


def point(k, m):
    T, _ = tests(k, m)
    return T[("fugu", "vmaf_mean")][0]["advantage"], T[("dashjs_bola", "rebuffer_ratio")][1]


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
    order = [(c, m) for c in ("dashjs_throughput", "dashjs_bola", "released_robustmpc", "fugu") for m in ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")]
    zs12 = " ".join(f"{Tr[o][1]:.2f}" for o in order if o in Tr)
    print(f"| {k} | {pr}/{ps} | {a:+.3f} | {zr:.2f} / {zs:.2f} | {fz[0]:.2f} / {fz[1]:.2f} | {beat} | {zs12} |")
