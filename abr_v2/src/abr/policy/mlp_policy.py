"""A learned bitrate policy: a small MLP over causal player features and the capacity forecaster's output.

The network maps one decision's features to a score per ladder rung; the chosen rung is the argmax
(deterministic, so an episode's metrics are a deterministic function of the weights, which the
evolution-strategies trainer in pipeline/train_policy.py relies on). The forward pass is numpy only;
the forecaster (a training.capacity.QuantileCapacityNet ensemble behind a CapacityPredictor) is the
only torch call per decision.

Features (feature_dim values), feature set "parity":
* log reference level (Mb/s) and the forecast's absolute log capacity at quantiles QS for horizons HS,
* buffer level and the playing flag,
* the last rung, one-hot.
Feature set "full" (the first networks, P9 to P11) adds each rung's REAL next-segment size as a download time
at the reference level and the session progress. An audit found both to be information the MPC baseline does
not use (it plans with nominal sizes and a horizon that never shrinks at the video end), so "parity" drops them:
the network then sees nothing about the video or the session position that the baseline does not.
Feature set "parity_dl" adds each rung's download time at the reference level computed from the NOMINAL
segment size (bitrate times segment length), exactly what MPC plans with: scale-free inputs that keep the
network's rung choice consistent on links far slower or faster than most training windows.

First decision. Before any download has been measured, the simulator gives every controller the same initial
bandwidth hint (state.throughput_kbps, the trace sample at t = 0, a simulator convention no real player has).
With a first_rule (spec "first_decision") that decision is delegated to the baseline's own planner, so the
hint leads both controllers to the same first rung and the network gains nothing from it.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import LadderConfig
from abr.policy.base import State
from abr.policy.classics import RobustMPCPolicy
from abr.policy.lookahead import causal_features
from abr.policy.riskctl import CUM_GRID_S, TAUS, CapacityPredictor

QS = (0.05, 0.2, 0.5, 0.8)              # forecast quantiles fed to the network
HS = (4.0, 8.0, 16.0)                    # forecast horizons fed to the network (s)
_QI = [int(np.argmin(np.abs(TAUS - q))) for q in QS]
_HI = [int(np.argmin(np.abs(CUM_GRID_S - h))) for h in HS]


FEATURE_SETS = ("full", "parity", "parity_dl")


def feature_dim(n_rungs: int, feature_set: str = "full") -> int:
    if feature_set not in FEATURE_SETS:
        raise ValueError(f"unknown feature set {feature_set!r}")
    base = 1 + len(QS) * len(HS) + 2 + n_rungs
    return {"full": base + n_rungs + 1, "parity": base, "parity_dl": base + n_rungs}[feature_set]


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


FirstRule = Callable[[State], int]


def mpc_first_rule(ladder: LadderConfig, horizon: int, mu: float) -> FirstRule:
    """The MPC baseline's decision before any measurement: a fresh RobustMPC planner on the initial estimate.

    With no measured goodput the robust discount is empty, so this is exactly the plain-MPC baseline's choice
    (both plan on the one-sample harmonic mean of state.throughput_kbps)."""
    mpc = RobustMPCPolicy(ladder, horizon=horizon, mu=mu)

    def rule(state: State) -> int:
        mpc.reset()
        return mpc.decide(state)
    return rule


class NeuralABRPolicy:
    """Argmax over the network's rung scores; rung 0 only when no throughput estimate exists at all."""

    def __init__(self, name: str, theta: NDArray[Any], shape: MLPShape, predictor: CapacityPredictor,
                 ladder: LadderConfig, mean: NDArray[Any] | None = None, scale: NDArray[Any] | None = None,
                 feature_set: str = "full", first_rule: FirstRule | None = None) -> None:
        if shape.sizes[0] != feature_dim(ladder.n_rungs, feature_set):
            raise ValueError(f"input size {shape.sizes[0]} does not match feature set {feature_set!r}")
        self._name = name
        self.feature_set = feature_set
        self.first_rule = first_rule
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
        self._nominal = np.asarray(ladder.bitrates_kbps, dtype=np.float64) * ladder.segment_duration_s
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
        x = [[llvl], fc, [state.buffer_s / 20.0, 1.0 if state.playing else 0.0], onehot]
        if self.feature_set == "full":
            col = self._seg % self._sizes.shape[1]
            dl = np.log(np.maximum(self._sizes[:, col], 1.0) / lvl)  # log seconds to fetch each rung at the level
            x += [dl, [min(self._seg / 60.0, 1.0)]]
        elif self.feature_set == "parity_dl":                   # the same at NOMINAL sizes, as MPC plans
            x += [np.log(self._nominal / lvl)]
        return np.concatenate(x)

    def delegates(self, state: State) -> bool:
        """True when this decision goes to the first rule (one is set and nothing has been measured yet)."""
        return self.first_rule is not None and not any(x > 0 for x in state.throughput_history_kbps)

    def observe(self, state: State) -> NDArray[Any] | None:
        """Advance the per-session state by one decision and return the network's input for it
        (None when the network does not decide: delegated, or no estimate at all). decide() and the
        imitation-data collector both step through here, so their features are the same by construction."""
        self._rtts.append(state.rtt_ms)
        x = None if self.delegates(state) else self.features(state)
        self._seg += 1
        return x

    def decide(self, state: State) -> int:
        x = self.observe(state)
        if x is None:
            return self.first_rule(state) if self.delegates(state) else 0
        scores = forward(self.layers, (x - self.mean) / self.scale)
        return int(np.argmax(scores))


def from_spec(name: str, spec: dict[str, Any], predictor: CapacityPredictor, ladder: LadderConfig) -> NeuralABRPolicy:
    """Policy from a candidate spec {"kind": "mlp", "shape": [...], "theta": [...], "mean", "scale", "net",
    optional "features" ("full" when absent) and "first_decision" {"rule": "mpc", "horizon", "mu"}}."""
    shape = MLPShape(tuple(int(s) for s in spec["shape"]))
    fd = spec.get("first_decision")
    rule = None
    if fd is not None:
        if fd.get("rule") != "mpc":
            raise ValueError(f"unknown first-decision rule {fd!r}")
        rule = mpc_first_rule(ladder, int(fd["horizon"]), float(fd["mu"]))
    mean, scale = spec.get("mean"), spec.get("scale")
    return NeuralABRPolicy(name, np.asarray(spec["theta"]), shape, predictor, ladder,
                           None if mean is None else np.asarray(mean), None if scale is None else np.asarray(scale),
                           spec.get("features", "full"), rule)


class FirstDecisionDelegate:
    """Any controller with its pre-measurement decision taken by a first rule (see the module docstring).

    The wrapped controller is not called for that decision, so its per-session state starts at the first
    decision that has a measurement."""

    def __init__(self, inner: Any, first_rule: FirstRule) -> None:
        self.inner, self.first_rule = inner, first_rule

    @property
    def name(self) -> str:
        return str(self.inner.name)

    def reset(self) -> None:
        self.inner.reset()

    def decide(self, state: State) -> int:
        if not any(x > 0 for x in state.throughput_history_kbps):
            return self.first_rule(state)
        return int(self.inner.decide(state))


class DwellGuard:
    """Hysteresis on up-switches during playback; down-switches and the startup climb are never held.

    dwell > 0: an up-switch is held until `dwell` segments have passed since the last rung change.
    osc_hold > 0: an up-switch is held while at least `osc_hold` of the last `osc_window` decisions (0: the
    default OSC_WINDOW) changed the rung, which singles out sessions that are already oscillating and leaves
    calm ones untouched.
    safe_buf > 0: a one-rung down-switch is held while the buffer is at least `safe_buf` seconds: with that much
    buffered, a small step down protects against nothing and only adds a rung change (it would otherwise
    be followed by the step back up). Larger down-steps are never held.
    All 0 changes nothing. Targets rung oscillation on volatile links, where a controller that tracks the
    forecast flips up and down while a smoother baseline holds; the inner controller re-plans from the actual
    last rung each time."""

    OSC_WINDOW = 8

    def __init__(self, inner: Any, dwell: int, osc_hold: int = 0, osc_window: int = 0, safe_buf: float = 0.0) -> None:
        self.inner, self.dwell, self.osc_hold = inner, int(dwell), int(osc_hold)
        self.safe_buf = float(safe_buf)
        self.osc_window = int(osc_window) or self.OSC_WINDOW
        self.reset_state()

    def reset_state(self) -> None:
        self._since = self.dwell
        self._changes: list[int] = []

    @property
    def name(self) -> str:
        return str(self.inner.name)

    def reset(self) -> None:
        self.inner.reset()
        self.reset_state()

    def decide(self, state: State) -> int:
        r = int(self.inner.decide(state))
        if r > state.last_rung and state.playing:
            recent = sum(self._changes[-self.osc_window:])
            if self._since < self.dwell or (self.osc_hold > 0 and recent >= self.osc_hold):
                r = state.last_rung
        if (self.safe_buf > 0 and r == state.last_rung - 1 and state.playing and state.buffer_s >= self.safe_buf):
            r = state.last_rung
        changed = r != state.last_rung
        self._since = 0 if changed else self._since + 1
        self._changes.append(int(changed))
        return r
