"""Learned throughput-distribution forecaster for Scenario MPC.

The ML part of the v12 controller. It predicts, from causal player state only, the
distribution of the EFFECTIVE throughput over the planning horizon (harmonic mean of the trace
bandwidth over the next ``horizon_s`` seconds, which is what download time depends on), as a set
of quantiles. The quantiles become Scenario MPC's scenarios, so the planner banks buffer exactly
when the learned lower tail says a collapse is likely, and climbs where it says the link is
stable. This is a supervised regression on exogenous targets: no teacher, no RL, minutes on CPU.

Training data is collected on TRAIN traces only (synthetic train seeds + the real train windows
of ABR_REAL_SPLIT) by rolling behavior controllers through the shared simulator physics.
"""
from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any, cast

import numpy as np
import torch
from torch import nn

from abr.config import LadderConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.simulator import PlayerState, _index, _sample_at, build_state, n_segments_for, player_step
from abr.policy.base import State
from abr.policy.lcb import ConformalLCB

TAUS: tuple[float, ...] = (0.05, 0.15, 0.3, 0.5, 0.7, 0.85, 0.95)
HIST = 12

Arr = np.ndarray[Any, Any]
ScenarioSource = Callable[[State], tuple[Arr, Arr]]


def features(state: State, n_rungs_kbps: Sequence[int]) -> Arr:
    """Causal input vector for the forecaster.

    Last HIST log-goodputs (Mb/s, left-padded with the oldest), the history length, log of the
    current buffer and of the last rung's bitrate.
    """
    h = [x for x in (state.throughput_history_kbps or ()) if x > 1e-9][-HIST:]
    n = len(h)
    if not h:
        h = [max(state.throughput_kbps, 1.0)]
    h = [h[0]] * (HIST - len(h)) + list(h)
    lg = np.log(np.asarray(h, dtype=np.float64) / 1000.0)
    extra = [n / HIST, np.log1p(state.buffer_s), np.log(n_rungs_kbps[state.last_rung] / 1000.0),
             float(state.playing)]
    return cast(Arr, np.concatenate([lg, lg - lg[-1], extra]).astype(np.float32))


def effective_tp(trace: Trace, t_s: float, horizon_s: float) -> float:
    """Harmonic-mean trace bandwidth over [t, t + horizon) in kbps (the download-time-relevant rate)."""
    i0 = int(t_s / trace.tick_s)
    n = max(1, int(round(horizon_s / trace.tick_s)))
    bw = [max(1.0, trace.samples[_index(trace, i * trace.tick_s)].bandwidth_kbps) for i in range(i0, i0 + n)]
    return len(bw) / sum(1.0 / b for b in bw)


def collect(traces: Sequence[Trace], behaviors: Sequence[Any], ladder: LadderConfig, policy: PolicyConfig,
            horizon_s: float) -> tuple[Arr, Arr]:
    """(X, y): features at every decision of every behavior rollout, target log effective Mb/s."""
    xs: list[Arr] = []
    y: list[float] = []
    for tr in traces:
        for beh in behaviors:
            ps = PlayerState(lcb=ConformalLCB(policy.step_delta))
            beh.reset()
            for _ in range(n_segments_for(tr, ladder)):
                st = build_state(ps, _sample_at(tr, ps.t_s), 20, None)
                xs.append(features(st, ladder.bitrates_kbps))
                y.append(np.log(effective_tp(tr, ps.t_s, horizon_s) / 1000.0))
                r = max(0, min(ladder.n_rungs - 1, beh.decide(st)))
                player_step(ps, tr, ladder, r)
    return np.stack(xs), np.asarray(y, dtype=np.float32)


class QuantileNet(nn.Module):
    """MLP that outputs monotone (non-crossing) quantiles of log effective Mb/s."""

    def __init__(self, n_in: int, n_q: int = len(TAUS), hidden: int = 96) -> None:
        super().__init__()
        self.body = nn.Sequential(nn.Linear(n_in, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU())
        self.base = nn.Linear(hidden, 1)
        self.gaps = nn.Linear(hidden, n_q - 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Return the ``n_q`` quantiles per row, sorted ascending."""
        h = self.body(x)
        # monotone quantiles by construction: lowest + cumulative positive gaps
        return torch.cat([self.base(h), self.base(h) + torch.cumsum(nn.functional.softplus(self.gaps(h)), 1)], 1)


def pinball(pred: torch.Tensor, y: torch.Tensor, taus: torch.Tensor) -> torch.Tensor:
    """Mean pinball (quantile) loss of ``pred`` against ``y`` at levels ``taus``."""
    d = y[:, None] - pred
    return torch.maximum(taus * d, (taus - 1.0) * d).mean()


@dataclass
class Forecaster:
    """Trained quantile network plus its input standardization."""

    net: QuantileNet
    mean: Arr
    std: Arr
    taus: tuple[float, ...] = TAUS

    def quantiles_kbps(self, x: Arr) -> Arr:
        """Forecast quantiles of the horizon's effective throughput in kbps, one row per input."""
        with torch.no_grad():
            z = torch.from_numpy(((x - self.mean) / self.std).astype(np.float32))
            return cast(Arr, np.exp(self.net(z).numpy()) * 1000.0)

    def save(self, path: str) -> None:
        """Write weights, standardization and quantile levels to ``path``."""
        torch.save({"state": self.net.state_dict(), "mean": self.mean, "std": self.std,
                    "taus": self.taus, "n_in": int(self.mean.size)}, path)

    @staticmethod
    def load(path: str) -> Forecaster:
        """Load a Forecaster written by ``save`` (in eval mode)."""
        d = torch.load(path, weights_only=False)
        net = QuantileNet(d["n_in"], len(d["taus"]))
        net.load_state_dict(d["state"])
        net.eval()
        return Forecaster(net, d["mean"], d["std"], tuple(d["taus"]))


def train(x: Arr, y: Arr, xv: Arr, yv: Arr, seed: int = 7,
          epochs: int = 40, lr: float = 2e-3, log: Callable[[str], Any] = print) -> Forecaster:
    """Fit a Forecaster by pinball loss; keep the epoch with the best validation loss."""
    torch.manual_seed(seed)
    np.random.seed(seed)
    mean, std = x.mean(0), x.std(0) + 1e-6
    net = QuantileNet(x.shape[1])
    opt = torch.optim.Adam(net.parameters(), lr=lr, weight_decay=1e-5)
    taus = torch.tensor(TAUS)
    xt = torch.from_numpy(((x - mean) / std).astype(np.float32))
    yt = torch.from_numpy(y)
    xvt = torch.from_numpy(((xv - mean) / std).astype(np.float32))
    yvt = torch.from_numpy(yv)
    best, best_state = 1e9, None
    for ep in range(epochs):
        net.train()
        perm = torch.randperm(xt.shape[0])
        for i in range(0, xt.shape[0], 512):
            b = perm[i:i + 512]
            loss = pinball(net(xt[b]), yt[b], taus)
            opt.zero_grad()
            loss.backward()  # type: ignore[no-untyped-call]  # torch stubs mark Tensor.backward untyped
            opt.step()
        net.eval()
        with torch.no_grad():
            vl = float(pinball(net(xvt), yvt, taus))
            cov = (yvt[:, None] <= net(xvt)).float().mean(0).numpy()
        if vl < best:
            best, best_state = vl, {k: v.clone() for k, v in net.state_dict().items()}
        if ep % 5 == 0 or ep == epochs - 1:
            log(f"[forecast] epoch {ep} val_pinball={vl:.4f} coverage={np.round(cov, 3).tolist()}")
    net.load_state_dict(cast(dict[str, Any], best_state))
    net.eval()
    return Forecaster(net, mean, std)


def learned_scenarios(fc: Forecaster, ladder: LadderConfig, scale: float = 1.0) -> ScenarioSource:
    """Scenario source for ScenarioMPCPolicy: the forecast quantiles as equal-mass scenarios.

    ``scale`` < 1 shifts all scenarios down (a single validation-selected safety knob).
    """
    w = np.full(len(fc.taus), 1.0 / len(fc.taus))

    def src(state: State) -> tuple[Arr, Arr]:
        q = fc.quantiles_kbps(features(state, ladder.bitrates_kbps)[None, :])[0]
        return q * scale, w
    return src


# ---------------------------------------------------------------------------------------------
# Collapse hazard: P(the horizon's effective throughput falls below ``frac`` x the recent median)
# ---------------------------------------------------------------------------------------------

def collapse_labels(x: Arr, y: Arr, frac: float = 0.35, recent: int = 8) -> Arr:
    """Binary collapse labels for the hazard model.

    1 where log effective Mb/s over the horizon < log(frac) + log median of the last ``recent``
    goodputs (features() puts the HIST log-goodputs first).
    """
    med = np.median(x[:, HIST - recent:HIST], axis=1)
    return cast(Arr, (y < np.log(frac) + med).astype(np.float32))


class HazardNet(nn.Module):
    """MLP that outputs the collapse logit."""

    def __init__(self, n_in: int, hidden: int = 64) -> None:
        super().__init__()
        self.f = nn.Sequential(nn.Linear(n_in, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU(),
                               nn.Linear(hidden, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Return one collapse logit per row."""
        return cast(torch.Tensor, self.f(x).squeeze(-1))


@dataclass
class Hazard:
    """Trained collapse-hazard network plus its input standardization and collapse depth."""

    net: HazardNet
    mean: Arr
    std: Arr
    frac: float

    def prob(self, x: Arr) -> Arr:
        """Collapse probability per input row."""
        with torch.no_grad():
            z = torch.from_numpy(((x - self.mean) / self.std).astype(np.float32))
            return cast(Arr, torch.sigmoid(self.net(z)).numpy())

    def save(self, path: str) -> None:
        """Write weights, standardization and ``frac`` to ``path``."""
        torch.save({"state": self.net.state_dict(), "mean": self.mean, "std": self.std,
                    "frac": self.frac, "n_in": int(self.mean.size)}, path)

    @staticmethod
    def load(path: str) -> Hazard:
        """Load a Hazard written by ``save`` (in eval mode)."""
        d = torch.load(path, weights_only=False)
        net = HazardNet(d["n_in"])
        net.load_state_dict(d["state"])
        net.eval()
        return Hazard(net, d["mean"], d["std"], d["frac"])


def _auc(p: Arr, lab: Arr) -> float:
    pos, neg = p[lab > 0.5], p[lab < 0.5]
    if pos.size == 0 or neg.size == 0:
        return float("nan")
    order = np.argsort(np.concatenate([pos, neg]))
    ranks = np.empty(order.size)
    ranks[order] = np.arange(1, order.size + 1)
    return float((ranks[:pos.size].sum() - pos.size * (pos.size + 1) / 2) / (pos.size * neg.size))


def train_hazard(x: Arr, lab: Arr, xv: Arr, labv: Arr, frac: float,
                 seed: int = 7, epochs: int = 30, lr: float = 2e-3,
                 log: Callable[[str], Any] = print) -> Hazard:
    """Fit a Hazard by BCE; keep the epoch with the best validation loss."""
    torch.manual_seed(seed)
    mean, std = x.mean(0), x.std(0) + 1e-6
    net = HazardNet(x.shape[1])
    opt = torch.optim.Adam(net.parameters(), lr=lr, weight_decay=1e-5)
    xt = torch.from_numpy(((x - mean) / std).astype(np.float32))
    yt = torch.from_numpy(lab)
    xvt = torch.from_numpy(((xv - mean) / std).astype(np.float32))
    yvt = torch.from_numpy(labv)
    lossf = nn.BCEWithLogitsLoss()
    best, best_state = 1e9, None
    for ep in range(epochs):
        net.train()
        perm = torch.randperm(xt.shape[0])
        for i in range(0, xt.shape[0], 512):
            b = perm[i:i + 512]
            loss = lossf(net(xt[b]), yt[b])
            opt.zero_grad()
            loss.backward()
            opt.step()
        net.eval()
        with torch.no_grad():
            lv = net(xvt)
            vl = float(lossf(lv, yvt))
        if vl < best:
            best, best_state = vl, {k: v.clone() for k, v in net.state_dict().items()}
        if ep % 5 == 0 or ep == epochs - 1:
            p = torch.sigmoid(lv).numpy()
            log(f"[hazard] epoch {ep} val_bce={vl:.4f} auc={_auc(p, labv):.3f} "
                f"base_rate={labv.mean():.3f} mean_p={p.mean():.3f}")
    net.load_state_dict(cast(dict[str, Any], best_state))
    net.eval()
    return Hazard(net, mean, std, frac)


def hazard_scenarios(hz: Hazard, ladder: LadderConfig, window: int = 8, gain: float = 1.0,
                     floor: float = 0.0, out_frac: float | None = None) -> ScenarioSource:
    """Empirical-history scenarios plus a learned-hazard collapse scenario.

    Empirical-history scenarios for the normal regime + a collapse scenario whose mass is the
    LEARNED, state-dependent hazard (x ``gain``, at least ``floor``). Depth = hz.frac x median
    unless ``out_frac`` overrides it.
    """
    from abr.policy.scenario_mpc import empirical_scenarios
    base = empirical_scenarios(window)
    depth = hz.frac if out_frac is None else out_frac

    def src(state: State) -> tuple[Arr, Arr]:
        tp, w = base(state)
        p = float(hz.prob(features(state, ladder.bitrates_kbps)[None, :])[0])
        p = min(0.95, max(floor, gain * p))
        return np.append(tp, depth * float(np.median(tp))), np.append(w * (1.0 - p), p)
    return src
