"""Lever check (hard windows, seed 0): m1/m2/m3/m7 vs k3 and the released arms -> check/CHECK.md"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grid_analyze4  # noqa: E402,F401
import grid_analyze2 as A  # noqa: E402

CHK = HERE / "check"


def ld(p: Path) -> dict:
    op = gzip.open(p, "rt") if p.suffix == ".gz" else p.open()
    with op as f:
        return {(e["split"], e["i"]): e["m"] for e in map(json.loads, f) if e.get("m")}


def main() -> None:
    smp = json.loads((A.R1 / "devtrain_sample.json").read_text())
    cells = [tuple(c) for c in smp["hard"]]
    k3, rm, fu = A.load("k3_s0"), A.load("released_robustmpc"), A.load("released_fugu")
    rng = np.random.default_rng(14)
    md = ["# Round 4 lever check: hard windows (n 150), seed 0\n", "| arm | VMAF | VMAF - k3 [CI] | VMAF - fugu [CI] | rebuf - robustmpc [CI] | startup s | stalls/session | switches |\n|---|---|---|---|---|---|---|---|"]
    rows = {"k3": k3}
    for p in sorted(CHK.glob("*_s0.jsonl*")):
        rows[p.name.split("_")[0]] = ld(p)
    res = {}
    for k, m in rows.items():
        def d(key, ref):
            x = np.array([m[c][key] - ref[c][key] for c in cells])
            lo, hi = A.boot(x, rng)
            return x.mean(), lo, hi
        v = d("vmaf_mean", k3); f = d("vmaf_mean", fu); r = d("rebuffer_ratio", rm)
        st = np.mean([m[c]["startup_s"] for c in cells])
        res[k] = {"dv_k3": v, "rebuf_rm": r, "startup": st}
        md.append(f"| {k} | {np.mean([m[c]['vmaf_mean'] for c in cells]):.2f} | {v[0]:+.3f} [{v[1]:.3g}, {v[2]:.3g}] | {f[0]:+.3f} [{f[1]:.3g}, {f[2]:.3g}] | {r[0]:+.3g} [{r[1]:.3g}, {r[2]:.3g}] | {st:.2f} | {np.mean([m[c]['stall_count'] for c in cells]):.2f} | {np.mean([m[c]['switches'] for c in cells]):.1f} |")
    md += ["", "## Gate view (hard, seed 0; lower is better; flag = CI wholly above 0, or point estimate worse than k3 for the same comparator)", "",
           "| arm | comparator | rebuffer diff [CI] | flag | startup diff [CI] | flag |", "|---|---|---|---|---|---|"]
    for k, m in rows.items():
        for comp in ("dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu", "released_bba", "released_mpc"):
            cr = A.load(comp)
            out = []
            for key in ("rebuffer_ratio", "startup_s"):
                x = np.array([m[c][key] - cr[c][key] for c in cells])
                x0 = np.array([k3[c][key] - cr[c][key] for c in cells])
                lo, hi = A.boot(x, rng)
                flag = "LOSS" if lo > 0 else ("WIN" if hi < 0 else "tie")
                if k != "k3" and x.mean() > x0.mean() + 1e-9:
                    flag += " (worse than k3)"
                out += [f"{x.mean():.4g} [{lo:.3g}, {hi:.3g}]", flag]
            md.append(f"| {k} | {comp} | " + " | ".join(out) + " |")
    (CHK / "CHECK.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
