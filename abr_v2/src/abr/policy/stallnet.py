"""The next-download stall classifier of RC-ABR 8 and 9 (inference only).

Trained by ``pipeline/stallnet8.py`` and ``pipeline/stallnet9.py`` on TRAIN windows, with a counterfactual label for
every rung: would fetching it next stall, replayed on the training trace from an exact copy of the player state
under rule A1. At a decision it gives each rung's probability of stalling; the controller forbids rungs above a cap.
"""
from __future__ import annotations

import math
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.rcabr6 import features6


def stall_inputs(sizes_kbit: list[float], dls_s: list[float], rtts_ms: list[float], buffer_s: float,
                 sizes_ahead_kbit: Any, ladder: LadderConfig) -> NDArray[np.float32]:
    """(rungs, 32) classifier inputs of one decision; every input is causal.

    features6 with the session context, then per rung: the start buffer (after the full-buffer wait) / 10,
    log(the rung's next segment size / (level x segment duration)), the rung index / (rungs - 1) and the last RTT /
    100 ms.
    """
    f, lvl = features6(sizes_kbit, dls_s, rtts_ms, context=True)
    start = min(buffer_s, ladder.buffer_cap_s - ladder.segment_duration_s) if REAL_TIME_PLAYBACK else buffer_s
    rows = []
    for r in range(ladder.n_rungs):
        sz = float(sizes_ahead_kbit[0][r])
        rows.append(np.concatenate([f, [start / 10.0, math.log(max(sz, 1.0) / (lvl * ladder.segment_duration_s)),
                                         r / (ladder.n_rungs - 1), (rtts_ms[-1] if rtts_ms else 50.0) / 100.0]]))
    return np.asarray(rows, dtype=np.float32)


class StallNet:
    """Numpy forward of a trained classifier: standardised inputs -> two ReLU layers of 128 -> logistic."""

    def __init__(self, path: str) -> None:
        import torch
        d = torch.load(path, map_location="cpu", weights_only=False)    # our own checkpoint (numpy mu/sd)
        self.mu, self.sd = d["mu"], d["sd"]
        self.w = [d["state"][f"{i}.weight"].numpy() for i in (0, 2, 4)]
        self.b = [d["state"][f"{i}.bias"].numpy() for i in (0, 2, 4)]

    def prob(self, x: NDArray[Any]) -> NDArray[Any]:
        """Stall probability of each input row."""
        h = (x - self.mu) / self.sd
        for i in range(3):
            h = h @ self.w[i].T + self.b[i]
            if i < 2:
                h = np.maximum(h, 0.0)
        return 1.0 / (1.0 + np.exp(-h[:, 0]))
