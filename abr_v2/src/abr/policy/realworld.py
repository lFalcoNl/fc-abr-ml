"""Deployed or reference ABR algorithms used as competitors in the real-scenario study.

Each follows its paper or its open-source player. Buffer thresholds stated for a different buffer size
are scaled to this testbed's 15 s buffer by one rule, written in evidence/real10/BASELINES.md: a threshold
given as a share of the original buffer keeps that share. The repository already has the dash.js
ThroughputRule (classics.EWMAPolicy), BOLA with the dash.js safeguard (classics.BOLAPolicy) and RobustMPC
(classics.RobustMPCPolicy). This module adds:

* BBA-0, Huang, Johnson, Mullen, McKeown, Watson, ACM SIGCOMM 2014 (the Netflix buffer-based experiment);
* DYNAMIC, the dash.js default rule, Spiteri, Sitaraman, Sparacio, ACM MMSys 2018: the throughput rule
  while the buffer is low, BOLA once it is high, with hysteresis;
* the hls.js default estimator and choice (``EwmaBandWidthEstimator``: fast and slow EWMAs with
  half-lives of 3 s and 9 s, minimum of the two, bandwidth factor 0.95 and up-switch factor 0.7);
* FESTIVE, Jiang, Sekar, Zhang, ACM CoNEXT 2012: harmonic-mean estimate, gradual up-switching and the
  stability/efficiency score with alpha = 12.
"""

from __future__ import annotations

import math

from abr.config import LadderConfig
from abr.policy.base import State
from abr.policy.classics import BOLAPolicy, EWMAPolicy


def _highest_below(ladder: LadderConfig, budget_kbps: float) -> int:
    chosen = 0
    for r, br in enumerate(ladder.bitrates_kbps):
        if br <= budget_kbps:
            chosen = r
    return chosen


class BBA0Policy:
    """BBA-0: a rate map from the buffer, with the paper's reservoir and cushion.

    Paper values for a 240 s buffer: reservoir 90 s, cushion 126 s (upper reservoir 24 s). Scaled by
    share to the 15 s buffer: reservoir 5.625 s, cushion 7.875 s. The chunk-change rule is the paper's:
    move only when the mapped rate crosses the next rung above or below the previous one.
    """

    def __init__(self, ladder: LadderConfig, reservoir_s: float | None = None, cushion_s: float | None = None) -> None:
        """Default thresholds are the paper's shares of the buffer."""
        self._lad = ladder
        cap = ladder.buffer_cap_s
        self._r = reservoir_s if reservoir_s is not None else cap * 90.0 / 240.0
        self._c = cushion_s if cushion_s is not None else cap * 126.0 / 240.0

    @property
    def name(self) -> str:
        """Controller name."""
        return "bba0"

    def reset(self) -> None:
        """Memoryless apart from the previous rung, which the state carries."""

    def decide(self, state: State) -> int:
        """The BBA-0 rule (Huang et al., Algorithm 1)."""
        rates = self._lad.bitrates_kbps
        r_min, r_max = rates[0], rates[-1]
        prev = state.last_rung
        buf = state.buffer_s
        if buf <= self._r:
            return 0
        if buf >= self._r + self._c:
            return self._lad.n_rungs - 1
        f = r_min + (r_max - r_min) * (buf - self._r) / self._c
        rate_plus = rates[min(prev + 1, len(rates) - 1)]
        rate_minus = rates[max(prev - 1, 0)]
        if f >= rate_plus:
            return max(i for i, x in enumerate(rates) if x < f) if any(x < f for x in rates) else 0
        if f <= rate_minus:
            return min(i for i, x in enumerate(rates) if x > f)
        return prev


class DynamicPolicy:
    """dash.js DYNAMIC: ThroughputRule below the low threshold, BOLA above the high one (10 s / 5 s)."""

    def __init__(self, ladder: LadderConfig, bola_target_s: float | None = None,
                 high_s: float = 10.0, low_s: float = 5.0) -> None:
        """Thresholds are the published dash.js values; they fit inside the 15 s buffer unchanged."""
        self._tp = EWMAPolicy(ladder)
        self._bola = BOLAPolicy(ladder, buffer_target_s=bola_target_s)
        self._high, self._low = high_s, low_s
        self._use_bola = False

    @property
    def name(self) -> str:
        """Controller name."""
        return "dashjs_dynamic"

    def reset(self) -> None:
        """Start in throughput mode, as dash.js does."""
        self._tp.reset()
        self._bola.reset()
        self._use_bola = False

    def decide(self, state: State) -> int:
        """Switch rules with hysteresis, then decide."""
        tp_choice = self._tp.decide(state)          # keeps the throughput window updated every segment
        if self._use_bola and state.buffer_s < self._low:
            self._use_bola = False
        elif not self._use_bola and state.buffer_s >= self._high:
            self._use_bola = True
        return self._bola.decide(state) if self._use_bola else tp_choice


class _Ewma:
    """hls.js ``EWMA``: alpha from a half-life in seconds, weight = sample duration, zero-bias corrected."""

    def __init__(self, half_life_s: float) -> None:
        self._alpha = math.exp(math.log(0.5) / half_life_s)
        self._est = 0.0
        self._total_w = 0.0

    def sample(self, weight_s: float, value: float) -> None:
        a = self._alpha ** weight_s
        self._est = value * (1 - a) + a * self._est
        self._total_w += weight_s

    def estimate(self) -> float:
        zero_factor = 1 - self._alpha ** self._total_w
        return self._est / zero_factor if zero_factor > 0 else self._est


class HlsJsPolicy:
    """hls.js default ABR: min of fast (3 s) and slow (9 s) EWMAs; factor 0.95, up-switch factor 0.7."""

    def __init__(self, ladder: LadderConfig, fast_s: float = 3.0, slow_s: float = 9.0,
                 factor: float = 0.95, up_factor: float = 0.7, default_kbps: float = 500.0) -> None:
        """hls.js defaults: abrEwmaFastVoD, abrEwmaSlowVoD, abrBandWidthFactor, ...UpFactor, ...DefaultEstimate."""
        self._lad = ladder
        self._fast_s, self._slow_s = fast_s, slow_s
        self._factor, self._up = factor, up_factor
        self._default = default_kbps
        self.reset()

    @property
    def name(self) -> str:
        """Controller name."""
        return "hlsjs"

    def reset(self) -> None:
        """Fresh estimators."""
        self._fast = _Ewma(self._fast_s)
        self._slow = _Ewma(self._slow_s)
        self._n_seen = 0

    def decide(self, state: State) -> int:
        """Pick the highest rung under the factor-scaled estimate (up-switches use the smaller factor)."""
        hist = state.throughput_history_kbps or ()
        while self._n_seen < len(hist):
            tp = hist[self._n_seen]
            if tp > 1e-9:
                # duration of that download: nominal segment size over its measured throughput
                rung_kbps = self._lad.bitrates_kbps[state.last_rung]
                dur = max(0.05, rung_kbps * self._lad.segment_duration_s / tp)
                self._fast.sample(dur, tp)
                self._slow.sample(dur, tp)
            self._n_seen += 1
        est = min(self._fast.estimate(), self._slow.estimate()) if self._n_seen else self._default
        down = _highest_below(self._lad, self._factor * est)
        up = _highest_below(self._lad, self._up * est)
        return up if up > state.last_rung else min(down, max(state.last_rung, up))


class FestivePolicy:
    """FESTIVE (Jiang et al., CoNEXT 2012), single player.

    Estimate: harmonic mean of the last 20 segment throughputs. Reference rung: up one level only after
    the player has stayed ``k`` segments on level ``k`` (gradual switching), down one level immediately
    when the target 0.85 x estimate is below the current rung. Final choice between the current and the
    reference rung by the score stability + alpha * efficiency, alpha = 12, where stability is 2^n with
    n the switches in the last 20 segments (plus one if switching), and efficiency is
    |b / min(p * estimate, b_ref) - 1| with b_ref the reference rung (the paper's delayed update: the reference
    rung is the efficiency target, so it scores 0 and staying put scores the relative gap to it).

    Fixed 2026-10-16 (PREREG4 amendment P3-1): the efficiency denominator was the highest rung the estimate
    supports instead of the reference rung, so from the bottom of the ladder a one-rung step up never paid for
    its stability cost and FESTIVE stayed at the lowest rung on every fast link (dev QoE 0.39).
    """

    def __init__(self, ladder: LadderConfig, window: int = 20, p: float = 0.85, alpha: float = 12.0) -> None:
        """Paper defaults."""
        self._lad = ladder
        self._window, self._p, self._alpha = window, p, alpha
        self.reset()

    @property
    def name(self) -> str:
        """Controller name."""
        return "festive"

    def reset(self) -> None:
        """Clear the switch history."""
        self._rungs: list[int] = []
        self._stay = 0

    def decide(self, state: State) -> int:
        """Gradual reference choice, then the delayed-update score."""
        hist = [x for x in (state.throughput_history_kbps or ()) if x > 1e-9][-self._window:]
        if not hist:
            self._rungs.append(0)
            return 0
        est = len(hist) / sum(1.0 / x for x in hist)
        target = self._p * est
        cur = state.last_rung
        rates = self._lad.bitrates_kbps
        ref = cur
        if rates[cur] > target and cur > 0:
            ref = cur - 1
        elif cur + 1 < len(rates) and rates[cur + 1] <= target and self._stay >= cur + 1:
            ref = cur + 1
        if ref != cur:
            w = min(target, float(rates[ref]))
            recent = self._rungs[-self._window:]
            n_sw = sum(1 for a, b in zip(recent, recent[1:], strict=False) if a != b)

            def score(b: int, switching: bool) -> float:
                stab = 2.0 ** (n_sw + (1 if switching else 0))
                eff = abs(rates[b] / max(w, 1e-9) - 1.0)
                return stab + self._alpha * eff

            if score(ref, True) >= score(cur, False):
                ref = cur
        self._stay = self._stay + 1 if ref == cur else 0
        self._rungs.append(ref)
        return ref
