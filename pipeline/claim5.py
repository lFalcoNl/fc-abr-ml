"""The PREREG5 claim: tests of the ML against each comparator, for the 5-seed mean and for each seed alone.

Per comparator B and per unit u (the per-window mean of the ML's 5 seeds, and each seed on its own):
  * QoE linear: mode "superior" -> mean(u - B) > 0; mode "NI" -> mean(u - B) > -0.02 x |mean B|; the mode is one
    string for every comparator or a dict comparator -> mode (a tiered claim);
  * each of the five stall metrics (rebuffer time excluding startup, rebuffer ratio, stall count, longest stall,
    stalled-session share): mean(B - u) > 0;
  * startup: non-inferior, mean(B - u) > -max(10% of mean B, 0.25 s).
One-sided recording-clustered paired bootstrap (common.clustered_bootstrap, 10,000 resamples), alpha 0.05; a test
passes when its p < alpha and its mean is on the right side of its boundary. The claim is the intersection of all
tests over all comparators and all units (an intersection-union test: no multiplicity adjustment).
"""
from __future__ import annotations

from typing import Any

import numpy as np

from common import clustered_bootstrap, recording_of

ALPHA = 0.05
STALL = ("rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
N_SEEDS = 5


def _tests(ml: dict[str, np.ndarray], b: dict[str, np.ndarray], cl: list[str], qoe_mode: str, seed: int) -> dict[str, Any]:
    plan = []
    if qoe_mode == "superior":
        plan.append(("qoe_lin_sup", ml["qoe_lin"] - b["qoe_lin"], 0.0, False))
    elif qoe_mode == "NI":
        plan.append(("qoe_lin_NI", ml["qoe_lin"] - b["qoe_lin"], 0.02 * abs(float(b["qoe_lin"].mean())), True))
    else:
        raise ValueError(qoe_mode)
    plan += [(f"{m}_sup", b[m] - ml[m], 0.0, False) for m in STALL]
    plan.append(("startup_NI", b["startup_s"] - ml["startup_s"], max(0.10 * float(b["startup_s"].mean()), 0.25), True))
    out: dict[str, Any] = {}
    for k, (name, diff, margin, ni) in enumerate(plan):
        t = clustered_bootstrap(diff, cl, margin, ALPHA, seed + k)
        p = t.p_ni if ni else t.p_sup
        ok = bool(p < ALPHA and (float(diff.mean()) > -margin if ni else float(diff.mean()) > 0.0))
        out[name] = {"mean_diff_good": float(diff.mean()), "boundary": -margin if ni else 0.0,
                     "ci95": [float(t.ci_low), float(t.ci_high)], "p": float(p), "pass": ok}
    return out


def claim5(rows: list[dict[str, Any]], comparators: list[str], qoe_mode: str | dict[str, str], seed: int,
           n_seeds: int = N_SEEDS) -> dict[str, Any]:
    """rows: one per window {"name", "m": {policy: metrics}} with ml_s0..ml_s{n-1} and every comparator."""
    cols = ("qoe_lin", "startup_s", *STALL)
    cl = [recording_of(r["name"]) for r in rows]
    seeds = [f"ml_s{i}" for i in range(n_seeds)]
    per = {s: {m: np.array([r["m"][s][m] for r in rows]) for m in cols} for s in seeds}
    units = {"mean": {m: np.mean([per[s][m] for s in seeds], axis=0) for m in cols}, **per}
    res: dict[str, Any] = {"qoe_mode": qoe_mode, "bootstrap_seed": seed, "n_windows": len(rows),
                           "n_recordings": len(set(cl)), "units": {}}
    for ui, (uname, u) in enumerate(units.items()):
        r_u: dict[str, Any] = {}
        for ci, c in enumerate(comparators):
            b = {m: np.array([r["m"][c][m] for r in rows]) for m in cols}
            mode = qoe_mode[c] if isinstance(qoe_mode, dict) else qoe_mode
            tests = _tests(u, b, cl, mode, seed + 1000 * ui + 100 * ci)
            r_u[c] = {"tests": tests, "pass": all(t["pass"] for t in tests.values())}
        r_u["PASS"] = all(r_u[c]["pass"] for c in comparators)
        res["units"][uname] = r_u
    res["PASS"] = all(u["PASS"] for u in res["units"].values())
    res["PASS_mean_only"] = res["units"]["mean"]["PASS"]
    return res
