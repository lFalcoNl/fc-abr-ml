#!/usr/bin/env python3
"""PREREG8D claim (test8 only): written after confirm8's FAIL under claim8c, narrower than claim8c.

    cd abr_v2 && python ../pipeline/claim8d.py <candidate run> [--splits dev6,devcheck]   # on open data
    cd abr_v2 && python ../pipeline/claim8d.py --confirm8                                # on confirm8's spent rows

For the ML's 5-seed mean and for each of its 5 seeds alone (6 units):
- superior on each of the five stall metrics (rebuffer time, rebuffer ratio, stall count, longest stall, share of
  windows with a stall) to each of the four comparators with higher QoE: TTP-MPC, TTP-MPC6, MPC and Pensieve-Puffer;
- superior on linear QoE to the two comparators that stall least: BOLA and RobustMPC.
For the 5-seed mean only:
- superior on each of the five stall metrics to BOLA.
That is 22 tests per unit and 5 more for the mean, 137 in all; the claim PASSES only if every one passes (an
intersection-union test: no multiplicity correction). The statistic is claim8c's: one-sided recording-clustered paired
bootstrap, 10,000 resamples, alpha 0.05.

Not claimed (reported descriptively): stalls against RobustMPC, stalls against BOLA for single seeds, and QoE against
the four higher-QoE comparators.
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
COMPARATORS = ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer")
EVERY_UNIT = {**{c: STALLS for c in ("ttp_mpc", "ttp_mpc6", "mpc", "pensieve_puffer")},
              "bola": ("qoe_lin",), "robustmpc": ("qoe_lin",)}
MEAN_ONLY = {"bola": STALLS}
DESCRIPTIVE = ("qoe_lin", "bitrate_mbps", "startup_s") + STALLS


def claimed_tests(unit: str) -> dict[str, tuple[str, ...]]:
    """The claimed tests of a unit ("mean" or "s<k>"), by comparator."""
    out = {c: tuple(ms) for c, ms in EVERY_UNIT.items()}
    if unit == "mean":
        for c, ms in MEAN_ONLY.items():
            out[c] = tuple(dict.fromkeys(out.get(c, ()) + ms))
    return out


def claim(rows: list[dict[str, Any]], seed: int = 1) -> dict[str, Any]:
    """The claim on rows {"name", "m": {label: metrics}} holding ml_s0..4 and every comparator's label."""
    from common import clustered_bootstrap, recording_of
    cl = [recording_of(r["name"]) for r in rows]
    groups = ml8._seeded(list(rows[0]["m"]))
    ml = groups.pop("ml")
    if len(ml) != ml8.N_SEEDS or set(groups) != set(COMPARATORS) or any(len(v) != 1 for v in groups.values()):
        raise SystemExit(f"need ml_s0..4 and one label each of {COMPARATORS}; got {sorted(groups)} and {ml}")

    def unit_mean(labs: list[str], m: str) -> np.ndarray:
        return np.mean([[r["m"][lab][m] for r in rows] for lab in labs], axis=0)

    out: dict[str, Any] = {"n_windows": len(rows), "bootstrap_seed": seed, "units": {}, "descriptive": {}}
    for uname, mls in {"mean": ml, **{f"s{k}": [ml[k]] for k in range(ml8.N_SEEDS)}}.items():
        res = {}
        for comp, metrics in claimed_tests(uname).items():
            tests = {}
            for m in metrics:
                a, b = unit_mean(mls, m), unit_mean(groups[comp], m)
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
        weakest = max((v["p"], f"{comp} {m}") for comp, cc in u["comparators"].items() for m, v in cc["tests"].items())
        print(f"  {uname:4s} {'pass' if u['pass'] else 'FAIL'}" + (": misses " + "; ".join(misses) if misses else
                                                                   f" (largest p {weakest[0]:.3f}: {weakest[1]})"))


def rows_of(base_path: Path, cand_path: Path, n: int) -> list[dict[str, Any]]:
    comps = specs8.comparators()
    labs = [f"ml_s{k}" for k in range(ml8.N_SEEDS)]
    base = ml8.play("dev6", list(range(n)), {}, base_path)                 # cached rows only: nothing is played
    cand = base if cand_path == base_path else ml8.play("dev6", list(range(n)), {}, cand_path)
    return [{"name": b["name"], "m": {**{k: b["m"][k] for k in comps}, **{k: c["m"][k] for k in labs}}}
            for b, c in zip(base, cand, strict=True)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run", nargs="?", default="")
    ap.add_argument("--splits", default="dev6,devcheck")
    ap.add_argument("--confirm8", action="store_true", help="score confirm8's rows (PREREG8C's spent look)")
    a = ap.parse_args()
    if a.confirm8:
        path = ml8.RUNS / "sealed8" / "confirm8_rows.jsonl"
        c = claim(rows_of(path, path, 1500))
        (ml8.RUNS / "sealed8" / "confirm8_claim8d.json").write_text(json.dumps(c, indent=1))
        print_claim(c, "final8c confirm8 (spent)")
        return
    for split in a.splits.split(","):
        if split not in ml8.OPEN_SPLITS:
            raise SystemExit(f"open splits only here; test8 is scored by gate8d.py ({split!r})")
        c = claim(rows_of(ml8.RUNS / "final8" / f"{split}_0_1500.jsonl",
                          ml8.RUNS / "iter8" / a.run / f"{split}_0_1500.jsonl", 1500))
        (ml8.RUNS / "iter8" / a.run / f"claim8d_{split}.json").write_text(json.dumps(c, indent=1))
        print_claim(c, f"{a.run} {split}")


if __name__ == "__main__":
    main()
