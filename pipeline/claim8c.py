#!/usr/bin/env python3
"""PREREG8 Part C claim: the ML stalls less than every comparator, and has higher QoE than the low-stall ones.

    cd abr_v2 && python ../pipeline/claim8c.py <candidate run> [--splits dev6,devcheck]   # on open data

For the ML's 5-seed mean and for each of its 5 seeds alone (6 units):
- superior on each of the five stall metrics (rebuffer time, rebuffer ratio, stall count, longest stall, share of
  windows with a stall) to each of the six comparators;
- superior on linear QoE to BOLA and RobustMPC, the two comparators that stall least.
A comparator with 5 seeds is paired seed for seed (ML seed k against comparator seed k) and by its 5-seed mean for
the mean unit; a single-checkpoint comparator is the same in every unit. That is 32 one-sided tests per unit, 192 in
all, and the claim PASSES only if every one passes (an intersection-union test: no multiplicity correction). The
statistic is ml8's: one-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05.

QoE against TTP-MPC, TTP-MPC6, MPC and Pensieve-Puffer is not claimed (the ML gives up QoE to them for its
stalls); it is reported as a secondary, descriptive result with bitrate and startup.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import ml8  # noqa: E402
import specs8  # noqa: E402

STALLS = ("rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
QOE_VS = ("bola", "robustmpc")
COMPARATORS = ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer")
DESCRIPTIVE = ("qoe_lin", "bitrate_mbps", "startup_s")


def claim(rows: list[dict[str, Any]], seed: int = 1) -> dict[str, Any]:
    """The claim on rows {"name", "m": {label: metrics}} holding ml_s0..4 and every comparator's labels."""
    from common import clustered_bootstrap, recording_of
    cl = [recording_of(r["name"]) for r in rows]
    groups = ml8._seeded(list(rows[0]["m"]))
    ml = groups.pop("ml")
    if len(ml) != ml8.N_SEEDS or set(groups) != set(COMPARATORS):
        raise SystemExit(f"need ml_s0..4 and exactly {COMPARATORS}; got {sorted(groups)} and {ml}")

    def unit_mean(labs: list[str], m: str) -> np.ndarray:
        return np.mean([[r["m"][lab][m] for r in rows] for lab in labs], axis=0)

    out: dict[str, Any] = {"n_windows": len(rows), "bootstrap_seed": seed, "units": {}, "descriptive": {}}
    for uname, mls in {"mean": ml, **{f"s{k}": [ml[k]] for k in range(ml8.N_SEEDS)}}.items():
        res = {}
        for comp in COMPARATORS:
            labs = groups[comp]
            base = labs if uname == "mean" or len(labs) == 1 else [labs[int(uname[1:])]]
            tests = {}
            for m in STALLS + (("qoe_lin",) if comp in QOE_VS else ()):
                a, b = unit_mean(mls, m), unit_mean(base, m)
                diff = (a - b) if m == "qoe_lin" else (b - a)                  # positive: the ML is better
                t = clustered_bootstrap(diff, cl, 0.0, 0.05, seed)
                pct = float(100 * diff.mean() / abs(b.mean())) if b.mean() else 0.0
                tests[m] = {"diff": float(diff.mean()), "pct": pct, "p": float(t.p_sup),
                            "pass": bool(t.p_sup < 0.05 and diff.mean() > 0)}
            res[comp] = {"tests": tests, "pass": all(v["pass"] for v in tests.values())}
        out["units"][uname] = {"comparators": res, "pass": all(c["pass"] for c in res.values())}
    for comp in COMPARATORS:
        out["descriptive"][comp] = {m: {"ml": float(unit_mean(ml, m).mean()),
                                        comp: float(unit_mean(groups[comp], m).mean())} for m in DESCRIPTIVE}
    tests = [v["pass"] for u in out["units"].values() for c in u["comparators"].values() for v in c["tests"].values()]
    out["passed"], out["of"] = sum(tests), len(tests)
    out["PASS"] = all(u["pass"] for u in out["units"].values())
    return out


def print_claim(c: dict[str, Any], title: str) -> None:
    print(f"{title}: claim PASS {c['PASS']} ({c['passed']} of {c['of']} tests; {c['n_windows']} windows)")
    for uname, u in c["units"].items():
        misses = [f"{comp} {m} {v['pct']:+.1f}% p{v['p']:.3f}" for comp, cc in u["comparators"].items()
                  for m, v in cc["tests"].items() if not v["pass"]]
        print(f"  {uname:4s} {'pass' if u['pass'] else 'FAIL'}" + (": misses " + "; ".join(misses) if misses else ""))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--splits", default="dev6,devcheck")
    a = ap.parse_args()
    for split in a.splits.split(","):
        if split not in ml8.OPEN_SPLITS:
            raise SystemExit(f"open splits only here; the sealed ones are scored by gate8.py ({split!r})")
        comps = specs8.comparators()                                    # the frozen roster (its rows are cached)
        base = ml8.play(split, list(range(1500)), comps, ml8.RUNS / "final8" / f"{split}_0_1500.jsonl")
        cand = ml8.play(split, list(range(1500)), {}, ml8.RUNS / "iter8" / a.run / f"{split}_0_1500.jsonl")
        labs = [f"ml_s{k}" for k in range(ml8.N_SEEDS)]
        rows = [{"name": b["name"], "m": {**{k: b["m"][k] for k in comps}, **{k: c["m"][k] for k in labs}}}
                for b, c in zip(base, cand, strict=True)]
        c = claim(rows)
        (ml8.RUNS / "iter8" / a.run / f"claim8c_{split}.json").write_text(json.dumps(c, indent=1))
        print_claim(c, f"{a.run} {split}")


if __name__ == "__main__":
    main()
