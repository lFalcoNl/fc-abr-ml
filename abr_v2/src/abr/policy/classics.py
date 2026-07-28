"""Canonical classical ABR baselines (Python reference implementations).

These are faithful, un-nerfed reference versions of EWMA (rate), BOLA (buffer, Spiteri et al.), and
RobustMPC (Yin et al.), used for in-repo unit tests and fast simulator smoke checks. The headline
evaluation uses the browser testbed's canonical JavaScript baselines on identical episodes; these Python
versions exist so the package is self-testable without the browser.
"""

from __future__ import annotations

import math

from abr.config import LadderConfig
from abr.policy.base import State


class EWMAPolicy:
    """Rate-based control: pick the highest rung sustainable at a safety-discounted EWMA of goodput."""

    def __init__(self, ladder: LadderConfig, alpha: float = 0.25, safety: float = 0.85) -> None:
        """Configure the EWMA smoothing and the safety discount."""
        self._ladder = ladder
        self._alpha = alpha
        self._safety = safety
        self._ewma: float | None = None

    @property
    def name(self) -> str:
        """Controller name."""
        return "ewma"

    def reset(self) -> None:
        """Clear the EWMA estimate."""
        self._ewma = None

    def decide(self, state: State) -> int:
        """Pick the top rung whose bitrate is at most the safety-discounted EWMA goodput."""
        tp = state.throughput_kbps
        self._ewma = tp if self._ewma is None else self._alpha * tp + (1 - self._alpha) * self._ewma
        budget = self._safety * self._ewma
        chosen = 0
        for r, br in enumerate(self._ladder.bitrates_kbps):
            if br <= budget:
                chosen = r
        return chosen


class BOLAPolicy:
    """Buffer-based control (BOLA-BASIC, Spiteri et al., INFOCOM 2016): a Lyapunov ratio rule."""

    def __init__(self, ladder: LadderConfig, buffer_target_s: float = 12.0, gamma: float = 5.0) -> None:
        """Configure the buffer target and the BOLA V/gamma tradeoff."""
        self._ladder = ladder
        self._buffer_target = buffer_target_s
        # BOLA parameters derived from the ladder: utilities are ln(bitrate / bitrate_min).
        self._util = [math.log(br / ladder.bitrates_kbps[0]) for br in ladder.bitrates_kbps]
        self._gp = gamma
        # V normalizes so the highest rung is chosen only near a full buffer.
        u_max = self._util[-1]
        self._v = (buffer_target_s - 1.0) / (u_max + self._gp)

    @property
    def name(self) -> str:
        """Controller name."""
        return "bola"

    def reset(self) -> None:
        """BOLA is memoryless across segments (buffer is supplied in the state)."""

    def decide(self, state: State) -> int:
        """Pick the rung maximizing the BOLA objective ``(V*(util+gp) - buffer) / size``."""
        seg = self._ladder.segment_duration_s
        best_r, best_score = 0, -math.inf
        for r, br in enumerate(self._ladder.bitrates_kbps):
            size = br * seg  # proportional segment size
            score = (self._v * (self._util[r] + self._gp) - state.buffer_s) / size
            if score > best_score:
                best_score, best_r = score, r
        return best_r


class RobustMPCPolicy:
    """Model-predictive control on a robust (harmonic-mean, discounted) goodput estimate (Yin et al.)."""

    def __init__(self, ladder: LadderConfig, discount: float = 0.9) -> None:
        """Configure the robustness discount on the harmonic-mean bandwidth estimate."""
        self._ladder = ladder
        self._discount = discount

    @property
    def name(self) -> str:
        """Controller name."""
        return "robust_mpc"

    def reset(self) -> None:
        """No cross-segment state (the goodput history is supplied in the state)."""

    def decide(self, state: State) -> int:
        """Pick the top rung sustainable under a discounted harmonic-mean goodput estimate."""
        hist = state.throughput_history_kbps or (state.throughput_kbps,)
        vals = [x for x in hist if x > 1e-9]
        if not vals:
            return 0
        harmonic = len(vals) / sum(1.0 / x for x in vals)
        budget = self._discount * harmonic
        chosen = 0
        for r, br in enumerate(self._ladder.bitrates_kbps):
            if br <= budget:
                chosen = r
        return chosen
