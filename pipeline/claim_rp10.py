"""RP10's claim: RP9's 48 tests (claim_rp9.tests, unchanged) at looks after 2000, 4000 and 6000 windows.

The tests, their statistic (one-sided recording-clustered paired bootstrap, 10,000 resamples), the nominal levels
(Lan-DeMets O'Brien-Fleming spending of one-sided 0.05 at information 1/3, 2/3 and 1: 0.00068, 0.01609, 0.04518) and
the non-binding futility rule are claim_rp9's; only the look sizes differ (PREREG_RP10.md section 3).
"""
from __future__ import annotations

from typing import Any

from claim_rp9 import COMPARATORS, FUTILITY_P, NOMINAL, TESTS, tests  # noqa: F401  (re-exported for the gate)

LOOKS = (2000, 4000, 6000)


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
