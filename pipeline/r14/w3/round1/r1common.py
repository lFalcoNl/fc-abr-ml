"""W3 round 1 shared setup (development only): paths, ladder install, window loading, policy build with overrides.

Imports ladder14 (unchanged). rp9 windows via r9.windows('rp9', ...) (through r13/r11), RP13 via puffer6.load('rp13').
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
LAD = HERE.parent / "ladder14"
sys.path.insert(0, str(LAD))
import ladder14 as L  # noqa: E402

L.paths()
SAMPLE = HERE / "devtrain_sample.json"
_W: dict[str, Any] = {}


def init() -> None:
    import datetime as dt

    import torch
    torch.set_num_threads(1)
    L.install()
    import puffer6
    import r13  # noqa: F401  (registers rp9)
    import r9
    import specs13
    puffer6.FIRST_DAY["rp13"] = dt.date(2023, 12, 1)
    puffer6.KEEP6["rp13"] = 6000
    puffer6.SEALED_OK = True
    _W.update(r9=r9, p6=puffer6, tcp=specs13.tcp_stats())


def window(split: str, i: int) -> Any:
    if split == "rp9":
        return _W["r9"].windows("rp9", [i])[0]
    return _W["p6"].load("rp13", [i])[0]


def ml_specs(overrides: dict[str, Any] | None = None, seeds: tuple[int, ...] = (0, 1, 2, 3, 4)) -> dict[str, Any]:
    """cand13.specs('r11c') seeds, with spec-level overrides applied to every seed. Key 'thr_scale' replaces the abandon rule's
    first argument (scale of each seed's threshold)."""
    import cand13
    sp = cand13.specs("r11c")
    out = {}
    for k in (f"ml_s{s}" for s in seeds):
        v = copy.deepcopy(sp[k])
        for f, x in (overrides or {}).items():
            if f == "thr_scale":
                rule, args = v["abandon"]
                v["abandon"] = (rule, (float(x), *args[1:]))
            elif f.startswith("_"):
                continue
            else:
                v[f] = x
        out[k] = v
    return out


def build_ml(spec: dict[str, Any], variant: dict[str, Any] | None = None) -> Any:
    """specs13.build(spec) and, if the variant asks (cap30 / lam), the planner subclass (variants.py)."""
    import specs13
    pol = specs13.build(spec)
    if variant:
        import variants
        variants.apply(getattr(pol, "inner", pol), variant)
    return pol
