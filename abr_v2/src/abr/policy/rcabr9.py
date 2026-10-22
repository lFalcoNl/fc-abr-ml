"""RC-ABR 9: the final RC-ABR controller of PREREG8 development, with only the parts it uses.

RC-ABR 8 (``abr.policy.rcabr8``) carries every Part B experiment as a setting. This module keeps the ones the final
candidate uses and decides exactly as RC-ABR 8 does with them (``tests/unit/test_rcabr9.py``,
``pipeline/rcabr9_check.py``). RC-ABR 8 stays as the record of the Part B iterations.

Decision at every segment (physics v4 states; the lowest rung until playback starts):

1. **Observe.** Record the download that preceded the decision (``rcabr6.History``). If it outlasted the buffer it
   started with, the session has stalled: from then on the controller is cautious, a stall second costing
   ``stall_weight_after`` instead of ``stall_weight`` and the stall classifier's cap being ``stall_cap_after`` instead
   of ``stall_cap``. It is also cautious for the first ``cautious_start`` decisions of playback, while the buffer is
   still low and the session's history short.
2. **Forecast.** The quantile forecaster (``abr.training.capacity6``) maps ``features6`` with the session context to
   the quantiles ``TAUS6`` of the mean link capacity over each of its horizons, relative to the reference level.
3. **Filter.** A rung above the lowest is allowed only if
   - some rung sequence that starts with it does not stall on the ``risk_tau`` quantile curve over the next
     ``FILTER_HORIZON`` segments, or stalls least if every sequence stalls there (RC-ABR 6's chance constraint);
   - the stall classifier (``abr.policy.stallnet``) gives fetching it next a stall probability of at most the cap
     (with ``stall_price`` > 0 that probability is also priced: the rung's value drops by ``stall_price`` times it);
   - its median forecast download time is at most ``max_dl_ratio`` segment durations (it does not drain the buffer).
4. **Plan.** The expected linear QoE of each first rung, by backward induction over (buffer, last rung) for
   ``horizon`` segments. A segment's download time is a mixture: the capacity forecast's quantile atoms (weight
   1 - ``ttp_mix``) and the transmission-time predictor's bins for the segment's real size (weight ``ttp_mix``), its
   open last bin (>= 10 s) priced at ``tail_s``, the mean of that bin in the predictor's training data. A bitrate
   change costs ``switch_weight`` times its size (1: the metric's own price). The allowed rung of highest value is
   played.

The planner models the real-time wait: with a full buffer the player waits until one more segment fits under the
cap, so every download starts with at most cap - segment of buffer.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, Config, LadderConfig
from abr.policy.base import State
from abr.policy.rcabr6 import (
    FILTER_HORIZON,
    LONG_GRID_S,
    N_CONTEXT,
    N_FEAT6,
    TAUS6,
    Forecaster,
    History,
    features6,
    scenario_weights,
    sequences,
)
from abr.policy.stallnet import StallNet, stall_inputs
from abr.policy.ttp_mpc import BIN_TIMES, TTPNet, history_features, with_size

MEDIAN = int(np.flatnonzero(TAUS6 == 0.5)[0])


@dataclass(frozen=True)
class RCABR9Config:
    """The final candidate's settings (PREREG8 ``cand_bk1``; ``cand_bcal`` differs only in each seed's stall_cap)."""

    horizon: int = 12                 # segments planned
    risk_tau: float = 0.10            # the chance constraint's quantile
    stall_weight: float = 96.0        # the planner's price of a stall second (the metric's own is 16)
    stall_weight_after: float = 1000.0
    ttp_mix: float = 0.75             # weight of the transmission-time predictor in the download-time mixture
    stall_cap: float = 0.002          # highest stall probability allowed for a rung above the lowest
    stall_cap_after: float = 0.0005
    max_dl_ratio: float = 1.0         # highest median download time allowed, in segment durations
    buffer_grid_s: float = 0.25       # the DP's buffer resolution
    cautious_start: int = 0           # playback decisions at the start of a session made with the cautious settings
    switch_weight: float = 1.0        # the planner's price of a bitrate change, in units of the metric's own price
    stall_price: float = 0.0          # subtracted from a rung's value per unit of its classified stall probability

    def __post_init__(self) -> None:
        if not (1 <= self.horizon <= 16 and TAUS6[0] <= self.risk_tau <= TAUS6[-1] and 0.0 < self.ttp_mix <= 1.0
                and 0.0 <= self.stall_weight <= self.stall_weight_after and 0.0 <= self.stall_cap_after
                <= self.stall_cap <= 1.0 and self.max_dl_ratio > 0.0 and self.buffer_grid_s > 0.0
                and self.cautious_start >= 0 and self.switch_weight >= 0.0 and self.stall_price >= 0.0):
            raise ValueError(f"invalid RCABR9Config {self}")


FINAL = RCABR9Config()


class RCABR9:
    """Quantile capacity forecast + transmission-time predictor -> filtered stochastic DP (physics v4 states)."""

    def __init__(self, forecaster: Forecaster, ladder: LadderConfig, ttp_nets: list[TTPNet], tail_s: float,
                 stall_net: StallNet, cfg: RCABR9Config = FINAL, grid: NDArray[Any] = LONG_GRID_S,
                 name: str = "rcabr9") -> None:
        """``grid``: the horizons (s) of the forecaster's output columns (a property of the checkpoint)."""
        self._fc, self._lad, self._ttp, self._clf = forecaster, ladder, ttp_nets, stall_net
        self.cfg, self._name = cfg, name
        self._grid = np.asarray(grid, dtype=np.float64)
        self._q = np.asarray(ladder.bitrates_kbps, dtype=np.float64) / 1000.0     # Mb/s, the QoE's quality term
        self._times = BIN_TIMES.copy()
        self._times[-1] = tail_s
        self._w = scenario_weights()
        self._seqs = sequences(ladder.n_rungs, min(cfg.horizon, FILTER_HORIZON))
        self._risk_idx = float(np.interp(cfg.risk_tau, TAUS6, np.arange(len(TAUS6))))
        self.reset()

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """Start a new session."""
        self._hist = History()
        self._stalled = False
        self._cautious = False
        self._n_playing = 0                          # playback decisions so far
        self._start_s: float | None = None          # the buffer the last download started with (None: startup)

    def decide(self, state: State) -> int:
        """Choose the rung of the next segment."""
        scores = self.scores(state)
        return 0 if scores is None else int(np.argmax(scores))

    def scores(self, state: State) -> NDArray[Any] | None:
        """Per rung: the planned value of fetching it next, -inf where a filter forbids it (None: startup)."""
        if not state.size_history_kbit or not state.sizes_ahead_kbit:
            raise ValueError("RC-ABR 9 runs on physics v4 states (observed history and manifest sizes)")
        sizes, dls, rtts = self._hist.observe(state)
        if self._start_s is not None and dls and dls[-1] > self._start_s + 1e-6:
            self._stalled = True
        self._start_s = self._start(state.buffer_s) if state.playing else None
        if not state.playing:
            return None
        self._n_playing += 1
        self._cautious = self._stalled or self._n_playing <= self.cfg.cautious_start
        feats, lvl = features6(sizes, dls, rtts, context=True)
        table = np.sort(self._fc(feats), axis=0)                       # (taus, horizons) log relative capacity
        rates = np.exp(table) * lvl
        step_rates = self._segment_rates(rates)                        # (taus, horizon) per planned segment
        ahead = np.asarray(state.sizes_ahead_kbit, dtype=np.float64)   # (segments, rungs) manifest sizes
        allowed = self._chance_ok(table, lvl, state, ahead)
        cap = self.cfg.stall_cap_after if self._cautious else self.cfg.stall_cap
        p_stall = self._clf.prob(stall_inputs(sizes, dls, rtts, state.buffer_s, ahead, self._lad))
        allowed &= p_stall <= cap
        median_dl = state.rtt_ms / 1000.0 + ahead[0] / step_rates[MEDIAN, 0]
        allowed &= median_dl <= self.cfg.max_dl_ratio * self._lad.segment_duration_s
        allowed[0] = True
        value = self._plan(step_rates, state, ahead, rtts)
        if self.cfg.stall_price:
            value = value - self.cfg.stall_price * p_stall
        return np.where(allowed, value, -np.inf)

    def _start(self, buffer_s: float) -> float:
        """The buffer a download requested now starts with (after the real-time wait at a full buffer)."""
        lad = self._lad
        return min(buffer_s, lad.buffer_cap_s - lad.segment_duration_s) if REAL_TIME_PLAYBACK else buffer_s

    def _segment_rates(self, rates: NDArray[Any]) -> NDArray[Any]:
        """(taus, horizon) capacity quantiles of each planned segment's download interval, kbit/s.

        rates[q, j] is the q-quantile of the mean capacity over [0, grid[j]). Segment i occupies
        [i x seg, (i + 1) x seg); its rate at quantile q is the difference of the cumulative capacities at the two
        ends (the quantile curve read as a path), floored at 1 kbit/s. As ``RCABR6.segment_rates``.
        """
        seg = self._lad.segment_duration_s
        ends = seg * np.arange(self.cfg.horizon + 1)
        grid = np.concatenate([[0.0], self._grid])
        out = np.empty((len(TAUS6), self.cfg.horizon))
        for qi, row in enumerate(rates):
            cum = np.concatenate([[0.0], np.maximum.accumulate(self._grid * row)])
            tail = max(float(row[-1]), 1.0)
            c = np.where(ends > grid[-1], cum[-1] + (ends - grid[-1]) * tail, np.interp(ends, grid, cum))
            out[qi] = np.maximum(np.diff(c) / seg, 1.0)
        return out

    def _chance_ok(self, table: NDArray[Any], lvl: float, state: State, sizes: NDArray[Any]) -> NDArray[Any]:
        """Per rung: whether a least-stalling sequence on the risk_tau capacity curve starts with it.

        Every sequence of ``self._seqs`` is rolled out on the curve t -> capacity delivered by time t, with the real
        segment sizes and the last RTT. As ``RCABR6._rollout`` during playback.
        """
        lo = int(math.floor(self._risk_idx))
        hi = min(lo + 1, len(TAUS6) - 1)
        frac = self._risk_idx - lo
        mean_rate = np.exp((1 - frac) * table[lo] + frac * table[hi]) * lvl
        s_grid = np.concatenate([[0.0], self._grid])
        c_grid = np.concatenate([[0.0], np.maximum.accumulate(self._grid * mean_rate)])
        tail = max(float(mean_rate[-1]), 1.0)
        cg = c_grid + np.arange(len(c_grid)) * 1e-6                    # strictly increasing for the inverse

        def capacity(t: NDArray[Any]) -> NDArray[Any]:
            return np.where(t > s_grid[-1], c_grid[-1] + (t - s_grid[-1]) * tail, np.interp(t, s_grid, c_grid))

        def time_at(c: NDArray[Any]) -> NDArray[Any]:
            return np.where(c > cg[-1], s_grid[-1] + (c - cg[-1]) / tail, np.interp(c, cg, s_grid))

        lad, seqs, rtt = self._lad, self._seqs, state.rtt_ms / 1000.0
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        t, buf, stall = np.zeros(len(seqs)), np.full(len(seqs), state.buffer_s), np.zeros(len(seqs))
        for h in range(seqs.shape[1]):
            size = sizes[min(h, len(sizes) - 1), seqs[:, h]]
            if REAL_TIME_PLAYBACK:
                wait = np.maximum(0.0, buf + seg - cap)
                t, buf = t + wait, buf - wait
            dl = time_at(capacity(t + rtt) + size) - t
            stall += np.maximum(0.0, dl - buf)
            buf = np.minimum(np.maximum(0.0, buf - dl) + seg, cap)
            t = t + dl
        ok = np.zeros(lad.n_rungs, dtype=bool)
        ok[np.unique(seqs[stall <= stall.min() + 1e-9, 0])] = True
        return ok

    def _plan(self, step_rates: NDArray[Any], state: State, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        """Expected linear QoE of each first rung: backward induction over (buffer grid, last rung)."""
        lad, cfg = self._lad, self.cfg
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        mu = cfg.stall_weight_after if self._cautious else cfg.stall_weight
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid          # (B,)
        rtt = state.rtt_ms / 1000.0
        hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                              min(rtts) if rtts else state.rtt_ms)
        switch = cfg.switch_weight * np.abs(self._q[None, :] - self._q[:, None])     # (last, next)
        b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
        value = np.zeros((nb, nr))                                                     # after the horizon
        for h in range(cfg.horizon - 1, -1, -1):
            size = sizes[min(h, len(sizes) - 1)]
            net = self._ttp[min(h, len(self._ttp) - 1)]
            p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))           # (rungs, bins)
            expected = np.empty((nb, nr))
            for r in range(nr):
                times = np.concatenate([rtt + size[r] / step_rates[:, h], self._times])           # (atoms,)
                probs = np.concatenate([(1.0 - cfg.ttp_mix) * self._w, cfg.ttp_mix * p_ttp[r]])
                stall = np.maximum(0.0, times[None, :] - start[:, None])                          # (B, atoms)
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - times[None, :]) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                expected[:, r] = ((self._q[r] - mu * stall + value[ni, r]) * probs[None, :]).sum(axis=1)
            q_val = expected[:, None, :] - switch[None, :, :]                         # (B, last, next)
            value = q_val.max(axis=2)
            if h == 0:
                return np.asarray(q_val[b0, state.last_rung])
        raise AssertionError("horizon >= 1")


def load_rcabr9(net_path: str, ttp_path: str, stall_path: str, cfg: RCABR9Config = FINAL,
                name: str = "rcabr9") -> RCABR9:
    """RC-ABR 9 from its three checkpoints.

    The forecaster (.pt), the transmission-time predictor (.npz with ``tail_s``, ``pipeline/ttp8_train.py``) and the
    stall classifier (.pt).
    """
    from abr.policy.ttp_mpc import load_ttp
    from abr.training.capacity6 import as_forecaster, load
    net, _ = load(net_path)
    if net.d_in != N_FEAT6 + N_CONTEXT:
        raise ValueError(f"{net_path}: RC-ABR 9 needs a forecaster of features6 with the session context")
    return RCABR9(as_forecaster(net), Config().ladder, load_ttp(ttp_path), float(np.load(ttp_path)["tail_s"]),
                  StallNet(stall_path), cfg, grid=net.grid, name=name)
