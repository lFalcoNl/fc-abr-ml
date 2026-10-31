"""R13's claim (R13_DESIGN.md section 4): the ML beats every comparator of R13's pool on the primary test list.

Tests per comparator (SUPERIOR, NI; HIGHER marks the metrics where higher is better):
- superiority on linear QoE, the five stall metrics (rebuffer time, rebuffer ratio, stall count, longest stall,
  stalled share), Puffer's SSIM-based QoE (``ssim_qoe``) and the ITU-T P.1203 score (``p1203``, mode 0 MOS);
- non-inferiority on startup (margin max(10% of the comparator's mean, 0.25 s)), bitrate (2% of its mean) and
  mean SSIM (``ssim_db``, margin 0.2 dB).
Statistic: one-sided recording-clustered paired bootstrap of the mean window difference (``common.clustered_
bootstrap``, 10,000 resamples). Intersection-union: the claim passes only if every test passes.

Two forms:
- ``sim_target``: the simulator (PREREG9/S11's units): the 5-seed mean and each seed, each against each comparator;
- ``tests`` / ``look``: the real browser (RP10's form): the ML slot "ml" (seed i mod 5 on window i) against each
  comparator, at a group-sequential look's nominal level.
"""
from __future__ import annotations

from typing import Any

import numpy as np

from common import clustered_bootstrap, recording_of

COMPARATORS = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")
SUPERIOR = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "ssim_qoe",
            "p1203")
NI = {"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0), "ssim_db": (0.0, 0.2)}   # (share of |mean|, floor)
HIGHER = {"qoe_lin": True, "bitrate_mbps": True, "ssim_qoe": True, "p1203": True, "ssim_db": True}
TESTS = SUPERIOR + tuple(NI)
N_SEEDS = 5
LOOKS = (2000, 4000, 6000)
NOMINAL = (0.00068, 0.01609, 0.04518)          # Lan-DeMets O'Brien-Fleming spending of one-sided 0.05 (RP10's)
FUTILITY_P = 0.9
SEED_DECIDE, SEED_REPORT = 13050, 13051


def one(a: np.ndarray, b: np.ndarray, m: str, cl: list[str], alpha: float, seed: int) -> dict[str, Any]:
    diff = (a - b) if HIGHER.get(m) else (b - a)
    margin = max(NI[m][0] * abs(b.mean()), NI[m][1]) if m in NI else 0.0
    t = clustered_bootstrap(diff, cl, margin, alpha, seed)
    p = t.p_ni if m in NI else t.p_sup
    return {"test": "NI" if m in NI else "sup", "diff": float(diff.mean()), "margin": float(margin),
            "ci": [t.ci_low, t.ci_high], "p": float(p), "pass": bool(p < alpha and diff.mean() > -margin),
            "wrong_side": bool(diff.mean() <= -margin and p > FUTILITY_P)}


def tests(rows: list[dict[str, Any]], seed: int, alpha: float, comparators: tuple[str, ...] = COMPARATORS
          ) -> dict[str, Any]:
    """Every test on ``rows`` ({"name", "m": {slot: metrics}}, slots "ml" and the comparators) at level alpha."""
    cl = [recording_of(r["name"]) for r in rows]
    out: dict[str, Any] = {}
    for c in comparators:
        res = {m: one(np.array([r["m"]["ml"][m] for r in rows]), np.array([r["m"][c][m] for r in rows]), m, cl,
                      alpha, seed) for m in TESTS}
        out[c] = {"tests": res, "pass": all(v["pass"] for v in res.values())}
    return out


def look(rows: list[dict[str, Any]], k: int, seed: int) -> dict[str, Any]:
    """Browser look k (0-based) on its first LOOKS[k] windows: PASS, FUTILITY / CONTINUE (k < 2) or FAIL (k = 2)."""
    n = LOOKS[k]
    if len(rows) < n:
        raise ValueError(f"look {k + 1} needs {n} windows, got {len(rows)}")
    t = tests(rows[:n], seed, NOMINAL[k])
    passed = sum(v["pass"] for c in t.values() for v in c["tests"].values())
    of = len(COMPARATORS) * len(TESTS)
    wrong = [f"{c}:{m}" for c, cc in t.items() for m, v in cc["tests"].items() if v["wrong_side"]]
    decision = ("PASS" if passed == of else "FAIL" if k == len(LOOKS) - 1 else "FUTILITY" if wrong else "CONTINUE")
    return {"look": k + 1, "n_windows": n, "nominal_alpha": NOMINAL[k], "passed": passed, "of": of,
            "decision": decision, "wrong_side": wrong, "comparators": t}


def sim_target(rows: list[dict[str, Any]], ml: list[str], comps: dict[str, str], seed: int, alpha: float = 0.05
               ) -> dict[str, Any]:
    """The simulator claim: units "mean" (5-seed mean) and s0..s4, each against each comparator, every test.

    ``ml``: the five seed labels in order; ``comps``: {comparator: its row label}."""
    if len(ml) != N_SEEDS:
        raise SystemExit(f"the ML needs {N_SEEDS} seeds")
    cl = [recording_of(r["name"]) for r in rows]

    def col(lab: str, m: str) -> np.ndarray:
        return np.array([r["m"][lab][m] for r in rows])
    units = {"mean": ml} | {f"s{k}": [ml[k]] for k in range(N_SEEDS)}
    out: dict[str, Any] = {"n_windows": len(rows), "units": {}}
    for u, labs in units.items():
        res = {}
        for c, lab in comps.items():
            t = {m: one(np.mean([col(x, m) for x in labs], axis=0), col(lab, m), m, cl, alpha, seed) for m in TESTS}
            res[c] = {"tests": t, "pass": all(v["pass"] for v in t.values())}
        out["units"][u] = {"comparators": res, "pass": all(v["pass"] for v in res.values())}
    out["passed"] = sum(v["pass"] for u in out["units"].values() for c in u["comparators"].values()
                        for v in c["tests"].values())
    out["of"] = len(units) * len(comps) * len(TESTS)
    out["PASS"] = out["passed"] == out["of"]
    return out
