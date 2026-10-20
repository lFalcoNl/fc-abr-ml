"""The RP2 claim (PREREG_RP2.md section 3): RP1's claim with its one defect repaired.

RP1 (claim_rp1.py) gave the rebuffer-ratio non-inferiority test a margin of 10% of TTP-MPC's mean ratio with no
minimum (about 0.00004), unlike the rebuffer-time test (minimum 0.05 s). Total stall time was tied, so that test
could not pass. The ratio is stall time over (stall time + video time), about stall / 196 s for a 49-segment
session, so the equivalent minimum margin is 0.05 s / (49 x 4.004 s) = RATIO_FLOOR. Everything else is PREREG6's
registered tier against TTP-MPC, unchanged, with the same statistic.
"""
from __future__ import annotations

from typing import Any

from claim6 import PREREG6_SPEC, STRICT, claim6

RATIO_FLOOR = 0.05 / (49 * 4.004)
PRIMARY = {"ttp_mpc": {**PREREG6_SPEC["ttp_mpc"], "rebuffer_ratio": ("NI", 0.10, RATIO_FLOOR)}}
SECONDARY = {"ttp_mpc": dict(STRICT)}


def claim_rp2(rows: list[dict[str, Any]], seed: int) -> dict[str, Any]:
    primary = claim6(rows, PRIMARY, seed=seed, n_seeds=1)
    secondary = claim6(rows, SECONDARY, seed=seed + 50000, n_seeds=1)
    return {**primary, "secondary": secondary}
