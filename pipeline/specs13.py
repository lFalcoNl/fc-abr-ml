#!/usr/bin/env python3
"""R13's comparator pool (R13_DESIGN.md section 1) and its builder.

The pool: Fugu (``abr.policy.fugu13.FuguPolicy``, Puffer's TTP and stochastic MPC), BBA (Puffer's linear BBA), MPC,
RobustMPC, BOLA and Pensieve-Puffer. The last four are PREREG9's frozen settings (``specs8.comparators()``); TTP-MPC
and TTP-MPC6, approximations of Fugu, leave the pool. Every comparator plays with the player's rule A1.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))

P13 = PIPE / "p13"
KEEP8 = ("mpc", "robustmpc", "bola", "pensieve_puffer")
POOL = ("fugu", "bba", *KEEP8)
FUGU = {"kind": "fugu13", "ttp": "pipeline/p13/fugu_ttp.json", "startup": "lowest"}
BBA = {"kind": "bba13", "lower": 0.2, "upper": 0.8, "startup": "own"}


def pool(overrides: dict[str, dict[str, Any]] | None = None) -> dict[str, dict[str, Any]]:
    import specs8
    c8 = specs8.comparators()
    out = {"fugu": dict(FUGU), "bba": dict(BBA), **{k: c8[k] for k in KEEP8}}
    for k, v in (overrides or {}).items():
        out[k] = {**out[k], **v}
    return out


def tcp_stats() -> dict[str, float]:
    return json.loads((P13 / "tcp_stats.json").read_text())


def build(spec: dict[str, Any]) -> Any:
    """A fugu13 / bba13 spec here; any other kind through r11.build (the ML and PREREG9's comparators)."""
    kind = spec["kind"]
    if "refetch_frac" in spec:                        # R13: learned11's trigger with the graded refetch (abandon13)
        pol = build({k: v for k, v in spec.items() if k not in ("refetch_frac", "refetch_margin_s")})
        pol.fetch_rule = learned13(spec, getattr(pol, "inner", pol))
        return pol
    if any(k in spec for k in ("ssim_w", "max_up", "max_up_after")):     # RC-ABR 13 (abr.policy.rcabr13)
        import metrics13
        import r11

        from abr.policy.rcabr13 import upgrade
        extra = ("ssim_w", "ssim_var_w", "max_up", "max_up_after", "after_n")
        pol = r11.build({k: v for k, v in spec.items() if k not in extra})
        upgrade(getattr(pol, "inner", pol), metrics13.table(), float(spec.get("ssim_w", 0)),
                float(spec.get("ssim_var_w", 0)), int(spec.get("max_up", 0)), int(spec.get("max_up_after", 0)),
                int(spec.get("after_n", 0)))
        return pol
    if kind not in ("fugu13", "bba13"):
        import r11
        return r11.build(spec)
    from startup_fairness import StartupLowest

    from abr.config import Config
    from abr.policy.fugu13 import TTP13, FuguPolicy, LinearBBA
    lad = Config().ladder
    if kind == "fugu13":
        import metrics13
        pol: Any = FuguPolicy(TTP13.load(PIPE.parent / spec["ttp"]), lad, metrics13.table(),
                              horizon=int(spec.get("horizon", 5)))
    else:
        pol = LinearBBA(lad, float(spec["lower"]), float(spec["upper"]))
    pol.fetch_rule = None
    return StartupLowest(pol) if spec.get("startup", "own") == "lowest" else pol


def learned13(spec: dict[str, Any], pol: Any) -> Any:
    """``abandon13.fetch_learned13`` from a learned11 spec plus ``refetch_frac`` / ``refetch_margin_s``."""
    from abr.eval.abandon13 import fetch_learned13
    from abr.policy.stallnet import StallNet
    rule, args = spec["abandon"]
    if rule != "learned11":
        raise ValueError("the graded refetch extends learned11")
    ts, margin, fill, guard, min_k, smk, persist = args
    return fetch_learned13(pol, StallNet(str(PIPE.parent / spec["abandon_net"])),
                           float(spec["abandon_threshold"]) * ts, margin, fill, guard, min_k, smk, int(persist),
                           float(spec["refetch_frac"]), float(spec.get("refetch_margin_s", 1.0)))


def needs_tcp(pol: Any) -> Any:
    """The Fugu policy inside ``pol`` (StartupLowest-wrapped or not), or None."""
    from abr.policy.fugu13 import FuguPolicy
    inner = getattr(pol, "inner", pol)
    return inner if isinstance(inner, FuguPolicy) else None
