"""PREREG8 policy roster: every controller built from a JSON spec, so runs are reproducible from their specs.

A spec is {"kind": ..., settings...}; the kinds:
- "ml6": RC-ABR 6 from ml6.ml_policy (settings: net_path, ttp_net, horizon, risk_tau, planner, stall_weight, ...);
- "ttp_mpc8": the Fugu approximation with the audit's fixes (``abr.policy.comparators8.TTPMPC8``); settings
  ``net`` (a TTP .npz, its ``tail_s`` read when present), ``horizon``, ``mu``;
- "mpc8", "robustmpc8": MPC and RobustMPC with the audit's fixes (``horizon``, ``mu``);
- "bola": BOLA as deployed in dash.js (``buffer_target_s``);
- "pensieve": a Pensieve checkpoint (``net``);
- "fixed": always rung ``rung`` (a bound: the lowest rung has the smallest segments and the fullest buffer);
- "prereg6": a PREREG6 comparator exactly as frozen (``name``: ttp_mpc, ttp_mpc6, mpc or pensieve_puffer), for
  before/after comparisons.
Every kind except "ml6" and "pensieve" takes ``startup``: "lowest" (the lowest rung until playback starts, the
rule the ML uses) or "own" (the controller's own choice); it is tuned per comparator on dev data (finding A3).
The PREREG4-7 comparators stay available through ml6.comparator for reproduction.
"""
from __future__ import annotations

from typing import Any

import numpy as np

from common import REPO
from startup_fairness import StartupLowest


def load_tail(path: str) -> float | None:
    """The TTP file's conditional mean of the open last bin (``ttp8_train.py``), None for PREREG4-7 files."""
    z = np.load(str(REPO / path))
    return float(z["tail_s"]) if "tail_s" in z else None


def build(spec: dict[str, Any]) -> Any:
    from abr.config import Config
    lad = Config().ladder
    kind = spec["kind"]
    if kind == "ml6":
        import ml6
        return ml6.ml_policy(**{k: v for k, v in spec.items() if k != "kind"})
    if kind == "fixed":
        class Fixed:
            name = f"fixed{spec['rung']}"

            def reset(self) -> None:
                pass

            def decide(self, state: Any) -> int:
                return int(spec["rung"])
        return Fixed()
    if kind == "prereg6":
        import ml6
        return ml6.comparator(spec["name"], ml6.comparator_params("dev6"))
    if kind == "pensieve":
        from abr.policy.pensieve import PensievePolicy
        from abr.training.pensieve_rl import load_pensieve
        net, _ = load_pensieve(str(REPO / spec["net"]))
        return PensievePolicy(net, lad, name="pensieve")
    if kind == "ttp_mpc8":
        from abr.policy.comparators8 import TTPMPC8
        from abr.policy.ttp_mpc import load_ttp
        pol: Any = TTPMPC8(lad, load_ttp(str(REPO / spec["net"])), horizon=int(spec["horizon"]),
                           mu=float(spec.get("mu", 16.0)), tail_s=load_tail(spec["net"]))
    elif kind in ("mpc8", "robustmpc8"):
        from abr.policy.comparators8 import MPC8, RobustMPC8
        cls = MPC8 if kind == "mpc8" else RobustMPC8
        pol = cls(lad, horizon=int(spec["horizon"]), mu=float(spec.get("mu", 16.0)))
    elif kind == "bola":
        from abr.policy.classics import BOLAPolicy
        pol = BOLAPolicy(lad, buffer_target_s=float(spec["buffer_target_s"]))
    else:
        raise ValueError(f"unknown policy kind {kind!r}")
    return StartupLowest(pol) if spec.get("startup", "lowest") == "lowest" else pol
