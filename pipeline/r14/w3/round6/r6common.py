"""Round 6 build: n2 (round 4) plus
R1 variant key "stall_p0": value -= 458.1 * max(0, p_stall - p0) per rung (p_stall = the stall classifier's output the planner computes, captured from it).
R2 variant key "conf_g": low-rung cap ratio 2.0 only when the next segment's capacity forecast is confident (q10/q50 of step_rates[:, 0] >= g), else 0.75.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round5"))
import r5common as R5  # noqa: E402

C = R5.C
PRICE = 458.1


def _r1(base: type, p0: float) -> type:
    class StallThr(base):                                   # type: ignore[valid-type, misc]
        def scores(self, state: Any) -> Any:
            if not hasattr(self._clf, "last"):
                inner = self._clf

                class Tap:
                    last = None

                    def prob(s, *a: Any, **k: Any) -> Any:
                        s.last = inner.prob(*a, **k)
                        return s.last
                    def __getattr__(s, n: str) -> Any:
                        return getattr(inner, n)
                self._clf = Tap()
            self._clf.last = None
            out = super().scores(state)
            p = self._clf.last
            if out is None or p is None:
                return out
            return out - PRICE * np.maximum(0.0, np.asarray(p, dtype=np.float64) - p0)
    return StallThr


def _r2(base: type, g: float, hi: float, lo: float) -> type:
    class Conf(base):                                       # type: ignore[valid-type, misc]
        def _segment_rates(self, rates: Any) -> Any:
            sr = super()._segment_rates(rates)
            from abr.policy.rcabr9 import MEDIAN
            conf = float(sr[3, 0] / max(float(sr[MEDIAN, 0]), 1e-9))        # TAUS6[3] = 0.1
            self._low_ratio = hi if conf >= g else lo
            return sr
    return Conf


def build_ml(spec: dict[str, Any], variant: dict[str, Any]) -> Any:
    pol = R5.build_ml(spec, {k: v for k, v in variant.items() if k not in ("stall_p0", "conf_g")})
    inner = getattr(pol, "inner", pol)
    if variant.get("conf_g") is not None:
        inner.__class__ = _r2(type(inner), float(variant["conf_g"]), float(spec["low_dl_ratio"]), 0.75)
    if variant.get("stall_p0") is not None:
        inner.__class__ = _r1(type(inner), float(variant["stall_p0"]))
    return pol
