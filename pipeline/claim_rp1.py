"""The RP1 claim (PREREG_RP1.md section 3): the real-player test of h1 against TTP-MPC (the Fugu approximation).

Primary (decides PASS): PREREG6's registered tier against TTP-MPC, unchanged: stall count and stalled share
superior; linear QoE non-inferior (2% of |TTP-MPC mean|); rebuffer time, rebuffer ratio and longest stall
non-inferior (max(10%, 0.05 s), 10%, max(10%, 0.05 s)); startup non-inferior (max(10%, 0.25 s)).
Secondary (reported, decides nothing): strict superiority on QoE and all five stall metrics (claim6.STRICT).

Rows have one ML session per window (seed i mod 5), passed as ml_s0, so the "mean" and "ml_s0" units coincide.
Same statistic as every earlier claim: one-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05.
"""
from __future__ import annotations

from typing import Any

from claim6 import PREREG6_SPEC, STRICT, claim6

PRIMARY = {"ttp_mpc": dict(PREREG6_SPEC["ttp_mpc"])}
SECONDARY = {"ttp_mpc": dict(STRICT)}


def claim_rp1(rows: list[dict[str, Any]], seed: int) -> dict[str, Any]:
    primary = claim6(rows, PRIMARY, seed=seed, n_seeds=1)
    secondary = claim6(rows, SECONDARY, seed=seed + 50000, n_seeds=1)
    return {**primary, "secondary": secondary}
