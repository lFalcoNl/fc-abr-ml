"""Round 6 lever check (seed 0; 150 hard + 150 all windows): R1 thresholded stall price (a1-a3 p0 .02/.05/.1), R2 confidence-gated cap (b1,b2 g .5/.7), combos (c*) vs n2. -> check/CHECK6.md"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round4"))
import grid_analyze4  # noqa: E402,F401
import grid_analyze2 as A  # noqa: E402

CHK = HERE / "check"
COMPS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu", "released_bba", "released_mpc"]
import os
ARMS = [("n2", None)] + [(a, "n2") for a in os.environ.get("ARMS", "a1 a2 a3 b1 b2").split()]


def ld(arm: str) -> dict:
    for p in (CHK / f"{arm}_s0.jsonl", CHK / f"{arm}_s0.jsonl.gz"):
        if p.exists():
            with (gzip.open(p, "rt") if p.suffix == ".gz" else p.open()) as f:
                return {(e["split"], e["i"]): e["m"] for e in map(json.loads, f) if e.get("m")}
    return A.load(f"{arm}_s0")


def tag(lo, hi):
    return "WIN" if hi < 0 else "LOSS" if lo > 0 else "tie"


def main() -> None:
    smp = json.loads((A.R1 / "devtrain_sample.json").read_text())
    S = {st: [tuple(c) for c in smp[st]] for st in ("all", "hard")}
    rng = np.random.default_rng(14)
    arms = {k: ld(k) for k, _ in ARMS}
    cr = {c: A.load(c) for c in COMPS}

    def diff(m, key, ref, cells):
        cells = [c for c in cells if c in m and c in ref]
        x = np.array([m[c][key] - ref[c][key] for c in cells])
        lo, hi = A.boot(x, rng)
        return x.mean(), lo, hi

    f = lambda t: f"{t[0]:+.4g} [{t[1]:.3g}, {t[2]:.3g}] {tag(t[1], t[2])}"      # noqa: E731
    g = lambda t: f"{t[0]:+.3g} [{t[1]:.3g}, {t[2]:.3g}]"                           # noqa: E731
    md = ["# Round 6 lever check (seed 0; 150 hard + 150 all windows): L1 fill cap c (p*) and L2 retrained TTP (q*) on n1 / n2\n",
          "p1-p3 = n1 + c 0.05/0.1/0.2; p4-p6 = n2 + c 0.05/0.1/0.2; q1/q2 = n1/n2 with ttp8_parity14_s5. WIN/LOSS = 95% CI wholly below/above 0 (lower better for startup, rebuffer; higher better for VMAF: shown as diff, WIN if > 0).\n",
          "## Hard / all VMAF and rebuffer\n",
          "| arm | hard VMAF | hard VMAF - Fugu | all VMAF - Fugu | hard VMAF - base | hard rebuf - robustmpc | hard rebuf - dashjs_bola | hard rebuf - dashjs_thr | windows changed vs base (hard/all) | startup hard / all (s) |", "|---|---|---|---|---|---|---|---|---|---|"]
    tv = lambda t: f"{g(t)} {'WIN' if t[1] > 0 else 'LOSS' if t[2] < 0 else 'tie'}"      # noqa: E731
    for k, b in ARMS:
        m, h, a = arms[k], S["hard"], S["all"]
        base = arms[b or k]
        ch = lambda cells: sum(1 for c in cells if c in m and c in base and abs(m[c]["vmaf_mean"] - base[c]["vmaf_mean"]) > 1e-9)      # noqa: E731
        md.append(f"| {k} | {np.mean([m[c]['vmaf_mean'] for c in h if c in m]):.2f} | {tv(diff(m, 'vmaf_mean', cr['released_fugu'], h))} | {tv(diff(m, 'vmaf_mean', cr['released_fugu'], a))} | "
                  f"{'-' if not b else g(diff(m, 'vmaf_mean', base, h))} | {f(diff(m, 'rebuffer_ratio', cr['released_robustmpc'], h))} | {f(diff(m, 'rebuffer_ratio', cr['dashjs_bola'], h))} | {f(diff(m, 'rebuffer_ratio', cr['dashjs_throughput'], h))} | "
                  f"{'-' if not b else f'{ch(h)}/{ch(a)}'} | {np.mean([m[c]['startup_s'] for c in h if c in m]):.2f} / {np.mean([m[c]['startup_s'] for c in a if c in m]):.2f} |")
    md += ["", "## Startup (s), ML minus comparator [95% CI]; WIN = CI below 0\n", "| arm | stratum | " + " | ".join(COMPS) + " |", "|---|---|" + "---|" * len(COMPS)]
    for k, _ in ARMS:
        for st in ("all", "hard"):
            md.append(f"| {k} | {st} | " + " | ".join(f(diff(arms[k], 'startup_s', cr[c], S[st])) for c in COMPS) + " |")
    md += ["", "## Startup vs base (n1 / n2) [95% CI]\n", "| arm | all | hard |", "|---|---|---|"]
    for k, b in ARMS:
        if b:
            md.append(f"| {k} | " + " | ".join(f(diff(arms[k], 'startup_s', arms[b], S[st])) for st in ("all", "hard")) + " |")
    md += ["", "## Rebuffer ratio, ML minus comparator\n", "| arm | stratum | " + " | ".join(COMPS) + " |", "|---|---|" + "---|" * len(COMPS)]
    for k, _ in ARMS:
        for st in ("hard", "all"):
            md.append(f"| {k} | {st} | " + " | ".join(f(diff(arms[k], 'rebuffer_ratio', cr[c], S[st])) for c in COMPS) + " |")
    md += ["", "## VMAF vs each comparator (ML minus comparator; WIN = CI above 0)\n", "| arm | stratum | " + " | ".join(COMPS) + " |", "|---|---|" + "---|" * len(COMPS)]
    for k, _ in ARMS:
        for st in ("hard", "all"):
            md.append(f"| {k} | {st} | " + " | ".join(tv(diff(arms[k], 'vmaf_mean', cr[c], S[st])) for c in COMPS) + " |")
    (CHK / "CHECK6.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
