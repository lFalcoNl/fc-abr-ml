"""PREREG7's claim: claim6's statistics with the replication spec (PREREG7.md section 3).

PRIMARY (the pass/fail of the look):
- strict dominance (QoE and the five stall metrics superior, startup non-inferior) over TTP-MPC (the Fugu
  approximation), MPC and Pensieve-Puffer;
- against TTP-MPC6 (data-parity predictor), PREREG6's tier: QoE and stall frequency superior, stall durations and
  startup non-inferior.

SECONDARY (registered and reported, not part of PASS): strict dominance over TTP-MPC6.
"""
from __future__ import annotations

from typing import Any

from claim6 import PREREG6_SPEC, STRICT, claim6

PRIMARY: dict[str, dict[str, Any]] = {
    "ttp_mpc": dict(STRICT),
    "ttp_mpc6": dict(PREREG6_SPEC["ttp_mpc6"]),
    "mpc": dict(STRICT),
    "pensieve_puffer": dict(STRICT),
}
SECONDARY: dict[str, dict[str, Any]] = {"ttp_mpc6": dict(STRICT)}


def claim7(rows: list[dict[str, Any]], seed: int) -> dict[str, Any]:
    """The primary claim (decides PASS) and the secondary one (reported), for the 5-seed mean and each seed."""
    primary = claim6(rows, PRIMARY, seed=seed)
    secondary = claim6(rows, SECONDARY, seed=seed + 50000)
    return {**primary, "secondary": secondary}
