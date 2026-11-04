"""Step B planner variants (subclass / attribute swap on a built RC-ABR 10; nothing existing is edited).

variant keys (all optional):
  startup: "dp6"  during the startup fill (state.playing False) the policy is consulted instead of returning rung 0: RC-ABR 10's own
                  scores() on the state as if playing, with the buffer set to max(buffer, startup_buffer_s=6) (the buffer playback
                  starts with; a download in the startup phase cannot drain it, so the filters/DP judge the rung for the first
                  playing segments). Step A: the three startup segments at rung 0 are the whole ML-minus-BOLA deficit.
  lam:     float  quality term q_r = bitrate_r/1000 (Mb/s, Yin's term) + lam * meanVMAF_r (mean of the 76 segments of rung r);
                  used for both the reward and the switch cost (|q diff|), as self._q is in the base planner.
"""
from __future__ import annotations

import dataclasses
from typing import Any

import numpy as np

import ladder14 as L


def mean_vmaf() -> np.ndarray:
    return np.array([sum(row) / len(row) for row in L.VMAF])


def lam_comparable() -> float:
    """Mb/s per VMAF point such that lam x (VMAF range over the ladder) = the bitrate term's range (Mb/s) over the ladder."""
    v = mean_vmaf()
    q = np.asarray(L.BITRATES_KBPS) / 1000.0
    return float((q.max() - q.min()) / (v.max() - v.min()))


def _startup_class(base: type) -> type:
    class Startup(base):                                   # type: ignore[valid-type, misc]
        def scores(self, state: Any) -> Any:
            if state.playing:
                return super().scores(state)
            keep = (self._start_s, self._n_playing, self._stalled)
            s2 = dataclasses.replace(state, playing=True, buffer_s=max(float(state.buffer_s), float(self._lad.startup_buffer_s)))
            out = super().scores(s2)
            self._start_s, self._n_playing, self._stalled = None, keep[1], keep[2]
            return out
    return Startup


def apply(rc: Any, variant: dict[str, Any]) -> None:
    if variant.get("lam"):
        rc._q = np.asarray(rc._lad.bitrates_kbps, dtype=np.float64) / 1000.0 + float(variant["lam"]) * mean_vmaf()
    if variant.get("startup") == "dp6":
        rc.__class__ = _startup_class(type(rc))
