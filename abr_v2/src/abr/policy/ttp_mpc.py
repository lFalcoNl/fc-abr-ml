"""TTP-MPC: a simulator-faithful approximation of Fugu (Yan et al., "Learning in situ", USENIX NSDI 2020).

Reimplemented from the paper's description; no Puffer code is copied (the repository has no licence file).
Design and every difference from deployed Fugu: analysis_nistall/AMENDMENT_FUGU.md. In short:

* TTP: one small fully connected network per future step i = 1..H_MAX (the paper trains a separate
  predictor for each chunk of the horizon). Input: the last PAST chunks' measured throughputs, nominal sizes
  and implied transmission times, the current and minimum RTT, and the candidate chunk's size. Output: a
  distribution over transmission time in N_BINS bins of BIN_S seconds (the last bin open-ended).
* Deployed Fugu also feeds TCP state (cwnd, bytes in flight, TCP delivery_rate). This simulator replays
  per-second capacity and has no TCP state, so those inputs are omitted (not proxied).
* Planner: dynamic programming over (step, buffer level, last rung) maximising the EXPECTED evaluation
  objective (segment Mb/s - mu x stall s - |Mb/s change|) under the TTP distributions. Fugu maximises an
  SSIM-based objective; this ladder carries no SSIM, so the metric's own terms are used, as by the MPC
  baselines. Plans with NOMINAL chunk sizes, like every baseline here.
* The first decision (no measurement yet) is delegated to plain MPC's planner on the initial estimate,
  the information-parity convention used for every controller in this pipeline.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import LadderConfig
from abr.policy.base import State

PAST = 8
H_MAX = 8
N_BINS = 21
BIN_S = 0.5
N_FEAT = 3 * PAST + 3 + 1          # per past chunk: log tp, log size, transmission time; rtt, min rtt, count; size


def bin_of(t_s: float) -> int:
    """Transmission time -> bin index (0.5 s bins, the last bin is >= 10 s)."""
    return int(min(N_BINS - 1, max(0, math.floor(t_s / BIN_S))))


BIN_TIMES = np.array([(k + 0.5) * BIN_S for k in range(N_BINS - 1)] + [(N_BINS - 1) * BIN_S + 2.0 * BIN_S])


def history_features(tp_hist: list[float], size_hist: list[float], rtt_ms: float, min_rtt_ms: float) -> NDArray[Any]:
    """The causal part of the TTP input (everything except the candidate size)."""
    f = np.zeros(N_FEAT - 1, dtype=np.float32)
    n = min(PAST, len(tp_hist), len(size_hist))
    for j in range(n):
        tp = max(tp_hist[-1 - j], 1.0)
        size = max(size_hist[-1 - j], 1.0)
        f[3 * j] = math.log(tp / 1000.0)
        f[3 * j + 1] = math.log(size / 1000.0)
        f[3 * j + 2] = min(size / tp, 30.0) / 10.0
    f[3 * PAST] = rtt_ms / 100.0
    f[3 * PAST + 1] = min_rtt_ms / 100.0
    f[3 * PAST + 2] = n / PAST
    return f


def with_size(hist_f: NDArray[Any], size_kbit: float) -> NDArray[Any]:
    return np.concatenate([hist_f, np.array([math.log(max(size_kbit, 1.0) / 1000.0)], dtype=np.float32)])


@dataclass
class TTPNet:
    """A numpy MLP: N_FEAT -> 64 -> 64 -> N_BINS, ReLU, softmax output; with input standardisation."""
    mu: NDArray[Any]
    sd: NDArray[Any]
    w: list[NDArray[Any]]
    b: list[NDArray[Any]]

    def probs(self, x: NDArray[Any]) -> NDArray[Any]:
        h = (x - self.mu) / self.sd
        for i, (w, b) in enumerate(zip(self.w, self.b)):
            h = h @ w + b
            if i < len(self.w) - 1:
                h = np.maximum(h, 0.0)
        h = h - h.max(axis=-1, keepdims=True)
        e = np.exp(h)
        return e / e.sum(axis=-1, keepdims=True)


def load_ttp(path: str) -> list[TTPNet]:
    """A saved TTP set: one net per future step (npz with mu, sd, w{step}_{layer}, b{step}_{layer})."""
    z = np.load(path)
    nets = []
    for i in range(int(z["n_steps"])):
        layers = int(z["n_layers"])
        nets.append(TTPNet(z["mu"], z["sd"], [z[f"w{i}_{k}"] for k in range(layers)], [z[f"b{i}_{k}"] for k in range(layers)]))
    return nets


class TTPMPCPolicy:
    """Stochastic MPC over the TTP's transmission-time distributions (simulator-faithful Fugu approximation)."""

    def __init__(self, ladder: LadderConfig, nets: list[TTPNet], horizon: int = 5, mu: float = 16.0,
                 buffer_grid_s: float = 0.25, name: str = "ttp_mpc") -> None:
        assert 1 <= horizon <= len(nets)
        self._lad, self._nets, self._h, self._mu, self._grid, self._name = ladder, nets, int(horizon), float(mu), \
            float(buffer_grid_s), name
        self._nominal = [r * ladder.segment_duration_s for r in ladder.bitrates_kbps]      # kbit
        self._q = np.array([r / 1000.0 for r in ladder.bitrates_kbps])
        self.reset()

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._sizes: list[float] = []
        self._min_rtt = float("inf")
        self._prev_rtt: float | None = None
        self._first = True

    def _first_decision(self, state: State) -> int:
        """Plain MPC (Yin et al.) on the initial estimate, as every controller's pre-measurement rule."""
        from abr.policy.classics import RobustMPCPolicy
        mpc = RobustMPCPolicy(self._lad, horizon=self._h, mu=self._mu)
        mpc._robust_throughput = lambda s: max(s.throughput_kbps, 0.0)         # type: ignore[method-assign]
        return int(mpc.decide(state))

    def decide(self, state: State) -> int:
        # RTT of the last COMPLETED chunk: the simulator's current-second RTT is the one measured during the
        # download about to start (audit 2026-10-16, section 2.3), so it is lagged one decision here
        rtt, self._prev_rtt = self._prev_rtt, state.rtt_ms
        if rtt is not None:
            self._min_rtt = min(self._min_rtt, rtt)
        hist = [x for x in state.throughput_history_kbps if x > 0]
        if self._first or not hist or not self._sizes:
            self._first = False
            r = self._first_decision(state)
            self._sizes.append(self._nominal[r])
            return r
        hf = history_features(hist, self._sizes, rtt if rtt is not None else state.rtt_ms, self._min_rtt)
        # transition probabilities P[step, rung, bin]
        x = np.stack([with_size(hf, s) for s in self._nominal])                           # (rungs, feat)
        P = np.stack([self._nets[i].probs(x) for i in range(self._h)])                     # (H, rungs, bins)
        r = self._plan(P, state.buffer_s, state.last_rung)
        self._sizes.append(self._nominal[r])
        return r

    def _plan(self, P: NDArray[Any], buf0: float, last0: int) -> int:
        lad = self._lad
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        grid = np.arange(0.0, cap + 1e-9, self._grid)                                       # (B,)
        nb, nr = len(grid), lad.n_rungs
        # next-buffer index and stall for each (buffer, bin): independent of the rung
        t = BIN_TIMES[None, :]
        stall = np.maximum(0.0, t - grid[:, None])                                          # (B, bins)
        nxt = np.minimum(cap, np.maximum(0.0, grid[:, None] - t) + seg)
        nxt_i = np.clip(np.rint(nxt / self._grid).astype(int), 0, nb - 1)                   # (B, bins)
        V = np.zeros((nb, nr))                                                              # value after the horizon
        best_first = None
        for step in range(self._h - 1, -1, -1):
            # Q[b, last, r] = sum_bins P[step, r, bin] * (q_r - mu*stall + V[nxt, r]) - |q_r - q_last|
            exp_part = np.empty((nb, nr))
            for r in range(nr):
                exp_part[:, r] = (P[step, r][None, :] * (self._q[r] - self._mu * stall + V[nxt_i, r])).sum(axis=1)
            sw = np.abs(self._q[None, :] - self._q[:, None])                               # (last, r)
            Q = exp_part[:, None, :] - sw[None, :, :]                                       # (B, last, r)
            V = Q.max(axis=2)
            if step == 0:
                b0 = int(np.clip(round(buf0 / self._grid), 0, nb - 1))
                best_first = int(np.argmax(Q[b0, last0]))
        return int(best_first)
