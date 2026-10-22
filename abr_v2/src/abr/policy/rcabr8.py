"""RC-ABR 8: RC-ABR 6 (``abr.policy.rcabr6``, locked) with Part B changes of PREREG8, each a setting.

RC-ABR 6 stays unchanged because sealed results were scored with it. Changes here:

* ``tail_s``: the open last bin of the ML's own transmission-time predictor (>= 10 s) is priced at its
  conditional mean in that predictor's training data, as audit finding A2 does for TTP-MPC. RC-ABR 6 priced
  it at 11 s.
* ``max_risk``: a per-download chance constraint. The model's own probability that the next download outlasts the
  buffer it starts with (the DP's first-segment distribution: capacity quantile atoms with weight 1 - ttp_mix and
  the TTP bins with weight ttp_mix) must not exceed ``max_risk``; the lowest rung is always allowed. RC-ABR 6's
  constraint holds one quantile curve (risk_tau >= 0.01) over a path, which leaves per-download risks of 1-9% that
  the stall weight then accepts (pipeline/stalls8.py on dev-select-6).
* ``a1_plan``: the DP plans under the player's abandonment rule A1 (``abr.eval.abandon``), which every controller
  runs under. Each download-time atom is read as a constant-rate transfer: when it outlasts both 1.8 segments and the
  start buffer (above the lowest rung), the player abandons it after one second and refetches the highest rung that
  fits the remaining buffer at 0.9 x the observed rate; the DP then values the delivered rung, its fetch time and the
  next state with the delivered rung as the last one. RC-ABR 6 priced such downloads as if they ran to the end.
* ``stall_event``: a cost per stall event in the planner's objective, on top of ``stall_weight`` per second. The
  stall metrics count events (stall count, stalled share) as well as seconds; short stalls after an abandonment
  cost little per second but count fully as events.
* ``stall_net`` / ``stall_cap``: a dedicated next-download stall classifier (``pipeline/stallnet8.py``, trained on
  TRAIN with counterfactual per-rung labels under rule A1) forbids every rung whose predicted stall probability
  exceeds ``stall_cap`` (the lowest rung is always allowed).
* ``collapse_rate`` / ``collapse_frac``: a capacity-collapse hazard. Every capacity atom of the DP gets a collapse
  branch: with probability 1 - exp(-collapse_rate x transfer time) the link drops to collapse_frac x the atom's rate
  halfway through the transfer, which then finishes at that rate. The quantile forecaster predicts mean capacity
  over horizons; sudden collapses during one download are rarer than its lowest quantile, and their cost grows
  with the download's exposure time (pipeline/stalls8.py: on dev6 the ML's avoidable stalls are collapses during
  long mid-capacity downloads).
* ``stall_weight_after``: session-level caution. Once the session has stalled (observed by the player: a download
  outlasted the buffer it started with), the DP prices a second of stall at ``stall_weight_after`` instead of
  ``stall_weight`` for the rest of the session. Sessions that stall once are far likelier to stall again (outage and
  collapse sessions); the other sessions are unaffected. ``stall_cap_after`` likewise replaces ``stall_cap`` (the
  stall classifier's cap) once the session has stalled. With ``caution_on_collapse`` = f > 0 the same caution
  also starts after an observed collapse: a download whose transfer goodput fell below f x the median of the
  previous eight (no stall needed).
* ``max_dl_ratio``: a no-drain cap. Rungs whose median forecast download time exceeds ``max_dl_ratio`` segment
  durations are forbidden (the lowest rung is always allowed): the ML may not spend its buffer on a rung the link
  is not forecast to sustain, which is when a collapse during the download costs a stall.
* ``buffer_ratio``: a buffer-relative exposure cap. Rungs whose median forecast download time exceeds
  ``buffer_ratio`` x the buffer the download starts with are forbidden (the lowest rung is always allowed): the
  lower the buffer, the smaller the segment, so a collapse during the download is survived (BOLA's buffer-based
  protection, here on the ML's own forecast).
* ``rtt_history``: the forecaster's input adds the RTT of the last ``N_RTT`` downloads (log RTT over the session's
  minimum, zero-padded) to features6 with the session context (``features8``); the checkpoint's input width
  selects it. RTT is observed by every controller (TTP-MPC's predictor sees the last RTT and the minimum).
"""
from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK
from abr.policy.base import State
from abr.policy.rcabr6 import N_CONTEXT, N_FEAT6, TAUS6, RCABR6, features6

N_RTT = 8
N_FEAT8 = N_FEAT6 + N_CONTEXT + N_RTT


def rtt_history(rtts_ms: list[float]) -> list[float]:
    """log(RTT / session minimum RTT) of the last N_RTT downloads, newest last, zero-padded."""
    lo = max(min(rtts_ms), 1.0) if rtts_ms else 1.0
    h = [float(np.log(max(r, 1.0) / lo)) for r in rtts_ms[-N_RTT:]]
    return [0.0] * (N_RTT - len(h)) + h


def features8(sizes_kbit: list[float], dls_s: list[float], rtts_ms: list[float]) -> tuple[NDArray[Any], float]:
    """features6 with the session context, then the RTT history."""
    f, lvl = features6(sizes_kbit, dls_s, rtts_ms, context=True)
    return np.concatenate([f, np.asarray(rtt_history(rtts_ms), dtype=np.float32)]), lvl


class RCABR8(RCABR6):
    """RC-ABR 6 with the Part B settings above."""

    def __init__(self, *args: Any, tail_s: float | None = None, max_risk: float = 1.0, rtt_history: bool = False,
                 a1_plan: bool = False, stall_event: float = 0.0, stall_net: Any = None, stall_cap: float = 1.0,
                 collapse_rate: float = 0.0, collapse_frac: float = 0.25, stall_weight_after: float | None = None,
                 max_dl_ratio: float = 0.0, stall_cap_after: float | None = None, caution_on_collapse: float = 0.0,
                 buffer_ratio: float = 0.0, **kw: Any) -> None:
        self.buffer_ratio = buffer_ratio
        self.caution_on_collapse = caution_on_collapse
        self.stall_weight_after, self.max_dl_ratio = stall_weight_after, max_dl_ratio
        self.stall_cap_after = stall_cap_after
        super().__init__(*args, **kw)
        if collapse_rate < 0.0 or not 0.0 < collapse_frac <= 1.0:
            raise ValueError("collapse_rate >= 0 and 0 < collapse_frac <= 1")
        if a1_plan and collapse_rate > 0.0:
            raise ValueError("the collapse branch is in _dp_mix only; a1_plan would ignore collapse_rate")
        self.collapse_rate, self.collapse_frac = collapse_rate, collapse_frac
        self.a1_plan, self.stall_event = a1_plan, stall_event
        self.stall_net, self.stall_cap = stall_net, stall_cap
        if rtt_history and self.cfg.planner != "dp":
            raise ValueError("features8 is wired into the DP planner only")
        self.rtt_history = rtt_history
        from abr.policy.ttp_mpc import BIN_TIMES
        self._times = BIN_TIMES.copy()
        if tail_s is not None:
            self._times[-1] = float(tail_s)
        if not 0.0 < max_risk <= 1.0:
            raise ValueError("max_risk must be in (0, 1]")
        self.max_risk = max_risk

    def first_risk(self, table: NDArray[Any], lvl: float, state: State, rtts: list[float]) -> NDArray[Any]:
        """Per rung: the model's probability that the next download outlasts its start buffer."""
        lad, cfg = self._lad, self.cfg
        start = min(state.buffer_s, lad.buffer_cap_s - lad.segment_duration_s) if REAL_TIME_PLAYBACK else state.buffer_s
        size = np.asarray(state.sizes_ahead_kbit[0], dtype=np.float64)
        rates = self.segment_rates(np.exp(table) * lvl)[:, 0]
        dl = state.rtt_ms / 1000.0 + size[None, :] / rates[:, None]                  # (taus, rungs)
        p = (self._w[:, None] * (dl > start)).sum(axis=0)
        if cfg.ttp_mix > 0:
            from abr.policy.ttp_mpc import history_features, with_size
            assert self._ttp is not None
            hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                                  min(rtts) if rtts else state.rtt_ms)
            pt = self._ttp[0].probs(np.stack([with_size(hf, sz) for sz in size]))
            p = (1.0 - cfg.ttp_mix) * p + cfg.ttp_mix * (pt * (self._times[None, :] > start)).sum(axis=1)
        return p

    def reset(self) -> None:
        """Start a new session (and its stall memory)."""
        super().reset()
        self._mu_now = self.cfg.stall_weight
        self._stalled = False
        self._req_start: float | None = None

    def decide(self, state: State) -> int:
        """``RCABR6.decide`` (DP planner) with the per-download chance constraint."""
        if self.cfg.planner != "dp":
            return super().decide(state)
        scores = self.scores(state)
        return 0 if scores is None else int(np.argmax(scores))

    def scores(self, state: State) -> NDArray[Any] | None:
        """Per rung: the DP value of the first rung, -inf where a constraint forbids it (None: the startup rule)."""
        if not state.size_history_kbit or not state.sizes_ahead_kbit:
            raise ValueError("RC-ABR 8 runs on physics v4 states (observed history and manifest sizes)")
        sizes, dls, rtts = self._hist.observe(state)
        collapsed = False
        if self.caution_on_collapse > 0 and len(dls) >= 3:
            from abr.policy.rcabr6 import transfer_goodputs
            gp = transfer_goodputs(sizes, dls, rtts)
            prev = sorted(gp[-9:-1])
            collapsed = gp[-1] < self.caution_on_collapse * prev[len(prev) // 2]
        if (self._req_start is not None and dls and dls[-1] > self._req_start + 1e-6) or collapsed:
            self._stalled = True                                         # the previous download stalled or collapsed
            if self.stall_weight_after:
                self._mu_now = self.stall_weight_after
        lad = self._lad
        self._req_start = ((min(state.buffer_s, lad.buffer_cap_s - lad.segment_duration_s) if REAL_TIME_PLAYBACK
                            else state.buffer_s) if state.playing else None)
        if self.cfg.startup_lowest and not state.playing:
            return None
        feats, lvl = features8(sizes, dls, rtts) if self.rtt_history else features6(sizes, dls, rtts, self.cfg.context)
        self._lvl = lvl
        table = np.sort(self._fc(feats), axis=0)
        lo = int(np.floor(self._risk_idx))
        hi = min(lo + 1, len(TAUS6) - 1)
        frac = self._risk_idx - lo
        safe_row = (1 - frac) * table[lo] + frac * table[hi]
        ahead = np.asarray(state.sizes_ahead_kbit, dtype=np.float64)
        _, stall = self._rollout(np.exp(safe_row) * lvl, state, ahead)
        ok = stall <= stall.min() + 1e-9
        allowed = np.zeros(self._lad.n_rungs, dtype=bool)
        allowed[np.unique(self._seqs[ok, 0])] = True
        if self.max_risk < 1.0 and state.playing:
            allowed &= self.first_risk(table, lvl, state, rtts) <= self.max_risk
            allowed[0] = True
        if self.stall_net is not None and state.playing:
            cap_now = self.stall_cap_after if (self._stalled and self.stall_cap_after is not None) else self.stall_cap
            allowed &= self.stall_net(sizes, dls, rtts, state) <= cap_now
            allowed[0] = True
        if (self.max_dl_ratio > 0 or self.buffer_ratio > 0) and state.playing:
            median_rate = self.segment_rates(np.exp(table) * lvl)[len(TAUS6) // 2, 0]
            dl_med = state.rtt_ms / 1000.0 + ahead[0] / median_rate
            if self.max_dl_ratio > 0:
                allowed &= dl_med <= self.max_dl_ratio * self._lad.segment_duration_s
            if self.buffer_ratio > 0:
                allowed &= dl_med <= self.buffer_ratio * self._req_start
            allowed[0] = True
        if self.a1_plan:
            q_first = self._dp_a1(np.exp(table) * lvl, state, ahead, rtts)
        else:
            q_first = (self._dp_mix(np.exp(table) * lvl, state, ahead, rtts) if self.cfg.ttp_mix > 0
                       else self._dp(np.exp(table) * lvl, state, ahead))
        return np.where(allowed, q_first, -np.inf)

    def _dp_a1(self, rates: NDArray[Any], state: State, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        """Expected linear QoE of each first rung under the mixture model (as ``_dp_mix``; capacity atoms only when
        ttp_mix = 0) with rule A1 applied to every atom. State (buffer grid, last delivered rung)."""
        from abr.eval.abandon import ABANDON_MULTIPLIER, MIN_ELAPSED_S, SAFETY
        from abr.policy.ttp_mpc import history_features, with_size
        lad, cfg = self._lad, self.cfg
        seg, cap, mu = lad.segment_duration_s, lad.buffer_cap_s, self._mu_now
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        step_rates = self.segment_rates(rates)
        rtt = state.rtt_ms / 1000.0
        start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid             # (B,)
        hf = None
        if cfg.ttp_mix > 0:
            hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                                  min(rtts) if rtts else state.rtt_ms)
        q = self._q
        value = np.zeros((nb, nr))                                                        # [buffer, last delivered]
        b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
        for h in range(cfg.horizon - 1, -1, -1):
            size = sizes[min(h, len(sizes) - 1)]
            p_ttp = None
            if hf is not None:
                assert self._ttp is not None
                net = self._ttp[min(h, len(self._ttp) - 1)]
                p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))
            expected = np.empty((nb, nr, nr))                                             # [buffer, last, requested]
            for r in range(nr):
                rate = step_rates[:, h]
                times, probs = rtt + size[r] / rate, (1.0 - cfg.ttp_mix) * self._w
                if p_ttp is not None:
                    t_ttp = self._times
                    times = np.concatenate([times, t_ttp])
                    rate = np.concatenate([rate, size[r] / np.maximum(t_ttp - rtt, 0.05)])
                    probs = np.concatenate([probs, cfg.ttp_mix * p_ttp[r]])
                t = np.broadcast_to(times[None, :], (nb, len(times)))
                deliv = np.full(t.shape, r)
                if r > 0:
                    ab = (times[None, :] > ABANDON_MULTIPLIER * seg) & (times[None, :] > start[:, None])
                    room = (start - MIN_ELAPSED_S)[:, None]
                    new = np.zeros(t.shape, dtype=int)
                    for d in range(1, r):
                        new = np.where(size[d] / (SAFETY * rate[None, :]) <= room, d, new)
                    t = np.where(ab, MIN_ELAPSED_S + rtt + size[new] / rate[None, :], t)
                    deliv = np.where(ab, new, deliv)
                stall = np.maximum(0.0, t - start[:, None])
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - t) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                base = q[deliv] - mu * stall - self.stall_event * (stall > 1e-6) + value[ni, deliv]   # (B, atoms)
                for last in range(nr):
                    expected[:, last, r] = ((base - np.abs(q[deliv] - q[last])) * probs[None, :]).sum(axis=1)
            if h == 0:
                return np.asarray(expected[b0, state.last_rung])
            value = expected.max(axis=2)
        raise AssertionError("horizon >= 1")

    def _dp_mix(self, rates: NDArray[Any], state: State, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        """``RCABR6._dp_mix`` with the TTP atoms at ``self._times``."""
        from abr.policy.ttp_mpc import history_features, with_size
        lad, cfg = self._lad, self.cfg
        seg, cap, mu = lad.segment_duration_s, lad.buffer_cap_s, self._mu_now
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        step_rates = self.segment_rates(rates)
        rtt = state.rtt_ms / 1000.0
        hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                              min(rtts) if rtts else state.rtt_ms)
        start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid
        sw = np.abs(self._q[None, :] - self._q[:, None])
        value = np.zeros((nb, nr))
        b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
        assert self._ttp is not None
        for h in range(cfg.horizon - 1, -1, -1):
            size = sizes[min(h, len(sizes) - 1)]
            net = self._ttp[min(h, len(self._ttp) - 1)]
            p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))
            expected = np.empty((nb, nr))
            for r in range(nr):
                transfer = size[r] / step_rates[:, h]
                cap_w = (1.0 - cfg.ttp_mix) * self._w
                times = np.concatenate([rtt + transfer, self._times])
                probs = np.concatenate([cap_w, cfg.ttp_mix * p_ttp[r]])
                if self.collapse_rate > 0:
                    p_c = 1.0 - np.exp(-self.collapse_rate * transfer)
                    t_c = rtt + transfer * (0.5 + 0.5 / self.collapse_frac)
                    probs = np.concatenate([cap_w * (1.0 - p_c), cfg.ttp_mix * p_ttp[r], cap_w * p_c])
                    times = np.concatenate([rtt + transfer, self._times, t_c])
                stall = np.maximum(0.0, times[None, :] - start[:, None])
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - times[None, :]) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                expected[:, r] = ((self._q[r] - mu * stall - self.stall_event * (stall > 1e-6) + value[ni, r])
                                  * probs[None, :]).sum(axis=1)
            q_val = expected[:, None, :] - sw[None, :, :]
            value = q_val.max(axis=2)
            if h == 0:
                return np.asarray(q_val[b0, state.last_rung])
        raise AssertionError("horizon >= 1")
