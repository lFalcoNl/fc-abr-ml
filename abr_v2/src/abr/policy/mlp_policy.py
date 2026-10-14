"""A learned bitrate policy: a small MLP over causal player features and the capacity forecaster's output.

The network maps one decision's features to a score per ladder rung; the chosen rung is the argmax
(deterministic, so an episode's metrics are a deterministic function of the weights, which the
evolution-strategies trainer in pipeline/train_policy.py relies on). The forward pass is numpy only;
the forecaster (a training.capacity.QuantileCapacityNet ensemble behind a CapacityPredictor) is the
only torch call per decision.

Features (all causal; FEATURE_DIM values):
* log reference level (Mb/s) and the forecast's absolute log capacity at quantiles QS for horizons HS,
* buffer level and the playing flag,
* the last rung, one-hot,
* each rung's next-segment size as a download time at the reference level (log seconds),
* session progress.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import LadderConfig
from abr.policy.base import State
from abr.policy.lookahead import causal_features
from abr.policy.riskctl import CUM_GRID_S, TAUS, CapacityPredictor

QS = (0.05, 0.2, 0.5, 0.8)              # forecast quantiles fed to the network
HS = (4.0, 8.0, 16.0)                    # forecast horizons fed to the network (s)
_QI = [int(np.argmin(np.abs(TAUS - q))) for q in QS]
_HI = [int(np.argmin(np.abs(CUM_GRID_S - h))) for h in HS]


def feature_dim(n_rungs: int) -> int:
    return 1 + len(QS) * len(HS) + 2 + n_rungs + n_rungs + 1


@dataclass(frozen=True)
class MLPShape:
    """Layer sizes of the policy network (input, hidden..., output)."""

    sizes: tuple[int, ...]

    @property
    def n_params(self) -> int:
        return sum(a * b + b for a, b in zip(self.sizes[:-1], self.sizes[1:]))

    def unflatten(self, theta: NDArray[Any]) -> list[tuple[NDArray[Any], NDArray[Any]]]:
        """Flat parameter vector -> [(W, b), ...] views, layer by layer."""
        if theta.shape != (self.n_params,):
            raise ValueError(f"expected {self.n_params} parameters, got {theta.shape}")
        out, k = [], 0
        for a, b in zip(self.sizes[:-1], self.sizes[1:]):
            w = theta[k:k + a * b].reshape(a, b)
            k += a * b
            out.append((w, theta[k:k + b]))
            k += b
        return out

    def init(self, rng: np.random.Generator) -> NDArray[Any]:
        """Glorot-uniform weights, zero biases."""
        parts = []
        for a, b in zip(self.sizes[:-1], self.sizes[1:]):
            lim = math.sqrt(6.0 / (a + b))
            parts += [rng.uniform(-lim, lim, size=a * b), np.zeros(b)]
        return np.concatenate(parts)


def forward(layers: list[tuple[NDArray[Any], NDArray[Any]]], x: NDArray[Any]) -> NDArray[Any]:
    """tanh MLP; the last layer is linear (rung scores)."""
    h = x
    for i, (w, b) in enumerate(layers):
        h = h @ w + b
        if i < len(layers) - 1:
            h = np.tanh(h)
    return h


class NeuralABRPolicy:
    """Argmax over the network's rung scores; rung 0 only when no throughput estimate exists at all."""

    def __init__(self, name: str, theta: NDArray[Any], shape: MLPShape, predictor: CapacityPredictor,
                 ladder: LadderConfig, mean: NDArray[Any] | None = None, scale: NDArray[Any] | None = None) -> None:
        self._name = name
        self.shape = shape
        self.layers = shape.unflatten(np.asarray(theta, dtype=np.float64))
        self.pred = predictor
        self.lad = ladder
        d = shape.sizes[0]
        self.mean = np.zeros(d) if mean is None else np.asarray(mean, dtype=np.float64)
        self.scale = np.ones(d) if scale is None else np.asarray(scale, dtype=np.float64)
        sizes = [list(r) for r in ladder.real_sizes] if ladder.real_sizes else \
            [[b * ladder.segment_duration_s] for b in ladder.bitrates_kbps]
        self._sizes = np.asarray(sizes, dtype=np.float64)          # (rungs, segments), kbit
        self.reset()

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._rtts: list[float] = []
        self._seg = 0

    def features(self, state: State) -> NDArray[Any] | None:
        """The decision's raw feature vector, or None when no throughput estimate exists at all.

        Before the first measured goodput the player's initial estimate (state.throughput_kbps) stands in as a
        one-sample history, exactly as the MPC baselines do (RobustMPCPolicy._robust_throughput)."""
        hist = [x for x in state.throughput_history_kbps if x > 0]
        if not hist and state.throughput_kbps > 0:
            hist = [state.throughput_kbps]
        if not hist:
            return None
        feats, lvl = causal_features(hist, self._rtts, self.pred.use_rtt)
        table = self.pred(feats, hist, lvl)                         # (TAUS, CUM_GRID_S) log relative capacity
        llvl = math.log(lvl / 1000.0)
        fc = [llvl + float(table[qi, hi]) for qi in _QI for hi in _HI]
        onehot = np.zeros(self.lad.n_rungs)
        onehot[state.last_rung] = 1.0
        col = self._seg % self._sizes.shape[1]
        dl = np.log(np.maximum(self._sizes[:, col], 1.0) / lvl)      # log seconds to fetch each rung at the level
        prog = min(self._seg / 60.0, 1.0)
        return np.concatenate([[llvl], fc, [state.buffer_s / 20.0, 1.0 if state.playing else 0.0],
                               onehot, dl, [prog]])

    def decide(self, state: State) -> int:
        self._rtts.append(state.rtt_ms)
        x = self.features(state)
        self._seg += 1
        if x is None:
            return 0
        scores = forward(self.layers, (x - self.mean) / self.scale)
        return int(np.argmax(scores))


def from_spec(name: str, spec: dict[str, Any], predictor: CapacityPredictor, ladder: LadderConfig) -> NeuralABRPolicy:
    """Policy from a candidate spec {"kind": "neural", "shape": [...], "theta": [...], "mean", "scale", "net"}."""
    shape = MLPShape(tuple(int(s) for s in spec["shape"]))
    return NeuralABRPolicy(name, np.asarray(spec["theta"]), shape, predictor, ladder,
                           np.asarray(spec["mean"]), np.asarray(spec["scale"]))
