"""A Fugu-style controller: a learned transmission-time predictor plus stochastic MPC (Yan et al., NSDI 2020).

Fugu, the ABR algorithm of the Puffer platform, has two parts, both reproduced here:

* the Transmission Time Predictor (TTP): a neural network that outputs a probability distribution over how long
  sending a chunk of a given size will take, from the sizes and transmission times of the last chunks and
  connection statistics; one prediction per planning step ahead;
* a stochastic model-predictive controller: value iteration over the next HORIZON chunks on a buffer grid that
  maximises the EXPECTED QoE under the TTP's distributions and plays the first rung.

What differs from the original, on purpose, so that every controller in the comparison sees the same information
and optimises the same objective:

* the objective is this study's QoE linear (quality in Mb/s, rebuffer weight MU, switch weight 1), not Fugu's
  SSIM-based one, so it optimises what is scored;
* the TTP's inputs are the last HISTORY chunks' sizes and transmission times (the player's own measurements,
  rebuilt from its throughput history and the sizes it fetched) and the round-trip estimate, since the simulator
  carries no TCP statistics (congestion window, packets in flight); the planned chunk sizes are the nominal
  bitrate x duration, as for MPC, not the real encoded sizes;
* time bins are log-spaced (N_BINS bins between T_MIN and T_MAX seconds) instead of Fugu's 21 linear ones;
* the network is one MLP with the planning step as an input, not one network per step;
* the first decision, before any download has been measured, is MPC's (the same rule as the learned policy).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import LadderConfig
from abr.policy.base import State

HORIZON = 5
HISTORY = 8
N_BINS = 25
T_MIN, T_MAX = 0.04, 30.0
BIN_EDGES = np.geomspace(T_MIN, T_MAX, N_BINS + 1)
BIN_TIME = np.sqrt(BIN_EDGES[:-1] * BIN_EDGES[1:])      # geometric bin midpoints, seconds
BUF_STEP = 0.25
N_IN = 2 * HISTORY + 1 + 1 + HORIZON                    # past (log size, log time), rtt, proposed size, step one-hot


def time_bin(t_s: float) -> int:
    """The bin index of a transmission time (values outside the range go to the end bins)."""
    return int(min(N_BINS - 1, max(0, np.searchsorted(BIN_EDGES, t_s, side="right") - 1)))


def features(past: list[tuple[float, float]], rtt_ms: float, size_kbit: float, step: int) -> NDArray[np.float64]:
    """TTP input: the last HISTORY (size kbit, time s) pairs (oldest first, padded with the oldest), the round
    trip, the proposed chunk size and the planning step."""
    p = list(past[-HISTORY:])
    p = [p[0]] * (HISTORY - len(p)) + p
    x = []
    for s, t in p:
        x += [(math.log(max(s, 1.0)) - 8.0) / 2.0, (math.log(max(t, 0.01)) - 0.5) / 1.5]
    x += [(math.log(max(rtt_ms, 1.0)) - 4.0) / 1.0, (math.log(max(size_kbit, 1.0)) - 8.0) / 2.0]
    oh = [0.0] * HORIZON
    oh[step] = 1.0
    return np.asarray(x + oh, dtype=np.float64)


@dataclass
class TTP:
    """The predictor's weights: tanh MLP, softmax over time bins. Plain numpy so that it runs per decision."""

    layers: list[tuple[NDArray[np.float64], NDArray[np.float64]]]

    @classmethod
    def from_json(cls, d: dict[str, Any]) -> TTP:
        return cls([(np.asarray(w, dtype=np.float64), np.asarray(b, dtype=np.float64)) for w, b in d["layers"]])

    def to_json(self) -> dict[str, Any]:
        return {"layers": [[w.tolist(), b.tolist()] for w, b in self.layers]}

    def probs(self, x: NDArray[np.float64]) -> NDArray[np.float64]:
        """(n, N_IN) -> (n, N_BINS) probabilities."""
        h = x
        for i, (w, b) in enumerate(self.layers):
            h = h @ w + b
            if i < len(self.layers) - 1:
                h = np.tanh(h)
        h = h - h.max(axis=1, keepdims=True)
        e = np.exp(h)
        return e / e.sum(axis=1, keepdims=True)


class FuguPolicy:
    """Stochastic MPC over the TTP's transmission-time distributions."""

    def __init__(self, ttp: TTP, ladder: LadderConfig, mu: float = 16.0, name: str = "fugu",
                 first_rule: Any = None) -> None:
        self.ttp, self.lad, self.mu, self._name = ttp, ladder, float(mu), name
        self.first_rule = first_rule
        self._rate = np.asarray(ladder.bitrates_kbps, dtype=np.float64)
        self._q = self._rate / 1000.0
        self._nominal = self._rate * ladder.segment_duration_s                 # kbit
        self._rows = ([np.asarray(r, dtype=np.float64) for r in ladder.real_sizes] if ladder.real_sizes else None)
        self.reset()

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._rungs: list[int] = []

    def _past(self, state: State) -> list[tuple[float, float]]:
        """(size kbit, transmission time s) of the last chunks: the sizes this player fetched and the time each took,
        from its measured throughputs (time = size / throughput)."""
        tp = [x for x in state.throughput_history_kbps if x > 0][-HISTORY:]
        n, k = len(tp), len(self._rungs)
        out = []
        for j in range(n):
            idx = k - n + j
            r = self._rungs[idx]
            size = float(self._rows[r][idx % len(self._rows[r])]) if self._rows else float(self._nominal[r])
            out.append((size, size / tp[j]))
        return out

    def decide(self, state: State) -> int:
        first = not any(x > 0 for x in state.throughput_history_kbps)
        if first or not self._rungs:
            r = self.first_rule(state) if self.first_rule is not None else 0
            self._rungs.append(int(r))
            return int(r)
        r = self._plan(state, self._past(state))
        self._rungs.append(r)
        return r

    def _plan(self, state: State, past: list[tuple[float, float]]) -> int:
        n_r = self.lad.n_rungs
        seg, cap = self.lad.segment_duration_s, self.lad.buffer_cap_s
        # p[h, r, j]: probability that step h's chunk at rung r takes BIN_TIME[j] seconds
        x = np.stack([features(past, state.rtt_ms, self._nominal[r], h) for h in range(HORIZON) for r in range(n_r)])
        p = self.ttp.probs(x).reshape(HORIZON, n_r, N_BINS)
        n_b = int(round(cap / BUF_STEP)) + 1
        grid = np.arange(n_b) * BUF_STEP                                         # buffer levels
        t = BIN_TIME[None, :]                                                    # (1, J)
        # per buffer level and time bin: rebuffer seconds and next buffer (rows b, cols j)
        reb = np.maximum(0.0, t - grid[:, None])                                 # (B, J)
        nxt = np.minimum(cap, np.maximum(0.0, grid[:, None] - t) + seg)
        nxt_i = np.clip(np.rint(nxt / BUF_STEP).astype(int), 0, n_b - 1)         # (B, J)
        sw = np.abs(self._q[:, None] - self._q[None, :])                         # (last, next)
        v = np.zeros((n_b, n_r))                                                 # value of (buffer, last rung)
        for h in range(HORIZON - 1, 0, -1):
            # expected reward + continuation for choosing r from (b, last): (B, last, R)
            cont = v[nxt_i, :]                                                   # (B, J, R) value after rung r
            e_reb = np.einsum("rj,bj->br", p[h], reb)                            # (B, R)
            e_cont = np.einsum("rj,bjr->br", p[h], cont)                         # (B, R)
            q = (self._q[None, None, :] - self.mu * e_reb[:, None, :] - sw[None, :, :] + e_cont[:, None, :])
            v = q.max(axis=2)                                                    # (B, last)
        # the decision at the actual buffer, step 0
        b0 = state.buffer_s
        reb0 = np.maximum(0.0, t - b0)                                           # (1, J)
        nxt0 = np.clip(np.rint(np.minimum(cap, np.maximum(0.0, b0 - t) + seg) / BUF_STEP).astype(int), 0, n_b - 1)[0]
        e_reb0 = p[0] @ reb0[0]                                                  # (R,)
        e_cont0 = np.array([float(p[0, r] @ v[nxt0, r]) for r in range(n_r)])
        score = self._q - self.mu * e_reb0 - sw[state.last_rung] + e_cont0
        return int(np.argmax(score))
