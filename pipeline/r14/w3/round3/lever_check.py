"""Lever check (hard windows, seed 0): effect of k1/k2/k4 on hard VMAF and rebuffer vs h2 and vs released_robustmpc. -> check/CHECK.md"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round2"))
import grid_analyze2 as A  # noqa: E402

CHK = HERE / "check"


def ld(p: Path) -> dict:
    op = gzip.open(p, "rt") if p.suffix == ".gz" else p.open()
    with op as f:
        return {(e["split"], e["i"]): e["m"] for e in map(json.loads, f) if e.get("m")}


def main() -> None:
    smp = json.loads((A.R1 / "devtrain_sample.json").read_text())
    cells = [tuple(c) for c in smp["hard"]]
    h2 = A.load("h2_s0")
    rm, fu = A.load("released_robustmpc"), A.load("released_fugu")
    rng = np.random.default_rng(14)
    md = ["# Round 3 lever check: hard windows (n 150), seed 0\n", "| arm | VMAF | VMAF - h2 [CI] | VMAF - robustmpc [CI] | VMAF - fugu [CI] | rebuf ratio | rebuf - robustmpc [CI] | stalls/session | switches |\n|---|---|---|---|---|---|---|---|---|"]
    rows = {"h2": h2}
    for p in sorted(CHK.glob("*_s0.jsonl*")):
        rows[p.name.split("_")[0]] = ld(p)
    for k, m in rows.items():
        def d(key, ref):
            x = np.array([m[c][key] - ref[c][key] for c in cells])
            lo, hi = A.boot(x, rng)
            return f"{x.mean():+.4g} [{lo:.3g}, {hi:.3g}]"
        v = np.mean([m[c]["vmaf_mean"] for c in cells])
        md.append(f"| {k} | {v:.2f} | {d('vmaf_mean', h2)} | {d('vmaf_mean', rm)} | {d('vmaf_mean', fu)} | {np.mean([m[c]['rebuffer_ratio'] for c in cells]):.5f} | {d('rebuffer_ratio', rm)} | {np.mean([m[c]['stall_count'] for c in cells]):.2f} | {np.mean([m[c]['switches'] for c in cells]):.1f} |")
    (CHK / "CHECK.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
