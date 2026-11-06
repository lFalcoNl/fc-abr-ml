"""The learned abandonment rule and its refetch rung.

While a segment above the lowest rung downloads during playback, the rule is checked once per second (``k = 1, 2,
...`` seconds after the request). It abandons the request and re-requests the segment at ``refetch_rung`` when,
at ``persist`` consecutive checks,

1. abandoning is worth it: bytes have arrived and what is left, minus the bytes already queued in the network
   (``stale``), exceeds the refetch size plus two round trips at the current rate; and
2. either the rate is steady (the last two seconds within 20 %) and finishing at that rate would stall longer than
   refetching would (plus ``margin_s``), or the trigger network's stall probability exceeds the threshold (and,
   with a finite ``guard_s``, finishing at a cautious rate would not leave ``guard_s`` of buffer).

The trigger network sees the download's progress (elapsed time, buffer, delivered share, per-second rates, projected
stalls at the observed rates) and the session features of the forecaster (``forecaster.session_features``).

:class:`AbandonRule` gives the rule in two forms that make identical decisions: ``fetch`` runs it over a whole
download on a known capacity path (the planner's rollouts and the evaluation simulator) and ``start``/``check``
evaluate it step by step on the measurements a real player reports (the browser decider).
"""

from __future__ import annotations

import math
import statistics
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from fcabr.config import AbandonConfig, Config
from fcabr.forecaster import N_FEATURES, session_features
from fcabr.state import History
from fcabr.ttp import CapacityPath, deliver

FIRST_CHECK_S = 1.0
N_PROGRESS = 11  # progress inputs before the per-second rates
N_RATES = 6  # per-second rates in the trigger input


class TriggerNet:
    """Standardised progress features -> two hidden ReLU layers -> stall probability (numpy, float32)."""

    def __init__(self, path: Path) -> None:
        z = np.load(path)
        self.mu, self.sd = z["mu"], z["sd"]
        self.w = [z[f"w{i}"] for i in range(3)]
        self.b = [z[f"b{i}"] for i in range(3)]

    @property
    def n_inputs(self) -> int:
        return len(self.mu)

    def prob(self, x: NDArray[np.float32]) -> NDArray[np.float32]:
        """Stall probability of every row of ``x`` (batch, n_inputs)."""
        h = (x - self.mu) / self.sd
        for i in range(3):
            h = h @ self.w[i].T + self.b[i]
            if i < 2:
                h = np.maximum(h, 0.0)
        return 1.0 / (1.0 + np.exp(-h[:, 0]))


@dataclass(frozen=True)
class Fetch:
    """Outcome of one media request under the rule."""

    rung: int  # rung finally delivered
    time_s: float  # from the first request to the end of the delivered download
    final_dl_s: float  # the delivered request alone
    abandoned: bool
    wasted_s: float  # time spent on the abandoned request
    capped: bool


@dataclass(frozen=True)
class SessionContext:
    """What the rule knows about the session when a download starts."""

    features: NDArray[np.float32]
    level_kbps: float
    rtt_ms: float
    stale_kbit: float  # bytes assumed queued in the network (queue_fill x queue estimate)


def queue_estimate(h: History, cfg: AbandonConfig) -> float:
    """Bottleneck queue (kbit): ``queue_s`` seconds of the median download rate, clipped to the configured bounds."""
    tps = [s / d for s, d in zip(h.sizes_kbit, h.times_s, strict=False) if d > 1e-9]
    med = statistics.median(tps) if tps else 0.0
    return min(cfg.queue_max_kbit, max(cfg.queue_min_kbit, med * cfg.queue_s))


def session_context(h: History, cfg: AbandonConfig) -> SessionContext:
    x, level = session_features(h)
    rtt = h.rtts_ms[-1] if h.rtts_ms else 50.0
    return SessionContext(x, level, rtt, cfg.queue_fill * queue_estimate(h, cfg))


def progress_features(
    k: float,
    got: float,
    rates: Sequence[float],
    size: float,
    low_size: float,
    buffer_s: float,
    seg_s: float,
    rung: int,
    n_rungs: int,
    ctx: SessionContext,
) -> NDArray[np.float32]:
    """Trigger input at second ``k`` of a download (``rates`` = kbit received in each second so far)."""
    lvl = ctx.level_kbps
    prev = got - rates[-1] if len(rates) > 1 else 0.0
    avg = got / k
    recent = got - prev if k > FIRST_CHECK_S else avg
    left = buffer_s - k

    def stall_at(rate: float) -> float:
        return max(-30.0, min(30.0, (size - got) / max(rate, 1e-3) - left)) / 10.0

    head = [
        k / 10.0,
        buffer_s / 10.0,
        left / 10.0,
        math.log(max(size, 1.0) / (lvl * seg_s)),
        rung / (n_rungs - 1),
        got / size,
        math.log(max(avg, 1.0) / lvl),
        math.log(max(recent, 1.0) / lvl),
        stall_at(avg),
        stall_at(recent),
        ctx.rtt_ms / 100.0,
    ]
    per_s = [math.log(max(r, 1.0) / lvl) for r in rates[:N_RATES]] + [0.0] * max(0, N_RATES - len(rates))
    slowest = math.log(max(min(rates), 1.0) / lvl)
    low = max(-30.0, min(30.0, low_size / max(rates[-1], 1e-3) - (buffer_s - k))) / 10.0
    return np.concatenate(
        [
            np.asarray(head, dtype=np.float32),
            np.asarray([*per_s, slowest, low], dtype=np.float32),
            np.asarray(ctx.features, dtype=np.float32),
        ]
    )


@dataclass
class _Progress:
    """Per-download state of the stepwise rule."""

    rung: int
    sizes: list[float]
    seg_s: float
    buffer_s: float
    ctx: SessionContext
    k: float = FIRST_CHECK_S
    prev: float = 0.0
    rates: list[float] = field(default_factory=list)
    run: int = 0


class AbandonRule:
    """The learned rule of one seed, bound to the controller's session history."""

    def __init__(self, cfg: AbandonConfig, net: TriggerNet, threshold: float, history: Any) -> None:
        if net.n_inputs != N_PROGRESS + N_RATES + 2 + N_FEATURES:
            raise ValueError(f"trigger network has {net.n_inputs} inputs, expected progress + rates + session features")
        self.cfg, self.net = cfg, net
        self.threshold = threshold * cfg.threshold_scale
        self._history = history  # callable -> History (the controller's current record)
        self._step: _Progress | None = None

    @property
    def refetch_rung(self) -> int:
        return self.cfg.refetch_rung

    @property
    def refetch(self) -> int:
        """``refetch_rung`` under the name the browser decider protocol reads."""
        return self.cfg.refetch_rung

    def context(self) -> SessionContext:
        return session_context(self._history(), self.cfg)

    # ---- the condition at one check ------------------------------------------------------------------------------
    def _holds(self, p: _Progress, got: float, k: float, rtt_s: float) -> bool:
        cfg, sizes, rung, rates = self.cfg, p.sizes, p.rung, p.rates
        size, low = sizes[rung], sizes[cfg.refetch_rung]
        rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))  # since the first byte
        stale = min(p.ctx.stale_kbit, max(0.0, size - got))
        if not (got > 0.0 and size - got - stale > low + 2.0 * rate * rtt_s):
            return False
        left = p.buffer_s - k
        steady = len(rates) >= 2 and min(rates[-2:]) >= 0.8 * max(rates[-2:]) > 0.0
        # steady rate (> 0): abandon if finishing at it stalls longer than refetching would
        if (
            k >= cfg.steady_min_k_s
            and steady
            and (size - got) / rate - left > max(0.0, 2.0 * rtt_s + (stale + low) / rate - left) + cfg.margin_s
        ):
            return True
        if k < cfg.min_k_s:
            return False
        x = progress_features(k, got, rates, size, low, p.buffer_s, p.seg_s, rung, len(sizes), p.ctx)
        if float(self.net.prob(x[None, :])[0]) <= self.threshold:
            return False
        return not self._guard_blocks(size, got, rates, k, rtt_s, left)

    def _guard_blocks(
        self, size: float, got: float, rates: Sequence[float], k: float, rtt_s: float, left: float
    ) -> bool:
        if math.isinf(self.cfg.guard_s):
            return False
        rate = min(rates[-1] / max(1e-3, min(1.0, k - rtt_s)), got / max(1e-3, k - rtt_s))
        if rate <= 0.0:
            return False
        return left - (size - got) / rate >= self.cfg.guard_s

    def _step_check(self, p: _Progress, got: float, k: float, rtt_s: float) -> bool:
        p.rates.append(got - p.prev)
        held = self._holds(p, got, k, rtt_s)
        p.prev = got
        p.run = p.run + 1 if held else 0
        return p.run >= self.cfg.persist

    # ---- whole download on a known capacity path ------------------------------------------------------------------
    def fetch(
        self,
        path: CapacityPath,
        t0: float,
        rung: int,
        sizes: Sequence[float],
        rtt_s: float,
        seg_s: float,
        buffer_s: float,
        playing: bool,
        ctx: SessionContext | None = None,
    ) -> Fetch:
        """Download ``sizes[rung]`` from ``t0`` on ``path`` under the rule (``ctx``: precomputed session context)."""
        end, _, capped = deliver(path, t0, sizes[rung], rtt_s)
        if rung == 0 or not playing or self.cfg.rule == "never":
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        p = _Progress(rung, list(sizes), seg_s, buffer_s, ctx if ctx is not None else self.context())
        k = FIRST_CHECK_S
        while t0 + k < end:
            _, got, _ = deliver(path, t0, sizes[rung], rtt_s, stop_at=t0 + k)
            if self._step_check(p, got, k, rtt_s):
                t1 = t0 + k
                end2, _, capped2 = deliver(path, t1, sizes[self.cfg.refetch_rung], rtt_s)
                return Fetch(self.cfg.refetch_rung, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)

    # ---- step by step, on a real player's measurements ------------------------------------------------------------
    def start(self, rung: int, sizes: Sequence[float], seg_s: float, buffer_s: float, playing: bool) -> None:
        """A download starts (``buffer_s`` = buffer when the request was sent)."""
        active = rung > 0 and playing and self.cfg.rule != "never"
        self._step = _Progress(rung, list(sizes), seg_s, buffer_s, self.context()) if active else None

    def check(self, k: float, got_kbit: float, rtt_s: float) -> bool:
        """Whether to abandon at second ``k`` (``got_kbit`` received; ``rtt_s`` = this request's time to first byte)."""
        p = self._step
        if p is None:
            return False
        if abs(k - p.k) > 1e-9:
            raise ValueError(f"checks come every whole second: expected k={p.k}, got {k}")
        p.k = k + 1.0
        if self._step_check(p, got_kbit, k, rtt_s):
            self._step = None
            return True
        return False


def build_abandon(cfg: Config, seed: int, history: Callable[[], History]) -> AbandonRule:
    """The configured abandonment rule of one seed, reading the controller's session history."""
    return AbandonRule(cfg.abandon, TriggerNet(cfg.model_path("trigger", seed)), cfg.abandon.thresholds[seed], history)
