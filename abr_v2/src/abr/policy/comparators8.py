"""PREREG8 comparators: TTP-MPC (the Fugu approximation) and MPC with the planning defects of the PREREG4-7
versions corrected (audit pipeline/AUDIT_2026-10-20.md, findings A1 and A2).

The PREREG4-7 classes (``abr.policy.ttp_mpc.TTPMPCPolicy``, ``common.mpc_policy``) stay unchanged, because sealed
results were scored with them. These subclasses change only the planning model:

* **A1, full-buffer wait.** Under real-time playback the player waits, with a full buffer, until one more segment
  fits under the cap; the download then starts with at most ``cap - segment`` seconds of buffer
  (``abr.eval.simulator.player_step``). The PREREG4-7 planners priced each download against the buffer level at
  the decision, up to the full cap, so near a full buffer they overestimated their margin by up to one segment and
  took stalls they had planned as safe. RC-ABR 6's planner already models the wait.
* **A2, open last bin (TTP-MPC).** The transmission-time distribution's last bin is open-ended (>= 10 s). The
  PREREG4-7 planner priced every download in it at 11 s, so a 40 s outage download cost as little as an 11 s one.
  Here the bin is priced at its conditional mean in the predictor's training data (``tail_s``, written by
  ``pipeline/ttp8_train.py``); without that statistic the old 11 s value is kept.

Both also take the planning stall weight ``mu`` as a setting (tuned on dev data like the ML's own, finding A3);
the metric's weight is 16.
"""
from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.base import State
from abr.policy.classics import RobustMPCPolicy
from abr.policy.ttp_mpc import BIN_TIMES, TTPMPCPolicy, TTPNet


def start_buffer(buffer_s: NDArray[Any], ladder: LadderConfig) -> NDArray[Any]:
    """Buffer at the start of a download requested at ``buffer_s``: the full-buffer wait drains it to cap - segment."""
    if not REAL_TIME_PLAYBACK:
        return buffer_s
    return np.minimum(buffer_s, ladder.buffer_cap_s - ladder.segment_duration_s)


def plan_first(times_probs: list[tuple[NDArray[Any], NDArray[Any]]], q: NDArray[Any], ladder: LadderConfig,
               buffer_s: float, last_rung: int, mu: float, grid_s: float) -> NDArray[Any]:
    """Expected linear-QoE value of each first rung, by backward induction over (buffer grid, last rung).

    ``times_probs[h] = (times, probs)``: segment h's download time atoms (seconds, shape (rungs, atoms)) and their
    probabilities (same shape). Value of a segment at rung r: q_r - mu x stall - |q_r - q_last|.
    """
    seg, cap = ladder.segment_duration_s, ladder.buffer_cap_s
    grid = np.arange(0.0, cap + 1e-9, grid_s)
    nb, nr = len(grid), ladder.n_rungs
    start = start_buffer(grid, ladder)                                            # (B,)
    sw = np.abs(q[None, :] - q[:, None])                                          # (last, r)
    value = np.zeros((nb, nr))
    for h in range(len(times_probs) - 1, -1, -1):
        times, probs = times_probs[h]
        expected = np.empty((nb, nr))
        for r in range(nr):
            t = times[r][None, :]                                                 # (1, atoms)
            stall = np.maximum(0.0, t - start[:, None])                           # (B, atoms)
            nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - t) + seg)
            ni = np.clip(np.rint(nxt / grid_s).astype(int), 0, nb - 1)
            expected[:, r] = (probs[r][None, :] * (q[r] - mu * stall + value[ni, r])).sum(axis=1)
        q_val = expected[:, None, :] - sw[None, :, :]                             # (B, last, r)
        if h == 0:
            b0 = int(np.clip(round(buffer_s / grid_s), 0, nb - 1))
            return np.asarray(q_val[b0, last_rung])
        value = q_val.max(axis=2)
    raise ValueError("plan_first needs at least one segment")


class TTPMPC8(TTPMPCPolicy):
    """TTP-MPC with the full-buffer wait (A1), the open bin at its training mean (A2) and a tunable stall weight."""

    def __init__(self, ladder: LadderConfig, nets: list[TTPNet], horizon: int = 5, mu: float = 16.0,
                 tail_s: float | None = None, buffer_grid_s: float = 0.25, name: str = "ttp_mpc") -> None:
        super().__init__(ladder, nets, horizon=horizon, mu=mu, buffer_grid_s=buffer_grid_s, name=name)
        self._times = BIN_TIMES.copy()
        if tail_s is not None:
            self._times[-1] = float(tail_s)

    def _plan(self, probs: NDArray[Any], buf0: float, last0: int) -> int:
        nr = self._lad.n_rungs
        times = np.broadcast_to(self._times, (nr, len(self._times)))
        steps = [(times, probs[h]) for h in range(probs.shape[0])]
        return int(np.argmax(plan_first(steps, self._q, self._lad, buf0, last0, self._mu, self._grid)))


class MPC8(RobustMPCPolicy):
    """MPC (Yin et al. 2015, non-robust): the plain harmonic mean of the state's goodput window as the forecast,
    real segment sizes, and a planner with the full-buffer wait (A1) and a tunable stall weight."""

    def __init__(self, ladder: LadderConfig, horizon: int = 5, mu: float = 16.0, buffer_grid_s: float = 0.25,
                 name: str = "mpc") -> None:
        super().__init__(ladder, horizon=horizon, mu=mu, buffer_grid_s=buffer_grid_s)
        self._name = name
        self._q = np.asarray(ladder.bitrates_kbps, dtype=np.float64) / 1000.0

    @property
    def name(self) -> str:
        return self._name

    def _robust_throughput(self, state: State) -> float:
        hist = [x for x in (state.throughput_history_kbps or ()) if x > 1e-9]
        if not hist and state.throughput_kbps > 1e-9:
            hist = [state.throughput_kbps]
        return len(hist) / sum(1.0 / x for x in hist) if hist else 0.0

    def decide(self, state: State) -> int:
        tp = self._robust_throughput(state)
        if tp <= 1e-9:
            return 0
        lad = self._ladder
        ahead = state.sizes_ahead_kbit
        steps = []
        for j in range(self._horizon):
            sizes = (np.asarray(ahead[min(j, len(ahead) - 1)], dtype=np.float64) if ahead
                     else np.asarray(lad.bitrates_kbps, dtype=np.float64) * lad.segment_duration_s)
            steps.append(((sizes / tp)[:, None], np.ones((lad.n_rungs, 1))))      # one deterministic atom per rung
        return int(np.argmax(plan_first(steps, self._q, lad, state.buffer_s, state.last_rung, self._mu, self._grid)))


class RobustMPC8(MPC8):
    """RobustMPC (Yin et al. 2015): MPC8's planner on the harmonic mean divided by 1 + the largest recent relative
    forecast error, the robustness discount of the PREREG4-7 ``RobustMPCPolicy``."""

    def __init__(self, ladder: LadderConfig, horizon: int = 5, mu: float = 16.0, buffer_grid_s: float = 0.25,
                 name: str = "robustmpc") -> None:
        super().__init__(ladder, horizon=horizon, mu=mu, buffer_grid_s=buffer_grid_s, name=name)

    def _robust_throughput(self, state: State) -> float:
        return RobustMPCPolicy._robust_throughput(self, state)
