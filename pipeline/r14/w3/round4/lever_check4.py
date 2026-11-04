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
    (CHK / "CHECK.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
