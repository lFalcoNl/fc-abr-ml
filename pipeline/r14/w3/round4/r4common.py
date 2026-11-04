"""Round 4 build: round 3's build plus startup floor variants ("startup": "dp6" | "dp4"; floor = startup-buffer seconds the DP judges the startup fill with)."""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round3"))
import r3common as R3  # noqa: E402

C = R3.C


def _startup_floor(base: type, floor: float) -> type:
    class StartupF(base):                                   # type: ignore[valid-type, misc]
        def scores(self, state: Any) -> Any:
            if state.playing:
                return super().scores(state)
            keep = (self._start_s, self._n_playing, self._stalled)
            s2 = dataclasses.replace(state, playing=True, buffer_s=max(float(state.buffer_s), floor))
            out = super().scores(s2)
            self._start_s, self._n_playing, self._stalled = None, keep[1], keep[2]
            return out
    return StartupF


def build_ml(spec: dict[str, Any], variant: dict[str, Any]) -> Any:
    """Same as round 3's, except startup dp4 (this round's own floor class; dp6 is round 1's, unchanged). dp0: the fill is scored with the TRUE buffer (max(buffer, 0)), so the DP prices the fill time as stall time.."""
    if variant.get("startup") in ("dp4", "dp0"):
        import specs13
        import variants as V
        pol = specs13.build(spec)
        inner = getattr(pol, "inner", pol)
        V.apply(inner, {"lam": variant["lam"]})
        inner.__class__ = _startup_floor(type(inner), float(variant["startup"][2:]))
        return pol
    return R3.build_ml(spec, variant)
