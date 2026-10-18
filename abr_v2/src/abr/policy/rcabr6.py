"""RC-ABR 6: a quantile capacity forecaster inside a chance-constrained MPC (clean rewrite for PREREG6).

Decision at every segment:

1. **Observe.** From the state's own history (sizes, download times and the RTT of each past download), compute
   the transfer goodput of each past segment: size / max(download time - RTT, 0.5 x download time). The RTT
   overhead that depresses small segments' raw goodput is removed. This uses the same observations TTP-MPC
   already uses (past sizes, download times and RTT).
2. **Forecast.** A quantile MLP (``abr.training.capacity6``) maps the causal features (``features6``) to
   the quantiles ``TAUS6`` of the mean link capacity over the next ``CUM_GRID_S`` seconds, relative to a
   reference level (the median of the last 8 transfer goodputs).
3. **Plan.** For every rung sequence over ``horizon`` segments, it rolls out download times on each
   quantile's capacity curve, using the manifest's real segment sizes and the last RTT. Among sequences that do
   not stall on the ``risk_tau`` quantile curve, it plays the first rung of the one with the highest expected
   linear QoE. If every sequence stalls there, it picks among those with the least stall.

Differences from RC-ABR 5 (``abr.policy.rcabr``), found by the PREREG6 code review (``pipeline/PREREG6_REVIEW.md``):
- **Inputs.** The forecaster sees RTT-corrected goodputs, the sizes of past segments and the RTT. RC-ABR 5 saw
  raw goodputs only, so it could not tell a slow link from a small segment.
- **Quantile grid.** It reaches 0.99. RC-ABR 5's grid stopped at 0.9, and the expectation put the top 15% of
  probability on the 0.9 quantile, which biased expected QoE downwards.
- **Removed settings.** The online risk update, terminal value, stall-onset cost and clean-session cap had no
  effect in RC-ABR 5's ablation and are gone.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.base import State

TAUS6 = np.asarray([0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99])
CUM_GRID_S = np.asarray([1, 2, 3, 4, 6, 8, 12, 16, 24, 32], dtype=np.float64)          # the default forecast horizons
LONG_GRID_S = np.asarray([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], dtype=np.float64)  # for planning up to 12 segments
N_PAST = 8                # past segments in the feature vector
TRANSFER_FLOOR = 0.5      # the transfer takes at least half the download time (as the trace builder assumes)
MU = 16.0                 # the metric's rebuffering weight
MAX_STEP = 2              # rungs a planned sequence may move per segment
FILTER_HORIZON = 5        # segments over which the DP planner's chance constraint is checked
N_FEAT6 = 2 * N_PAST + 5
N_CONTEXT = 7             # session-context features (``context=True``)

Forecaster = Callable[[NDArray[Any]], NDArray[Any]]       # features -> (len(TAUS6), len(grid)) log rel. capacity


def transfer_goodputs(sizes_kbit: list[float], dls_s: list[float], rtts_ms: list[float]) -> list[float]:
    """kbit/s of each past segment's transfer, with the request round trip removed (aligned lists)."""
    out = []
    for size, dl, rtt in zip(sizes_kbit, dls_s, rtts_ms, strict=True):
        transfer = max(dl - rtt / 1000.0, TRANSFER_FLOOR * dl, 1e-3)
        out.append(size / transfer)
    return out


def features6(sizes_kbit: list[float], dls_s: list[float], rtts_ms: list[float],
              context: bool = False) -> tuple[NDArray[Any], float]:
    """Causal feature vector of one decision and its reference level (kbit/s).

    Per past segment (newest last, zero-padded): log transfer goodput relative to the level, and log size in
    Mbit. Then log level (Mb/s), the spread of the last 5 log ratios, the RTT of the last download and the
    session's minimum RTT (both /100 ms), and the history length / N_PAST.

    With ``context``, seven session-context features over every download of the session so far are appended:
    - the 10%, 50% and 90% quantiles of the log goodput ratio to the level;
    - the standard deviation of the log goodputs;
    - the share of downloads below half the level;
    - segments since the last such dip, divided by 16 and capped at 1;
    - the session's download count, divided by 64 and capped at 1.
    """
    gp = transfer_goodputs(sizes_kbit, dls_s, rtts_ms)
    recent = sorted(gp[-8:])
    lvl = max(recent[len(recent) // 2] if recent else 1000.0, 50.0)
    lr = [math.log(max(g, 1.0) / lvl) for g in gp[-N_PAST:]]
    ls = [math.log(max(s, 1.0) / 1000.0) for s in sizes_kbit[-N_PAST:]]
    pad = N_PAST - len(lr)
    lr, ls = [0.0] * pad + lr, [0.0] * pad + ls
    spread = float(np.std(lr[-5:])) if len(gp) >= 2 else 0.0
    rtt_now = rtts_ms[-1] if rtts_ms else 50.0
    rtt_min = min(rtts_ms) if rtts_ms else 50.0
    tail = [math.log(lvl / 1000.0), spread, rtt_now / 100.0, rtt_min / 100.0, min(len(gp), N_PAST) / N_PAST]
    if context:
        tail += session_context(gp, lvl)
    return np.asarray(lr + ls + tail, dtype=np.float32), lvl


def session_context(gp: list[float], lvl: float) -> list[float]:
    """The N_CONTEXT session-level features of ``features6`` (zeros before the first download)."""
    if not gp:
        return [0.0] * N_CONTEXT
    lg = np.log(np.maximum(np.asarray(gp), 1.0) / lvl)
    dips = np.flatnonzero(np.asarray(gp) < 0.5 * lvl)
    since = (len(gp) - 1 - dips[-1]) if len(dips) else len(gp)
    q10, q50, q90 = np.quantile(lg, [0.1, 0.5, 0.9])
    return [float(q10), float(q50), float(q90), float(np.std(lg)), float(len(dips) / len(gp)),
            min(since / 16.0, 1.0), min(len(gp) / 64.0, 1.0)]


class History:
    """Every download of the session so far (size, time, RTT), for ``features6``.

    The state carries only the last few downloads, so the history is accumulated here. Every decision follows
    exactly one new download, whose size and time are the newest entries of the state's history and whose RTT is
    the state's (that of the last completed download).
    """

    def __init__(self) -> None:
        self.sizes_kbit: list[float] = []
        self.dls_s: list[float] = []
        self.rtts_ms: list[float] = []

    def observe(self, state: State) -> tuple[list[float], list[float], list[float]]:
        """Record the download that preceded this decision; return the session's aligned sizes, times, RTTs."""
        if state.size_history_kbit and state.download_history_s:
            self.sizes_kbit.append(state.size_history_kbit[-1])
            self.dls_s.append(state.download_history_s[-1])
            self.rtts_ms.append(state.rtt_ms)
        return self.sizes_kbit, self.dls_s, self.rtts_ms


def scenario_weights(taus: NDArray[Any] = TAUS6) -> NDArray[Any]:
    """Probability mass of each quantile scenario (midpoint rule; the tails go to the extreme quantiles)."""
    edges = np.concatenate([[0.0], (taus[1:] + taus[:-1]) / 2, [1.0]])
    return np.diff(edges)


def sequences(n_rungs: int, horizon: int) -> NDArray[Any]:
    """Every rung sequence of ``horizon`` segments whose steps change by at most MAX_STEP rungs."""
    seqs = [[r] for r in range(n_rungs)]
    for _ in range(horizon - 1):
        seqs = [s + [r] for s in seqs for r in range(n_rungs) if abs(r - s[-1]) <= MAX_STEP]
    return np.asarray(seqs, dtype=np.int64)


@dataclass(frozen=True)
class RCABR6Config:
    """Planning horizon (segments), the stall-safety quantile, the startup rule and the planner.

    planner "paths": the best expected-QoE rung sequence among those that do not stall on the risk_tau curve,
    with every forecast quantile held for the whole horizon. planner "dp": the first rung of an exact stochastic
    dynamic program over (buffer level, last rung), with each segment's capacity drawn from the forecast's
    per-segment quantiles. It is restricted to first rungs that have a stall-free sequence on the risk_tau curve
    (the same chance constraint). With ``persistence`` rho > 0 the link's quantile is a Markov chain: it stays
    the same from one segment to the next with probability rho and is otherwise redrawn from the forecast. The
    plan is closed-loop: each download reveals the quantile, and the next rung is chosen knowing it.
    rho = 0 is independent draws per segment.
    """

    horizon: int = 5
    risk_tau: float = 0.10
    startup_lowest: bool = True
    planner: str = "paths"
    buffer_grid_s: float = 0.25
    persistence: float = 0.0
    context: bool = False
    stall_weight: float = MU          # the planner's price of a second of stall (the metric's own is MU = 16)
    ttp_mix: float = 0.0              # dp: weight of the transmission-time predictor in the per-segment mixture

    def __post_init__(self) -> None:
        if not (1 <= self.horizon <= 16 and TAUS6[0] <= self.risk_tau <= TAUS6[-1]
                and self.planner in ("paths", "dp") and self.buffer_grid_s > 0 and 0.0 <= self.persistence < 1.0
                and self.stall_weight >= 0.0 and 0.0 <= self.ttp_mix <= 1.0):
            raise ValueError(f"invalid RCABR6Config {self}")


class RCABR6:
    """Forecaster -> chance-constrained MPC (physics v4 states only)."""

    def __init__(self, forecaster: Forecaster, ladder: LadderConfig, cfg: RCABR6Config = RCABR6Config(),
                 name: str = "rcabr6", grid: NDArray[Any] = CUM_GRID_S, ttp_nets: list[Any] | None = None) -> None:
        """``grid``: the horizons (s) of the forecaster's output columns (a property of the checkpoint).

        ``ttp_nets``: an optional transmission-time predictor (abr.policy.ttp_mpc.TTPNet per future step). With
        cfg.ttp_mix > 0 the DP's per-segment download-time distribution is the mixture of the capacity forecast's
        (weight 1 - ttp_mix) and this predictor's (weight ttp_mix): an ensemble of the two learned models.
        """
        if cfg.ttp_mix > 0 and not ttp_nets:
            raise ValueError("ttp_mix > 0 needs ttp_nets")
        self._fc, self._lad, self.cfg, self._name, self._ttp = forecaster, ladder, cfg, name, ttp_nets
        self._grid = np.asarray(grid, dtype=np.float64)
        self._q = np.asarray(ladder.bitrates_kbps, dtype=np.float64) / 1000.0
        # the chance constraint enumerates rung sequences, which grows as 5^h: the DP planner checks it over at most
        # FILTER_HORIZON segments and plans its value over the full horizon
        self._seqs = sequences(ladder.n_rungs, cfg.horizon if cfg.planner == "paths" else min(cfg.horizon, FILTER_HORIZON))
        self._w = scenario_weights()
        self._risk_idx = float(np.interp(cfg.risk_tau, TAUS6, np.arange(len(TAUS6))))
        self.reset()

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """Start a new session."""
        self._hist = History()

    def decide(self, state: State) -> int:
        """Choose the rung of the next segment."""
        if not state.size_history_kbit or not state.sizes_ahead_kbit:
            raise ValueError("RC-ABR 6 runs on physics v4 states (observed history and manifest sizes)")
        sizes, dls, rtts = self._hist.observe(state)
        if self.cfg.startup_lowest and not state.playing:
            return 0
        feats, lvl = features6(sizes, dls, rtts, self.cfg.context)
        table = np.sort(self._fc(feats), axis=0)                       # (taus, horizons) log relative capacity
        lo = int(math.floor(self._risk_idx))
        hi = min(lo + 1, len(TAUS6) - 1)
        frac = self._risk_idx - lo
        safe_row = (1 - frac) * table[lo] + frac * table[hi]
        ahead = np.asarray(state.sizes_ahead_kbit, dtype=np.float64)   # (k, rungs)
        _, stall = self._rollout(np.exp(safe_row) * lvl, state, ahead)
        ok = stall <= stall.min() + 1e-9
        if self.cfg.planner == "dp":
            allowed = np.zeros(self._lad.n_rungs, dtype=bool)
            allowed[np.unique(self._seqs[ok, 0])] = True
            q_first = (self._dp_mix(np.exp(table) * lvl, state, ahead, rtts) if self.cfg.ttp_mix > 0
                       else self._dp(np.exp(table) * lvl, state, ahead))
            return int(np.argmax(np.where(allowed, q_first, -np.inf)))
        ev = np.zeros(len(self._seqs))
        for w, row in zip(self._w, table, strict=True):
            val, _ = self._rollout(np.exp(row) * lvl, state, ahead)
            ev += w * val
        return int(self._seqs[int(np.argmax(np.where(ok, ev, -np.inf))), 0])

    def segment_rates(self, rates: NDArray[Any]) -> NDArray[Any]:
        """(taus, horizon) capacity quantiles of each planned segment's download interval, kbit/s.

        rates[q, j] is the q-quantile of the mean capacity over [0, grid[j]). Segment i is taken to occupy
        [i x seg, (i + 1) x seg). Its mean capacity at quantile q is the difference of the cumulative capacities
        at the two ends (the quantile curve read as a path), floored at 1 kbit/s.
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

    def _dp_mix(self, rates: NDArray[Any], state: State, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        """Expected linear QoE of each first rung under the mixture model (independent segments).

        Segment h's download time at rung r is drawn from a mixture: with weight 1 - ttp_mix, the capacity
        forecast's quantile atoms (rtt + size / segment rate, quantile weights); with weight ttp_mix, the
        transmission-time predictor's bins for that segment's real size. Backward induction over (buffer grid,
        last rung) as in ``_dp`` with persistence 0.
        """
        from abr.policy.ttp_mpc import BIN_TIMES, history_features, with_size
        lad, cfg = self._lad, self.cfg
        seg, cap, mu = lad.segment_duration_s, lad.buffer_cap_s, cfg.stall_weight
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        step_rates = self.segment_rates(rates)                                  # (taus, horizon)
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
            p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))    # (rungs, bins)
            expected = np.empty((nb, nr))
            for r in range(nr):
                times = np.concatenate([rtt + size[r] / step_rates[:, h], BIN_TIMES])           # (atoms,)
                probs = np.concatenate([(1.0 - cfg.ttp_mix) * self._w, cfg.ttp_mix * p_ttp[r]])
                stall = np.maximum(0.0, times[None, :] - start[:, None])                        # (B, atoms)
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - times[None, :]) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                expected[:, r] = ((self._q[r] - mu * stall + value[ni, r]) * probs[None, :]).sum(axis=1)
            q_val = expected[:, None, :] - sw[None, :, :]
            value = q_val.max(axis=2)
            if h == 0:
                return np.asarray(q_val[b0, state.last_rung])
        raise AssertionError("horizon >= 1")

    def _dp(self, rates: NDArray[Any], state: State, sizes: NDArray[Any]) -> NDArray[Any]:
        """Expected linear QoE of each first rung, by backward induction over (buffer grid, last rung)."""
        lad, cfg = self._lad, self.cfg
        seg, cap, mu = lad.segment_duration_s, lad.buffer_cap_s, cfg.stall_weight
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        step_rates = self.segment_rates(rates)                                  # (taus, horizon)
        rtt = state.rtt_ms / 1000.0
        # the real-time wait at a full buffer happens before the download starts
        start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid    # (B,)
        sw = np.abs(self._q[None, :] - self._q[:, None])                       # (last, r)
        nq = len(TAUS6)
        # trans[p, q]: probability of quantile q at a segment given quantile p at the previous one
        trans = cfg.persistence * np.eye(nq) + (1.0 - cfg.persistence) * self._w[None, :]
        value = np.zeros((nb, nr, nq))                  # value[b, last, quantile of the last segment] after the horizon
        b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
        for h in range(cfg.horizon - 1, -1, -1):
            size = sizes[min(h, len(sizes) - 1)]                                # (rungs,)
            dl = rtt + size[None, :] / step_rates[:, h][:, None]                # (taus, rungs)
            expected = np.empty((nb, nr, nq))                                   # [b, r, previous quantile]
            for r in range(nr):
                stall = np.maximum(0.0, dl[None, :, r] - start[:, None])        # (B, taus)
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - dl[None, :, r]) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                inner = self._q[r] - mu * stall + value[ni, r, np.arange(nq)[None, :]]   # (B, taus)
                expected[:, r, :] = inner @ trans.T
            q_val = expected[:, None, :, :] - sw[None, :, :, None]              # (B, last, r, previous quantile)
            value = q_val.max(axis=2)                                           # (B, last, previous quantile)
            if h == 0:
                # before the first download the quantile is unknown: the forecast's marginal
                return np.asarray(((expected[b0] @ self._w[:, None])[:, 0]) - sw[state.last_rung])
        raise AssertionError("horizon >= 1")

    def _rollout(self, mean_rate: NDArray[Any], state: State, sizes: NDArray[Any]) -> tuple[NDArray[Any], NDArray[Any]]:
        """(linear QoE value, total stall s) of every sequence on the capacity curve s -> s x mean_rate(s)."""
        lad = self._lad
        s_grid = np.concatenate([[0.0], self._grid])
        c_grid = np.concatenate([[0.0], np.maximum.accumulate(self._grid * mean_rate)])
        tail = max(float(mean_rate[-1]), 1.0)
        cg = c_grid + np.arange(len(c_grid)) * 1e-6                     # strictly increasing for the inverse

        def capacity(t: NDArray[Any]) -> NDArray[Any]:
            return np.where(t > s_grid[-1], c_grid[-1] + (t - s_grid[-1]) * tail, np.interp(t, s_grid, c_grid))

        def time_at(c: NDArray[Any]) -> NDArray[Any]:
            return np.where(c > cg[-1], s_grid[-1] + (c - cg[-1]) / tail, np.interp(c, cg, s_grid))

        seqs, seg, rtt = self._seqs, lad.segment_duration_s, state.rtt_ms / 1000.0
        n = len(seqs)
        t, buf = np.zeros(n), np.full(n, state.buffer_s)
        playing = np.full(n, state.playing)
        last_q = np.full(n, self._q[state.last_rung])
        val, tot_stall = np.zeros(n), np.zeros(n)
        for h in range(seqs.shape[1]):
            r = seqs[:, h]
            size = sizes[min(h, len(sizes) - 1), r]
            if REAL_TIME_PLAYBACK:
                wait = np.where(playing, np.maximum(0.0, buf + seg - lad.buffer_cap_s), 0.0)
                t, buf = t + wait, buf - wait
            dl = time_at(capacity(t + rtt) + size) - t
            stall = np.where(playing, np.maximum(0.0, dl - buf), dl)          # the startup wait is priced too
            tot_stall += np.where(playing, stall, 0.0)
            buf = np.minimum(np.where(playing, np.maximum(0.0, buf - dl) + seg, buf + seg), lad.buffer_cap_s)
            playing = playing | (buf >= lad.startup_buffer_s)
            q = self._q[r]
            val += q - self.cfg.stall_weight * stall - np.abs(q - last_q)
            last_q, t = q, t + dl
        return val, tot_stall
