"""Round 5 build: round 4's build plus the startup fill cap (variant key "fill_cap": c).

fill_cap c: during the startup fill (state.playing False; dp0 path: the DP scores the fill with the true buffer) a rung r > 0 is allowed only if
the planner's median-forecast download time of the next segment, rtt + size[r] / step_rates[MEDIAN, 0], is <= c x segment duration. Rung 0 always.
"""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round4"))
import r4common as R4  # noqa: E402

C = R4.C


def _fill_cap(base: type, c: float) -> type:
    from abr.policy.rcabr9 import MEDIAN

    class FillCap(base):                                    # type: ignore[valid-type, misc]
        def _plan(self, step_rates: Any, state: Any, sizes: Any, rtts: Any) -> Any:
            self._med_dl = state.rtt_ms / 1000.0 + np.asarray(sizes[0], dtype=np.float64) / float(step_rates[MEDIAN, 0])
            return super()._plan(step_rates, state, sizes, rtts)

        def scores(self, state: Any) -> Any:
            if state.playing:
                return super().scores(state)
            keep = (self._start_s, self._n_playing, self._stalled)
            s2 = dataclasses.replace(state, playing=True, buffer_s=max(float(state.buffer_s), 0.0))
            self._med_dl = None
            out = super().scores(s2)
            self._start_s, self._n_playing, self._stalled = None, keep[1], keep[2]
            if out is not None and self._med_dl is not None:
                ok = self._med_dl <= c * float(self._lad.segment_duration_s)
                ok[0] = True
                out = np.where(ok, out, -np.inf)
            return out
    return FillCap


def build_ml(spec: dict[str, Any], variant: dict[str, Any]) -> Any:
    if variant.get("fill_cap") is not None:
        assert variant["startup"] == "dp0"
        import specs13
        import variants as V
        pol = specs13.build(spec)
        inner = getattr(pol, "inner", pol)
        V.apply(inner, {"lam": variant["lam"]})
        inner.__class__ = _fill_cap(type(inner), float(variant["fill_cap"]))
        return pol
    return R4.build_ml(spec, variant)
