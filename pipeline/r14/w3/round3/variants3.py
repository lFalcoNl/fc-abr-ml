"""Round 3 planner variants: round 1's apply (startup dp6, lam) plus a regime-adaptive VMAF weight.

variant key "adaptive": {"a": float, "T0": kbps}: per decision, thr_est = the planner's median capacity forecast of the next segment
(step_rates[MEDIAN, 0], kbit/s); lam_eff = lam * (1 + a * clip((T0 - thr_est)/T0, 0, 1)); q = bitrate/1000 + lam_eff * meanVMAF
(used for the reward and the switch cost, as in the base planner).
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "round1"))
import variants as V  # noqa: E402


def _adaptive_class(base: type, lam: float, a: float, T0: float) -> type:
    from abr.policy.rcabr9 import MEDIAN
    br = None

    class Adaptive(base):                                   # type: ignore[valid-type, misc]
        def _plan(self, step_rates: Any, state: Any, sizes: Any, rtts: Any) -> Any:
            nonlocal br
            if br is None:
                br = np.asarray(self._lad.bitrates_kbps, dtype=np.float64) / 1000.0
            thr = float(step_rates[MEDIAN, 0])
            lam_eff = lam * (1.0 + a * min(1.0, max(0.0, (T0 - thr) / T0)))
            self._q = br + lam_eff * V.mean_vmaf()
            return super()._plan(step_rates, state, sizes, rtts)
    return Adaptive


def apply(rc: Any, variant: dict[str, Any]) -> None:
    V.apply(rc, {k: v for k, v in variant.items() if k != "adaptive"})
    ad = variant.get("adaptive")
    if ad:
        rc.__class__ = _adaptive_class(type(rc), float(variant["lam"]), float(ad["a"]), float(ad["T0"]))
