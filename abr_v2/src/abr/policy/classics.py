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
    """Rate-based control in the canonical dash.js ThroughputRule form.

    The deployed rule estimates sustainable goodput as the HARMONIC mean of a
    sliding window of recent segment throughputs, not an arithmetic EWMA. The
    harmonic mean is the standard choice in this literature (Yin et al. use it
    for the MPC forecast, dash.js for its throughput rule) because it is
    dominated by the slow samples, which is the correct bias for a bound on what
    the link will deliver. It is then scaled by dash.js's bandwidth safety
    factor, default 0.9, and the highest rung underneath is selected.

    The previous implementation used an arithmetic EWMA with alpha = 0.25 and a
    0.85 discount. An arithmetic mean over-weights fast samples, which makes a
    rate rule look more reckless than the deployed one actually is.
    """

    def __init__(self, ladder: LadderConfig, window: int = 5, safety: float = 0.9) -> None:
        """Configure the sliding-window length and the bandwidth safety factor."""
        self._ladder = ladder
        self._window = int(window)
        self._safety = float(safety)
        self._hist: list[float] = []

    @property
    def name(self) -> str:
        """Controller name."""
        return "ewma"

    def reset(self) -> None:
        """Clear the throughput window."""
        self._hist.clear()

    def decide(self, state: State) -> int:
        """Pick the top rung sustainable at the safety-scaled harmonic-mean goodput."""
        if state.throughput_kbps > 1e-9:
            self._hist.append(state.throughput_kbps)
            if len(self._hist) > self._window:
                self._hist.pop(0)
        vals = self._hist or [x for x in (state.throughput_history_kbps or ()) if x > 1e-9]
        if not vals:
            return 0
        harmonic = len(vals) / sum(1.0 / x for x in vals)
        budget = self._safety * harmonic
        chosen = 0
        for r, br in enumerate(self._ladder.bitrates_kbps):
            if br <= budget:
                chosen = r
        return chosen


class BOLAPolicy:
    """BOLA (Spiteri, Urgaonkar and Sitaraman, INFOCOM 2016) as deployed in dash.js.

    The Lyapunov rule chooses the rung maximising

        (Vp * (u_m + gp) - N) / S_m

    with ``N`` the buffer in SEGMENTS, ``S_m`` the segment size and
    ``u_m = ln(S_m / S_0) + 1`` the logarithmic utility, so the lowest rung has
    utility 1. ``gp`` and ``Vp`` are derived from the buffer capacity by the two
    constraints the paper states: the lowest rung is chosen at an empty buffer
    and the highest at a full one.

    Two corrections against the previous implementation, both of which made it a
    strawman rather than a baseline:

    * It worked in seconds while the derivation is in segments, and took the
      buffer target from a hardcoded 12 s against a 15 s capacity, so V was
      calibrated to demand the top rung at a buffer the player reaches
      routinely. On a 5 Mb/s channel with a 12 s buffer it selected the 16 Mb/s
      rung, 3.2 times the available bandwidth.
    * It had no throughput safeguard. The deployed dash.js rule caps the BOLA
      choice by what the measured throughput can sustain, which Spiteri et al.
      describe in Section VI as required in practice; without it the rule stalls
      whenever the buffer is healthy and the channel is not.

    The safeguard is the published one: compute the rung the safety-discounted
    throughput supports and never exceed it while the buffer is below the
    target, which is exactly when a wrong choice cannot be absorbed.
    """

    def __init__(self, ladder: LadderConfig, safety: float = 0.9, tp_window: int = 5,
                 buffer_target_s: float | None = None) -> None:
        """Derive the Lyapunov parameters from a buffer target (default: the full capacity).

        The target is the buffer level at which BOLA reaches its top rung. The full capacity
        was right for the old simulator, whose buffer sat pinned at the cap; under real-time
        playback a decision sees at most the cap minus the last download, so the target is a
        validation-selected setting (scripts_val_bola_target.py).
        """
        self._ladder = ladder
        self._safety = safety
        self._tp_window = tp_window
        seg = ladder.segment_duration_s
        self._sizes = [br * seg for br in ladder.bitrates_kbps]          # kbit per segment
        self._util = [math.log(sz / self._sizes[0]) + 1.0 for sz in self._sizes]
        target = ladder.buffer_cap_s if buffer_target_s is None else float(buffer_target_s)
        n_target = target / seg                                           # target in segments
        u_max = self._util[-1]
        # the paper's two boundary conditions, in the dash.js algebraic form
        self._gp = (u_max - 1.0) / max(1e-6, n_target - 1.0)
        self._vp = 1.0 / self._gp

    @property
    def name(self) -> str:
        """Controller name."""
        return "bola"

    def reset(self) -> None:
        """BOLA is memoryless across segments (the buffer is supplied in the state)."""

    def _throughput_cap(self, state: State) -> int:
        """Highest rung the safety-discounted recent throughput sustains."""
        hist = [x for x in (state.throughput_history_kbps or ()) if x > 1e-9][-self._tp_window:]
        if not hist:
            hist = [state.throughput_kbps] if state.throughput_kbps > 1e-9 else []
        if not hist:
            return 0
        harmonic = len(hist) / sum(1.0 / x for x in hist)
        budget = self._safety * harmonic
        cap = 0
        for r, br in enumerate(self._ladder.bitrates_kbps):
            if br <= budget:
                cap = r
        return cap

    def decide(self, state: State) -> int:
        """Lyapunov choice, limited by the deployed rule's throughput safeguard."""
        n_buf = state.buffer_s / self._ladder.segment_duration_s
        best_r, best_score = 0, -math.inf
        for r in range(self._ladder.n_rungs):
            score = (self._vp * (self._util[r] + self._gp) - n_buf) / self._sizes[r]
            if score > best_score:
                best_score, best_r = score, r
        # dash.js safeguard, applied unconditionally as the deployed rule does. Exempting
        # a full buffer is not faithful and is catastrophic at this testbed's 15 s capacity:
        # at the top rung on a 1 Mb/s link one segment takes 64 s and stalls for 49 s.
        return min(best_r, self._throughput_cap(state))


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
        # download time at the forecast for each planned step: the manifest's real segment sizes when the
        # state carries them (physics v4, as the reference MPC uses actual chunk sizes), else nominal
        ahead = state.sizes_ahead_kbit
        dl_at = [[(ahead[min(j, len(ahead) - 1)][r] if ahead else rates[r] * seg) / tp for r in range(n_r)]
                 for j in range(self._horizon)]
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
            dl = dl_at[step]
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
        dl = dl_at[0]
        for r in range(n_r):
            rebuf = max(0.0, dl[r] - state.buffer_s)
            nxt = min(cap, max(0.0, state.buffer_s - dl[r]) + seg)
            reward = quality[r] - self._mu * rebuf - abs(quality[r] - quality[state.last_rung])
            total = reward + value(1, int(round(nxt / self._grid)), r)
            if total > best_v:
                best_v, best_r = total, r
        _ = buf0
        return best_r
