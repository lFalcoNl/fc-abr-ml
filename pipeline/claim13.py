"""R13's claim (R13_DESIGN.md section 4): the ML beats every comparator of R13's pool on the primary test list.

Tests per comparator (SUPERIOR, NI; HIGHER marks the metrics where higher is better):
- superiority on linear QoE, the five stall metrics (rebuffer time, rebuffer ratio, stall count, longest stall,
  stalled share) and the ITU-T P.1203 score (``p1203``, mode 0 MOS);
- non-inferiority on startup (margin max(10% of the comparator's mean, 0.25 s)), bitrate (2% of its mean) and
  mean SSIM (``ssim_db``, margin 0.2 dB).
Secondary (reported in full, not decisive; R13_DESIGN.md section 4): Puffer's SSIM-based QoE (``ssim_qoe``, Fugu's
own objective) and SSIM variation (``ssim_var_db``).
Statistic: one-sided recording-clustered paired bootstrap of the mean window difference (``common.clustered_
bootstrap``, 10,000 resamples). Intersection-union: the claim passes only if every test passes.

Two forms:
- ``sim_target``: the simulator (PREREG9/S11's units): the 5-seed mean and each seed, each against each comparator;
- ``tests`` / ``final``: the real browser: the ML slot "ml" (seed i mod 5 on window i) against each comparator, one
  final analysis of all RP_WINDOWS windows at one-sided alpha 0.05 (no early stopping, owner's requirement).
"""
from __future__ import annotations

from typing import Any

import numpy as np

from common import clustered_bootstrap, recording_of

COMPARATORS = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")
SUPERIOR = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "p1203")
NI = {"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0), "ssim_db": (0.0, 0.2)}   # (share of |mean|, floor)
HIGHER = {"qoe_lin": True, "bitrate_mbps": True, "ssim_qoe": True, "p1203": True, "ssim_db": True}
TESTS = SUPERIOR + tuple(NI)
SECONDARY = {"ssim_qoe": True, "ssim_var_db": False}     # reported in full, not decisive (True: higher is better)
N_SEEDS = 5
RP_WINDOWS = 6000
RP_ANALYSED = 4900   # Amendment RP13-2: the 49 machines whose shards were complete when the owner stopped the run
ALPHA = 0.05
SEED_DECIDE, SEED_REPORT = 13050, 13051


def one(a: np.ndarray, b: np.ndarray, m: str, cl: list[str], alpha: float, seed: int) -> dict[str, Any]:
    diff = (a - b) if HIGHER.get(m) else (b - a)
    margin = max(NI[m][0] * abs(b.mean()), NI[m][1]) if m in NI else 0.0
    t = clustered_bootstrap(diff, cl, margin, alpha, seed)
    p = t.p_ni if m in NI else t.p_sup
    return {"test": "NI" if m in NI else "sup", "diff": float(diff.mean()), "margin": float(margin),
            "ci": [t.ci_low, t.ci_high], "p": float(p), "pass": bool(p < alpha and diff.mean() > -margin),
            }


def secondary(a: np.ndarray, b: np.ndarray, m: str, cl: list[str], seed: int) -> dict[str, Any]:
    """A secondary metric: the ML's mean advantage (positive = ML better), its 95% CI and one-sided p."""
    diff = (a - b) if SECONDARY[m] else (b - a)
    t = clustered_bootstrap(diff, cl, 0.0, 0.05, seed)
    return {"diff": float(diff.mean()), "ci": [t.ci_low, t.ci_high], "p": float(t.p_sup)}


def tests(rows: list[dict[str, Any]], seed: int, alpha: float, comparators: tuple[str, ...] = COMPARATORS
          ) -> dict[str, Any]:
    """Every test on ``rows`` ({"name", "m": {slot: metrics}}, slots "ml" and the comparators) at level alpha."""
    cl = [recording_of(r["name"]) for r in rows]
    out: dict[str, Any] = {}
    for c in comparators:
        res = {m: one(np.array([r["m"]["ml"][m] for r in rows]), np.array([r["m"][c][m] for r in rows]), m, cl,
                      alpha, seed) for m in TESTS}
        sec = {m: secondary(np.array([r["m"]["ml"][m] for r in rows]), np.array([r["m"][c][m] for r in rows]), m, cl,
                            seed) for m in SECONDARY}
        out[c] = {"tests": res, "pass": all(v["pass"] for v in res.values()), "secondary": sec}
    return out


def final(rows: list[dict[str, Any]], seed: int) -> dict[str, Any]:
    """The browser claim's one analysis, on all RP_WINDOWS windows: PASS only if every test passes at ALPHA."""
    if len(rows) != RP_ANALYSED:   # Amendment RP13-2 (was RP_WINDOWS)
        raise ValueError(f"the analysis needs all {RP_ANALYSED} windows, got {len(rows)}")
    t = tests(rows, seed, ALPHA)
    passed = sum(v["pass"] for c in t.values() for v in c["tests"].values())
    of = len(COMPARATORS) * len(TESTS)
    return {"n_windows": len(rows), "alpha": ALPHA, "passed": passed, "of": of,
            "decision": "PASS" if passed == of else "FAIL", "comparators": t}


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
            a_ = {m: np.mean([col(x, m) for x in labs], axis=0) for m in (*TESTS, *SECONDARY)}
            t = {m: one(a_[m], col(lab, m), m, cl, alpha, seed) for m in TESTS}
            sec = {m: secondary(a_[m], col(lab, m), m, cl, seed) for m in SECONDARY}
            res[c] = {"tests": t, "pass": all(v["pass"] for v in t.values()), "secondary": sec}
        out["units"][u] = {"comparators": res, "pass": all(v["pass"] for v in res.values())}
    out["passed"] = sum(v["pass"] for u in out["units"].values() for c in u["comparators"].values()
                        for v in c["tests"].values())
    out["of"] = len(units) * len(comps) * len(TESTS)
    out["PASS"] = out["passed"] == out["of"]
    return out
