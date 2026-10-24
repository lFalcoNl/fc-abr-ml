"""The RP9 claim (PREREG_RP9.md section 3): in the real player, the ML beats every comparator on Part B's 8 tests.

Units: the ML is R10's candidate r10b (p10_specs/cand_r10b.json) with its seed rotated by window (window i plays
seed i mod 5); each of the six comparators of PREREG9 plays every window. Per comparator, Part B's tests (ml8.SUPERIOR, ml8.NI):
- superior on linear QoE and the five stall metrics (rebuffer time, rebuffer ratio, stall count, longest stall,
  stalled share);
- non-inferior on startup (margin max(10% of the comparator's mean, 0.25 s)) and bitrate (2% of its mean);
48 tests, every one required (an intersection-union claim: no multiplicity correction). Statistic: the one-sided
recording-clustered paired bootstrap (common.clustered_bootstrap, 10,000 resamples) of the mean window difference.

Group-sequential (PREREG_RP9.md section 4): looks after LOOKS windows; at look k a test passes when its p-value is
below NOMINAL[k] and its mean difference is past the margin (Lan-DeMets O'Brien-Fleming spending of one-sided
alpha 0.05 at information 1/3, 2/3, 1). The claim PASSES at the first look where all 48 pass. Futility
(non-binding): after look 1 or 2 the run stops for FUTILITY if any test points the wrong way with evidence: its mean
difference is on the wrong side of its boundary (superiority: <= 0; non-inferiority: <= -margin) and its one-sided
p-value exceeds FUTILITY_P (0.9).
"""
from __future__ import annotations

from typing import Any

import numpy as np

import ml8
from common import clustered_bootstrap, recording_of

COMPARATORS = ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer")
TESTS = ml8.SUPERIOR + tuple(ml8.NI)
LOOKS = (1000, 2000, 3000)
NOMINAL = (0.00068, 0.01609, 0.04518)
FUTILITY_P = 0.9


def tests(rows: list[dict[str, Any]], seed: int, alpha: float) -> dict[str, Any]:
    """The 48 tests on ``rows`` ({"name", "m": {slot: metrics}}, slots "ml" and the comparators) at level alpha."""
    cl = [recording_of(r["name"]) for r in rows]
    out: dict[str, Any] = {}
    for c in COMPARATORS:
        res = {}
        for m in TESTS:
            a = np.array([r["m"]["ml"][m] for r in rows])
            b = np.array([r["m"][c][m] for r in rows])
            diff = (a - b) if ml8.HIGHER.get(m) else (b - a)
            margin = max(ml8.NI[m][0] * abs(b.mean()), ml8.NI[m][1]) if m in ml8.NI else 0.0
            t = clustered_bootstrap(diff, cl, margin, alpha, seed)
            p = t.p_ni if m in ml8.NI else t.p_sup
            res[m] = {"test": "NI" if m in ml8.NI else "sup", "diff": float(diff.mean()), "margin": float(margin),
                      "ci": [t.ci_low, t.ci_high], "p": float(p), "pass": bool(p < alpha and diff.mean() > -margin),
                      "wrong_side": bool(diff.mean() <= -margin and p > FUTILITY_P)}
        out[c] = {"tests": res, "pass": all(v["pass"] for v in res.values())}
    return out


def look(rows: list[dict[str, Any]], k: int, seed: int) -> dict[str, Any]:
    """Look k (0-based) on its first LOOKS[k] windows: PASS, FUTILITY (k < 2) or CONTINUE (k < 2) / FAIL (k = 2)."""
    n = LOOKS[k]
    if len(rows) < n:
        raise ValueError(f"look {k + 1} needs {n} windows, got {len(rows)}")
    t = tests(rows[:n], seed, NOMINAL[k])
    passed = sum(v["pass"] for c in t.values() for v in c["tests"].values())
    all_pass = passed == len(COMPARATORS) * len(TESTS)
    wrong = [f"{c}:{m}" for c, cc in t.items() for m, v in cc["tests"].items() if v["wrong_side"]]
    if all_pass:
        decision = "PASS"
    elif k == len(LOOKS) - 1:
        decision = "FAIL"
    elif wrong:
        decision = "FUTILITY"
    else:
        decision = "CONTINUE"
    return {"look": k + 1, "n_windows": n, "nominal_alpha": NOMINAL[k], "passed": passed,
            "of": len(COMPARATORS) * len(TESTS), "decision": decision, "wrong_side": wrong, "comparators": t}
