"""The PREREG6 claim: per comparator and per metric, superiority or non-inferiority, for the 5-seed mean and each seed.

A claim spec maps comparator -> metric -> test:
- "sup": the ML is better than the comparator (mean difference in the good direction > 0);
- ("NI", rel, floor): the ML is not worse by more than max(rel x |comparator mean|, floor).

Metrics: qoe_lin (higher is better), the five stall metrics (rebuffer_s, rebuffer_ratio, stall_count,
longest_stall_s, stalled; lower is better) and startup_s (lower is better).

Each test is a one-sided recording-clustered paired bootstrap of the window differences (common.clustered_bootstrap,
10,000 resamples), alpha 0.05. It passes when p < alpha and the mean is on the right side of its boundary. The claim
is the intersection of every test over every comparator and unit (intersection-union, no multiplicity adjustment).
It is the same statistic as claim5, generalised to a per-metric test choice.
"""
from __future__ import annotations

from typing import Any

import numpy as np

from common import clustered_bootstrap, recording_of

ALPHA = 0.05
HIGHER_IS_BETTER = {"qoe_lin": True, "rebuffer_s": False, "rebuffer_ratio": False, "stall_count": False,
                    "longest_stall_s": False, "stalled": False, "startup_s": False}
STRICT = {m: "sup" for m in HIGHER_IS_BETTER if m != "startup_s"} | {"startup_s": ("NI", 0.10, 0.25)}


def _test(diff: np.ndarray, cl: list[str], base_mean: float, kind: Any, seed: int) -> dict[str, Any]:
    if kind == "sup":
        margin, ni = 0.0, False
    else:
        _, rel, floor = kind
        margin, ni = max(rel * abs(base_mean), floor), True
    t = clustered_bootstrap(diff, cl, margin, ALPHA, seed)
    p = t.p_ni if ni else t.p_sup
    mean = float(diff.mean())
    ok = bool(p < ALPHA and (mean > -margin if ni else mean > 0.0))
    return {"test": "NI" if ni else "sup", "mean_diff_good": mean, "boundary": -margin if ni else 0.0,
            "ci95": [float(t.ci_low), float(t.ci_high)], "p": float(p), "pass": ok}


def claim6(rows: list[dict[str, Any]], spec: dict[str, dict[str, Any]], seed: int, n_seeds: int = 5) -> dict[str, Any]:
    """rows: one per window {"name", "m": {policy: metrics}} with ml_s0..ml_s{n-1} and every comparator in spec."""
    cl = [recording_of(r["name"]) for r in rows]
    seeds = [f"ml_s{i}" for i in range(n_seeds)]
    metrics = sorted({m for tests in spec.values() for m in tests})
    per = {s: {m: np.array([r["m"][s][m] for r in rows]) for m in metrics} for s in seeds}
    units = {"mean": {m: np.mean([per[s][m] for s in seeds], axis=0) for m in metrics}, **per}
    res: dict[str, Any] = {"spec": {c: {m: list(k) if isinstance(k, tuple) else k for m, k in t.items()}
                                    for c, t in spec.items()},
                           "bootstrap_seed": seed, "n_windows": len(rows), "n_recordings": len(set(cl)), "units": {}}
    for ui, (uname, u) in enumerate(units.items()):
        r_u: dict[str, Any] = {}
        for ci, (c, tests) in enumerate(spec.items()):
            out = {}
            for mi, (m, kind) in enumerate(tests.items()):
                b = np.array([r["m"][c][m] for r in rows])
                diff = (u[m] - b) if HIGHER_IS_BETTER[m] else (b - u[m])
                out[m] = _test(diff, cl, float(b.mean()), kind, seed + 1000 * ui + 100 * ci + mi)
            r_u[c] = {"tests": out, "pass": all(t["pass"] for t in out.values())}
        r_u["PASS"] = all(r_u[c]["pass"] for c in spec)
        res["units"][uname] = r_u
    res["PASS"] = all(u["PASS"] for u in res["units"].values())
    res["PASS_mean_only"] = res["units"]["mean"]["PASS"]
    return res


# PREREG6's registered claim (PREREG6.md section 3), fixed from the dev-select-6 evidence before any look.
_DURATION_NI = {"rebuffer_s": ("NI", 0.10, 0.05), "rebuffer_ratio": ("NI", 0.10, 0.0), "longest_stall_s": ("NI", 0.10, 0.05)}
_FREQUENCY_SUP = {"stall_count": "sup", "stalled": "sup"}
_STARTUP_NI = {"startup_s": ("NI", 0.10, 0.25)}
PREREG6_SPEC: dict[str, dict[str, Any]] = {
    "ttp_mpc": {"qoe_lin": ("NI", 0.02, 0.0), **_FREQUENCY_SUP, **_DURATION_NI, **_STARTUP_NI},
    "ttp_mpc6": {"qoe_lin": "sup", **_FREQUENCY_SUP, **_DURATION_NI, **_STARTUP_NI},
    "mpc": dict(STRICT),
    "pensieve_puffer": dict(STRICT),
}
