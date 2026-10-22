"""PREREG8 policy roster: every controller built from a JSON spec, so runs are reproducible from their specs.

A spec is {"kind": ..., settings...}; the kinds:
- "ml6": RC-ABR 6 from ml6.ml_policy (settings: net_path, ttp_net, horizon, risk_tau, planner, stall_weight, ...);
- "ml8": RC-ABR 8 (``abr.policy.rcabr8``), the same settings;
- "ml9": RC-ABR 9 (``abr.policy.rcabr9``), the final candidate alone: ``net_path``, ``ttp_net``, ``stall_net`` and the
  fields of ``RCABR9Config``;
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


def ml8_policy(net_path: str, horizon: int = 12, risk_tau: float = 0.10, planner: str = "dp",
               persistence: float = 0.0, stall_weight: float = 16.0, ttp_mix: float = 0.0, ttp_net: str = "",
               max_risk: float = 1.0, a1_plan: bool = False, stall_event: float = 0.0, stall_net: str = "",
               stall_cap: float = 1.0, collapse_rate: float = 0.0, collapse_frac: float = 0.25,
               stall_weight_after: float | None = None, max_dl_ratio: float = 0.0, stall_cap_after: float | None = None,
               caution_on_collapse: float = 0.0, buffer_ratio: float = 0.0, name: str = "rcabr8") -> Any:
    """RC-ABR 8 (``abr.policy.rcabr8``): ml6.ml_policy's construction, the TTP's open bin at its ``tail_s``."""
    from abr.config import Config
    from abr.policy.rcabr6 import N_CONTEXT, N_FEAT6, RCABR6Config
    from abr.policy.rcabr8 import N_FEAT8, RCABR8
    from abr.training.capacity6 import as_forecaster, load
    net, _ = load(str(REPO / net_path))
    cfg = RCABR6Config(horizon=horizon, risk_tau=risk_tau, planner=planner, persistence=persistence,
                       context=net.d_in == N_FEAT6 + N_CONTEXT, stall_weight=stall_weight, ttp_mix=ttp_mix)
    ttp, tail = None, None
    if ttp_mix > 0:
        from abr.policy.ttp_mpc import load_ttp
        ttp, tail = load_ttp(str(REPO / ttp_net)), load_tail(ttp_net)
    sn = None
    if stall_net:
        from abr.policy.stallnet import StallNet, stall_inputs
        clf, lad = StallNet(str(REPO / stall_net)), Config().ladder

        def sn(sizes: Any, dls: Any, rtts: Any, state: Any) -> Any:
            return clf.prob(stall_inputs(sizes, dls, rtts, state.buffer_s, state.sizes_ahead_kbit, lad))
    return RCABR8(as_forecaster(net), Config().ladder, cfg, name=name, grid=net.grid, ttp_nets=ttp, tail_s=tail,
                  max_risk=max_risk, rtt_history=net.d_in == N_FEAT8, a1_plan=a1_plan,
                  stall_event=stall_event, stall_net=sn, stall_cap=stall_cap, collapse_rate=collapse_rate,
                  collapse_frac=collapse_frac, stall_weight_after=stall_weight_after,
                  max_dl_ratio=max_dl_ratio, stall_cap_after=stall_cap_after, caution_on_collapse=caution_on_collapse,
                  buffer_ratio=buffer_ratio)


def build(spec: dict[str, Any]) -> Any:
    from abr.config import Config
    lad = Config().ladder
    kind = spec["kind"]
    if kind == "ml6":
        import ml6
        return ml6.ml_policy(**{k: v for k, v in spec.items() if k != "kind"})
    if kind == "ml8":
        return ml8_policy(**{k: v for k, v in spec.items() if k != "kind"})
    if kind == "ml9":
        from abr.policy.rcabr9 import RCABR9Config, load_rcabr9
        cfg = {k: v for k, v in spec.items() if k not in ("kind", "net_path", "ttp_net", "stall_net")}
        return load_rcabr9(str(REPO / spec["net_path"]), str(REPO / spec["ttp_net"]), str(REPO / spec["stall_net"]),
                           RCABR9Config(**cfg))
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
