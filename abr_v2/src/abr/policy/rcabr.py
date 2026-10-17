"""RC-ABR 5: the rebuilt learned controller of PREREG4 (Phase 2; audit 2026-10-16, P2.1).

One composed pipeline, no inheritance stack:

1. **Forecaster** (learned): causal goodput features -> quantiles TAUS of the log mean relative capacity over the
   next CUM_GRID_S seconds (abr.training.capacity.QuantileCapacityNet, trained on Puffer TRAIN).
2. **Online risk control**: a risk level z (fractional index into TAUS) moves by eta x (alpha - stalled) after
   every played segment, so the long-run share of stalled segments tracks alpha (the online quantile update of
   riskctl v1, unchanged). Whether the last segment stalled is computed from observations only: its download
   time against the buffer the decision saw.
3. **Chance-constrained planner**: over rung sequences of ``horizon`` segments (steps of at most MAX_STEP rungs),
   maximise the linear QoE expected over the forecast scenarios (quantile-weighted), among sequences that do
   not stall on the capacity curve at level z (if none, those with the least stall there). Download times use
   the manifest's real sizes of the planned segments and the last completed RTT (physics v4 State).

Settings (SETTINGS below; each must earn its place in the training-side ablation, PHASE2_ABLATION.md):
alpha, eta, horizon, terminal_w (value of the end buffer), event_w (planning cost of a stall onset), clean_z (a
cap on the risk level until the session's first stall). Fixed, not tuned: mu = 16 (the metric's own weight),
MAX_STEP = 2 (search size), Z0 (starting level), the scenario weights.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass, fields
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.base import State
from abr.policy.lookahead import causal_features
from abr.policy.riskctl import CUM_GRID_S, TAUS

MAX_STEP = 2
Z0 = 5.0                 # TAUS[5] = 0.10: the session starts at the forecaster's 10% quantile
Z_MIN = -6.0             # below TAUS[0] the curve keeps shrinking geometrically (riskctl Z_SHRINK)
Z_SHRINK = 0.25
MU = 16.0

Predictor = Callable[[NDArray[Any], list[float], float], NDArray[Any]]


@dataclass(frozen=True)
class RCABRConfig:
    """The controller's settings (see the module docstring)."""

    alpha: float = 0.03
    eta: float = 0.5
    horizon: int = 5
    terminal_w: float = 0.0
    event_w: float = 0.0
    clean_z: float = math.inf
    startup_lowest: bool = False      # loop iteration 2: the lowest rung until playback starts (as BOLA, Pensieve)

    def __post_init__(self) -> None:
        if not (0.0 < self.alpha < 0.5 and self.eta > 0 and 1 <= self.horizon <= 8 and self.terminal_w >= 0
                and self.event_w >= 0):
            raise ValueError(f"invalid RCABRConfig {self}")


SETTINGS = tuple(f.name for f in fields(RCABRConfig))


def scenario_weights() -> NDArray[Any]:
    """Probability mass of each forecast quantile (midpoint rule over TAUS)."""
    return np.diff(np.concatenate([[0.0], (TAUS[1:] + TAUS[:-1]) / 2, [1.0]]))


def sequences(n_rungs: int, horizon: int) -> NDArray[Any]:
    """Every rung sequence of ``horizon`` segments whose steps change by at most MAX_STEP rungs."""
    seqs = [[r] for r in range(n_rungs)]
    for _ in range(horizon - 1):
        seqs = [s + [r] for s in seqs for r in range(n_rungs) if abs(r - s[-1]) <= MAX_STEP]
    return np.asarray(seqs, dtype=np.int64)


class RCABR:
    """Forecaster -> online risk level -> chance-constrained MPC (physics v4 states only)."""

    def __init__(self, predictor: Predictor, ladder: LadderConfig, cfg: RCABRConfig, name: str = "rcabr",
                 use_rtt: bool = False) -> None:
        """Wrap a trained forecaster with the given settings."""
        self._pred, self._lad, self.cfg, self._name, self._use_rtt = predictor, ladder, cfg, name, use_rtt
        self._q = np.asarray(ladder.bitrates_kbps, dtype=np.float64) / 1000.0
        self._seqs = sequences(ladder.n_rungs, cfg.horizon)
        self._w = scenario_weights()
        self._zmax = float(len(TAUS) - 1)
        self.reset()

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """Start a session at Z0 with no stall seen."""
        self.z = Z0
        self._rtts: list[float] = []
        self._pending: tuple[float, bool] | None = None      # (buffer the last decision saw, was playing)
        self.stalled_session = False

    # ------------------------------------------------------------------------------------------ risk
    def _observe(self, state: State) -> None:
        """Did the segment fetched at the previous decision stall? Update z (observed quantities only)."""
        if self._pending is None:
            return
        buf, playing = self._pending
        self._pending = None
        if not playing:
            return
        seg = self._lad.segment_duration_s
        wait = max(0.0, buf + seg - self._lad.buffer_cap_s) if REAL_TIME_PLAYBACK else 0.0
        stalled = state.download_history_s[-1] > (buf - wait) + 1e-6
        self.stalled_session |= stalled
        self.z = min(self._zmax, max(Z_MIN, self.z + self.cfg.eta * (self.cfg.alpha - float(stalled))))

    def risk_level(self) -> float:
        """The level the planner uses now: z, capped at clean_z while the session has not stalled."""
        return self.z if self.stalled_session else min(self.z, self.cfg.clean_z)

    # -------------------------------------------------------------------------------------- decision
    def decide(self, state: State) -> int:
        """Choose the rung of the next segment."""
        if not state.size_history_kbit or not state.sizes_ahead_kbit:
            raise ValueError("RC-ABR 5 runs on physics v4 states (observed history and manifest sizes)")
        self._observe(state)
        self._rtts.append(state.rtt_ms)
        if self.cfg.startup_lowest and not state.playing:
            self._pending = (state.buffer_s, state.playing)
            return 0
        hist = [x for x in state.throughput_history_kbps if x > 0]
        feats, lvl = causal_features(hist, self._rtts, self._use_rtt)
        table = self._pred(feats, hist, lvl)                         # (len(TAUS), len(CUM_GRID_S)) log rel.
        rates = np.exp(table) * lvl
        safe = np.exp(self._row(table, self.risk_level())) * lvl
        sizes = np.asarray(state.sizes_ahead_kbit, dtype=np.float64)  # (k, rungs)
        ev = np.zeros(len(self._seqs))
        for wi, rate in zip(self._w, rates, strict=True):
            val, _, onsets = self._rollout(rate, state, sizes)
            ev += wi * (val - self.cfg.event_w * onsets)
        _, stall, _ = self._rollout(safe, state, sizes)
        ok = stall <= stall.min() + 1e-9
        rung = int(self._seqs[int(np.argmax(np.where(ok, ev, -np.inf))), 0])
        self._pending = (state.buffer_s, state.playing)
        return rung

    @staticmethod
    def _row(table: NDArray[Any], z: float) -> NDArray[Any]:
        """Capacity row at fractional quantile index z (geometric shrink below the lowest quantile)."""
        if z < 0:
            return np.asarray(table[0] + Z_SHRINK * z)
        lo = int(math.floor(z))
        hi = min(lo + 1, len(TAUS) - 1)
        return np.asarray((1 - (z - lo)) * table[lo] + (z - lo) * table[hi])

    def _rollout(self, mean_rate: NDArray[Any], state: State, sizes: NDArray[Any]
                 ) -> tuple[NDArray[Any], NDArray[Any], NDArray[Any]]:
        """(QoE value, total stall s, stall onsets) of every sequence on the capacity curve s x mean_rate(s)."""
        lad = self._lad
        s_grid = np.concatenate([[0.0], CUM_GRID_S])
        c_grid = np.concatenate([[0.0], np.maximum.accumulate(CUM_GRID_S * mean_rate)])
        tail = max(float(mean_rate[-1]), 1.0)
        cg = c_grid + np.arange(len(c_grid)) * 1e-6                   # strictly increasing for the inverse

        def cap(t: NDArray[Any]) -> NDArray[Any]:
            return np.where(t > s_grid[-1], c_grid[-1] + (t - s_grid[-1]) * tail, np.interp(t, s_grid, c_grid))

        def inv(c: NDArray[Any]) -> NDArray[Any]:
            return np.where(c > cg[-1], s_grid[-1] + (c - cg[-1]) / tail, np.interp(c, cg, s_grid))

        seqs, seg, rtt = self._seqs, lad.segment_duration_s, state.rtt_ms / 1000.0
        n = len(seqs)
        t, buf = np.zeros(n), np.full(n, state.buffer_s)
        playing = np.full(n, state.playing)
        last_q = np.full(n, self._q[state.last_rung])
        val, tot_stall, onsets = np.zeros(n), np.zeros(n), np.zeros(n)
        for h in range(self.cfg.horizon):
            r = seqs[:, h]
            size = sizes[min(h, len(sizes) - 1), r]
            if REAL_TIME_PLAYBACK:
                wait = np.where(playing, np.maximum(0.0, buf + seg - lad.buffer_cap_s), 0.0)
                t, buf = t + wait, buf - wait
            dl = inv(cap(t + rtt) + size) - t
            stall = np.where(playing, np.maximum(0.0, dl - buf), dl)      # the startup wait is priced too
            onsets += np.where(playing & (stall > 1e-6), 1.0, 0.0)
            tot_stall += np.where(playing, stall, 0.0)
            buf = np.minimum(np.where(playing, np.maximum(0.0, buf - dl) + seg, buf + seg), lad.buffer_cap_s)
            playing = playing | (buf >= lad.startup_buffer_s)
            q = self._q[r]
            val += q - MU * stall - np.abs(q - last_q)
            last_q, t = q, t + dl
        return val + self.cfg.terminal_w * buf, tot_stall, onsets
