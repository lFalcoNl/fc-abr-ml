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
    """RobustMPC (Yin et al., SIGCOMM 2015): receding-horizon QoE optimization.

    The real algorithm, not a rate rule. At each segment it

    1. forms a throughput prediction from the harmonic mean of the recent window, then
       divides it by ``1 + max_error`` where ``max_error`` is the largest relative
       prediction error observed over that window. That division is what makes it
       *Robust*: the forecast is discounted by its own recent worst case rather than
       by a fixed constant.
    2. enumerates bitrate sequences over the next ``horizon`` segments, simulating the
       buffer through the same recursion the environment uses, and
    3. scores each sequence with the paper's linear QoE, then plays the FIRST rung of
       the best sequence and re-plans at the next segment.

    Step 2 is solved by exact dynamic programming over (step, buffer, last rung) with the
    buffer on a fine grid, which is equivalent to the enumeration in the original work but
    polynomial rather than ``n_rungs ** horizon``.

    This replaces a 12-line stub that took a harmonic mean, scaled it by a constant and
    returned the highest rung underneath, never reading the buffer and never planning.
    Comparisons against that stub were not comparisons against model-predictive control.
    """

    def __init__(self, ladder: LadderConfig, horizon: int = 5, mu: float = 16.0,
                 buffer_grid_s: float = 0.25) -> None:
        """Configure the planning horizon, the QoE rebuffer weight and the buffer grid."""
        self._ladder = ladder
        self._horizon = int(horizon)
        self._mu = float(mu)
        self._grid = float(buffer_grid_s)
        self._errors: list[float] = []
        self._last_pred: float | None = None

    @property
    def name(self) -> str:
        """Controller name."""
        return "robust_mpc"

    def reset(self) -> None:
        """Clear the prediction-error history used by the robustness discount."""
        self._errors.clear()
        self._last_pred = None

    def _robust_throughput(self, state: State) -> float:
        """Harmonic-mean forecast divided by (1 + max recent relative error)."""
        hist = [x for x in (state.throughput_history_kbps or ()) if x > 1e-9]
        if not hist:
            hist = [state.throughput_kbps] if state.throughput_kbps > 1e-9 else []
        if not hist:
            return 0.0
        if self._last_pred is not None and state.throughput_kbps > 1e-9:
            self._errors.append(abs(self._last_pred - state.throughput_kbps) / state.throughput_kbps)
            if len(self._errors) > len(hist):
                self._errors.pop(0)
        harmonic = len(hist) / sum(1.0 / x for x in hist)
        self._last_pred = harmonic
        max_err = max(self._errors) if self._errors else 0.0
        return harmonic / (1.0 + max_err)

    def decide(self, state: State) -> int:
        """Plan over the horizon on the robust forecast and play the first rung."""
        tp = self._robust_throughput(state)
        if tp <= 1e-9:
            return 0
        seg = self._ladder.segment_duration_s
        cap = self._ladder.buffer_cap_s
        rates = self._ladder.bitrates_kbps
        n_r = self._ladder.n_rungs
        dl = [rates[r] * seg / tp for r in range(n_r)]       # download time at the forecast
        quality = [rates[r] / 1000.0 for r in range(n_r)]    # Mb/s, the QoE quality term

        memo: dict[tuple[int, int, int], float] = {}

        def value(step: int, buf_q: int, last: int) -> float:
            """Best achievable QoE over the remaining horizon from this state."""
            if step == self._horizon:
                return 0.0
            key = (step, buf_q, last)
            hit = memo.get(key)
            if hit is not None:
                return hit
            buf = buf_q * self._grid
            best = -1e18
            for r in range(n_r):
                rebuf = max(0.0, dl[r] - buf)
                nxt = min(cap, max(0.0, buf - dl[r]) + seg)
                reward = quality[r] - self._mu * rebuf - abs(quality[r] - quality[last])
                total = reward + value(step + 1, int(round(nxt / self._grid)), r)
                if total > best:
                    best = total
            memo[key] = best
            return best

        buf0 = int(round(state.buffer_s / self._grid))
        best_r, best_v = 0, -1e18
        for r in range(n_r):
            rebuf = max(0.0, dl[r] - state.buffer_s)
            nxt = min(cap, max(0.0, state.buffer_s - dl[r]) + seg)
            reward = quality[r] - self._mu * rebuf - abs(quality[r] - quality[state.last_rung])
            total = reward + value(1, int(round(nxt / self._grid)), r)
            if total > best_v:
                best_v, best_r = total, r
        _ = buf0
        return best_r
