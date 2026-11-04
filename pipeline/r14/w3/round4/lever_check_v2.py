"""Lever check v2 (seed 0): dp0 and thr on top of k3, against k3 and m2. hard (VMAF, rebuffer) and both strata (startup) -> check/CHECK_v2.md"""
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
COMPS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu", "released_bba", "released_mpc"]


def ld(arm: str) -> dict:
    for p in (CHK / f"{arm}_s0.jsonl", CHK / f"{arm}_s0.jsonl.gz"):
        if p.exists():
            with (gzip.open(p, "rt") if p.suffix == ".gz" else p.open()) as f:
                return {(e["split"], e["i"]): e["m"] for e in map(json.loads, f) if e.get("m")}
    return {}


def tag(lo: float, hi: float) -> str:
    return "WIN" if hi < 0 else "LOSS" if lo > 0 else "tie"


def main() -> None:
    smp = json.loads((A.R1 / "devtrain_sample.json").read_text())
    S = {st: [tuple(c) for c in smp[st]] for st in ("all", "hard")}
    rng = np.random.default_rng(14)
    arms = {"k3": A.load("k3_s0"), "m2": ld("m2"), "c_dp0": ld("c_dp0"), "c_thr": ld("c_thr")}
    cr = {c: A.load(c) for c in COMPS}

    def diff(m, key, ref, cells):
        x = np.array([m[c][key] - ref[c][key] for c in cells])
        lo, hi = A.boot(x, rng)
        return x.mean(), lo, hi

    md = ["# Round 4 lever check v2 (seed 0): dp0 (true-buffer startup fill) and thr (thr_scale 1.0) on top of k3, vs k3 and m2\n",
          "## Hard: VMAF, rebuffer, startup (ML mean) and paired diffs\n",
          "| arm | hard VMAF | VMAF - Fugu [CI] | VMAF - k3 [CI] | VMAF - m2 [CI] | rebuf - robustmpc [CI] | rebuf - dashjs_bola [CI] | rebuf - dashjs_thr [CI] | rebuf - k3 [CI] | rebuf - m2 [CI] | startup hard / all (s) | stalls/sess hard | switches hard |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda t: f"{t[0]:+.4g} [{t[1]:.3g}, {t[2]:.3g}] {tag(t[1], t[2])}"      # noqa: E731
    g = lambda t: f"{t[0]:+.4g} [{t[1]:.3g}, {t[2]:.3g}]"                           # noqa: E731
    for k, m in arms.items():
        h = S["hard"]
        md.append(f"| {k} | {np.mean([m[c]['vmaf_mean'] for c in h]):.2f} | {g(diff(m, 'vmaf_mean', cr['released_fugu'], h))} | {g(diff(m, 'vmaf_mean', arms['k3'], h))} | {g(diff(m, 'vmaf_mean', arms['m2'], h))} | "
                  f"{f(diff(m, 'rebuffer_ratio', cr['released_robustmpc'], h))} | {f(diff(m, 'rebuffer_ratio', cr['dashjs_bola'], h))} | {f(diff(m, 'rebuffer_ratio', cr['dashjs_throughput'], h))} | "
                  f"{g(diff(m, 'rebuffer_ratio', arms['k3'], h))} | {g(diff(m, 'rebuffer_ratio', arms['m2'], h))} | "
                  f"{np.mean([m[c]['startup_s'] for c in h]):.2f} / {np.mean([m[c]['startup_s'] for c in S['all'] if c in m]):.2f} | {np.mean([m[c]['stall_count'] for c in h]):.2f} | {np.mean([m[c]['switches'] for c in h]):.1f} |")
    md += ["", "## Startup (s), ML minus comparator [95% CI] (lower is better; WIN = CI below 0)\n", "| arm | stratum | " + " | ".join(COMPS) + " | k3 | m2 |", "|---|---|" + "---|" * (len(COMPS) + 2)]
    for k, m in arms.items():
        for st in ("all", "hard"):
            cells = [c for c in S[st] if c in m]
            row = [f(diff(m, "startup_s", cr[c], cells)) for c in COMPS] + [("-" if k == "k3" else f(diff(m, "startup_s", arms["k3"], cells))), ("-" if k == "m2" else f(diff(m, "startup_s", arms["m2"], cells)))]
            md.append(f"| {k} | {st} (n {len(cells)}) | " + " | ".join(row) + " |")
    md += ["", "## Rebuffer ratio, ML minus comparator [95% CI] (lower is better)\n", "| arm | stratum | " + " | ".join(COMPS) + " |", "|---|---|" + "---|" * len(COMPS)]
    for k, m in arms.items():
        for st in ("all", "hard"):
            cells = [c for c in S[st] if c in m]
            md.append(f"| {k} | {st} | " + " | ".join(f(diff(m, "rebuffer_ratio", cr[c], cells)) for c in COMPS) + " |")
    (CHK / "CHECK_v2.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
