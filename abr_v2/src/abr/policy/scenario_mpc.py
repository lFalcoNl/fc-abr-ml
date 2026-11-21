"""Scenario MPC: receding-horizon planning on the exact evaluation metric.

It plans over a throughput DISTRIBUTION instead of a single point forecast.

Why. The validation ablation of the v11 controller (scripts_val_layers.py) showed that its
decision is one learned per-rung stall probability cut at a hand threshold: the raw actor alone
stalls 122 s per real window, and the threshold makes it under-use the link elsewhere.
RobustMPC plans properly but on ONE forecast (harmonic mean divided by the worst recent error),
so it is either too bold or too timid. BOLA ignores throughput and stalls on fades.

What this does. At each segment it takes K throughput scenarios with weights (from a scenario
source: the recent empirical distribution, or a learned forecaster), solves the horizon-H
dynamic program for every scenario at once (vectorized backward induction over a buffer grid,
exactly as RobustMPC does for its single forecast), and plays the first rung with the best
RISK-ADJUSTED value across scenarios: mean, blended with the conditional value at risk of the
worst ``cvar_frac`` of scenario mass. The objective is the faithful linear QoE, including the
startup wait (a startup segment's download time is charged at mu, as in the metric), which
RobustMPC's planner does not model.
"""
from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np
import numpy.typing as npt

from abr.config import LadderConfig
from abr.policy.base import State

# A scenario source maps the causal state to (throughputs_kbps (K,), weights (K,), summing to 1).
ScenarioSource = Callable[[State], tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]]


def empirical_scenarios(window: int = 8, quantiles: Sequence[float] = (0.1, 0.3, 0.5, 0.7, 0.9)
                        ) -> ScenarioSource:
    """Scenarios = quantiles of the last ``window`` measured goodputs, equal weights."""
    qs = np.asarray(quantiles, dtype=np.float64)

    def source(state: State) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
        hist = np.asarray([x for x in (state.throughput_history_kbps or ())][-window:], dtype=np.float64)
        hist = hist[hist > 1e-9]
        if hist.size == 0:
            hist = np.asarray([max(state.throughput_kbps, 1e-6)])
        tp = np.quantile(hist, qs)
        return tp, np.full(qs.size, 1.0 / qs.size)
    return source


def with_outage(source: ScenarioSource, p_outage: float = 0.1, outage_frac: float = 0.1) -> ScenarioSource:
    """Add a link-collapse scenario (throughput = outage_frac x the scenario median).

    The collapse scenario has mass ``p_outage``. Fades from a healthy link leave no trace in the
    history (FEASIBILITY_V11), so a history-only distribution never contains one; this keeps it in
    the plan explicitly.
    """
    def src(state: State) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
        tp, w = source(state)
        med = float(np.median(tp))
        return (np.append(tp, outage_frac * med), np.append(w * (1.0 - p_outage), p_outage))
    return src


class ScenarioMPCPolicy:
    """Risk-adjusted multi-scenario MPC on the faithful linear QoE."""

    def __init__(self, ladder: LadderConfig, source: ScenarioSource, horizon: int = 5,
                 mu: float = 16.0, cvar_frac: float = 0.4, risk_weight: float = 0.5,
                 terminal_buffer_value: float = 0.0, buffer_grid_s: float = 0.25,
                 name: str = "scenario_mpc") -> None:
        self._ladder = ladder
        self._source = source
        self._h = int(horizon)
        self._mu = float(mu)
        self._cvar = float(cvar_frac)
        self._rw = float(risk_weight)
        self._tv = float(terminal_buffer_value)
        self._g = float(buffer_grid_s)
        self._name = name
        seg, cap = ladder.segment_duration_s, ladder.buffer_cap_s
        self._grid = np.arange(0.0, cap + 1e-9, self._g)                       # (B,)
        self._q = np.asarray(ladder.bitrates_kbps, dtype=np.float64) / 1000.0   # (R,) Mb/s
        self._size = np.asarray(ladder.bitrates_kbps, dtype=np.float64) * seg   # (R,) kbit
        self._switch = np.abs(self._q[:, None] - self._q[None, :])              # (R_new, R_last)

    @property
    def name(self) -> str:
        """Policy name."""
        return self._name

    def reset(self) -> None:
        """Reset the scenario source, if it has state."""
        reset = getattr(self._source, "reset", None)
        if callable(reset):
            reset()

    # one step of the playback recursion for every (scenario, buffer, rung)
    def _step(self, buf: npt.NDArray[np.float64], dl: npt.NDArray[np.float64]
              ) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
        """Buf (..., B, 1), dl (K, 1, R) -> rebuffer and next buffer, shape (K, B, R)."""
        seg, cap = self._ladder.segment_duration_s, self._ladder.buffer_cap_s
        rebuf = np.maximum(0.0, dl - buf)
        nxt = np.minimum(cap, np.maximum(0.0, buf - dl) + seg)
        return rebuf, nxt

    def _values(self, tp: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]:
        """V_1[k, b, last]: optimal QoE of steps 1..H-1 under scenario k (backward induction)."""
        k, r, b = tp.size, self._q.size, self._grid.size
        dl = (self._size[None, None, :] / np.maximum(tp, 1e-6)[:, None, None])        # (K,1,R)
        rebuf, nxt = self._step(self._grid[None, :, None], dl)                           # (K,B,R)
        idx = np.clip(np.rint(nxt / self._g).astype(np.int64), 0, b - 1)                # (K,B,R)
        base = self._q[None, None, :] - self._mu * rebuf                                 # (K,B,R)
        v = np.broadcast_to(self._tv * self._grid[None, :, None], (k, b, r)).copy()     # terminal
        kk = np.arange(k)[:, None, None]
        rr = np.arange(r)[None, None, :]
        for _ in range(self._h - 1):
            cont = v[kk, idx, rr]                                                        # (K,B,R_new)
            tot = base[:, :, :, None] + cont[:, :, :, None] - self._switch[None, None, :, :]  # (K,B,Rn,Rl)
            v = tot.max(axis=2)                                                          # (K,B,R_last)
        return v

    def decide(self, state: State) -> int:
        """Play the first rung with the best risk-adjusted value across scenarios."""
        tp, w = self._source(state)
        tp = np.asarray(tp, dtype=np.float64)
        w = np.asarray(w, dtype=np.float64)
        w = w / w.sum()
        v = self._values(tp)
        dl = self._size[None, :] / np.maximum(tp, 1e-6)[:, None]                         # (K,R)
        if state.playing:
            rebuf = np.maximum(0.0, dl - state.buffer_s)
            nxt = np.minimum(self._ladder.buffer_cap_s, np.maximum(0.0, state.buffer_s - dl)
                             + self._ladder.segment_duration_s)
            wait = rebuf
        else:   # startup fill: no stall, but the whole download is startup wait, charged at mu
            nxt = np.minimum(self._ladder.buffer_cap_s, state.buffer_s + self._ladder.segment_duration_s
                             + 0.0 * dl)
            wait = dl
        last = state.last_rung if state.throughput_history_kbps else None
        sw = self._switch[:, last][None, :] if last is not None else 0.0
        idx = np.clip(np.rint(nxt / self._g).astype(np.int64), 0, self._grid.size - 1)
        cont = v[np.arange(tp.size)[:, None], idx, np.arange(self._q.size)[None, :]]     # (K,R)
        score = self._q[None, :] - self._mu * wait - sw + cont                            # (K,R)
        mean = (w[:, None] * score).sum(axis=0)
        if self._rw <= 0.0:
            return int(np.argmax(mean))
        # CVaR over the worst cvar_frac of scenario MASS, per rung
        order = np.argsort(score, axis=0)
        cv = np.empty(self._q.size)
        for r in range(self._q.size):
            s, ws = score[order[:, r], r], w[order[:, r]]
            take = np.minimum(ws, np.maximum(0.0, self._cvar - (np.cumsum(ws) - ws)))
            cv[r] = float((take * s).sum() / max(take.sum(), 1e-12))
        return int(np.argmax((1.0 - self._rw) * mean + self._rw * cv))
