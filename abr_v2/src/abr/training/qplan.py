"""Learned lookahead value ("Q-plan" ML controller, HARD_SCENARIO_RULE.md).

The lookahead planner (policy/lookahead.py) needs, at each decision, the EXPECTED value of every
(first rung, continuation rule) pair over the channel's uncertain future. The analog-ensemble planner
estimates that expectation by averaging over the k nearest training situations. This module LEARNS it
instead, by Monte-Carlo regression:

* From every decision point of every TRAINING trace (several behaviour policies, several randomised
  player states per point), the exact player physics is rolled out on the trace's TRUE continuation for
  every first rung x continuation rule. One future is one unbiased sample of the conditional value.
* An MLP regresses those samples on the causal features (goodput history, link level, RTT now and
  before, buffer, last rung, upcoming segment sizes). Its least-squares fit is the conditional mean,
  i.e. the expected value the planner wants, smoothed across situations instead of over k neighbours.

At play time the controller evaluates the network once and plays the rung whose best continuation has
the highest predicted value. It sees only causal state; the futures are used only to make labels.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np
import torch
from numpy.typing import NDArray
from torch import nn

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.data.traces import Trace
from abr.policy.base import State
from abr.policy.lookahead import FUTURE_S, _Channel, causal_features


@dataclass(frozen=True)
class QPlanConfig:
    """Label and network knobs (selected on development seeds only)."""

    horizon: int = 5
    alphas: tuple[float, ...] = (0.3, 0.5, 0.7, 0.9, 1.1)
    buf_floor_s: float = 4.0
    terminal_w: float = 0.5
    mu: float = 16.0
    states_per_point: int = 4         # randomised player states per decision point (plus the real one)
    hidden: int = 256
    epochs: int = 30
    lr: float = 1e-3
    batch: int = 1024
    value_scale: float = 10.0
    behaviours: tuple[str, ...] = field(default=("robustmpc", "bola", "ewma"))


def features_batch(hist8: NDArray[Any], rtt_now: NDArray[Any], rtt_prev: NDArray[Any]) -> NDArray[Any]:
    """Vectorised policy.lookahead.causal_features (use_rtt=True) for rows of the last 8 goodputs.

    ``hist8`` is (n, 8), oldest first, NaN where the session has fewer samples.
    """
    n = hist8.shape[0]
    cnt = np.sum(~np.isnan(hist8), axis=1)
    srt = np.sort(hist8, axis=1)                                         # NaN last
    lvl = np.maximum(srt[np.arange(n), np.maximum(cnt, 1) // 2 * (cnt > 0)], 50.0)
    lvl = np.where(cnt > 0, lvl, 1000.0)
    last6 = hist8[:, -6:]
    lr = np.where(np.isnan(last6), 0.0, np.log(np.maximum(np.nan_to_num(last6, nan=1.0), 1.0) / lvl[:, None]))
    spread = np.where(np.minimum(cnt, 6) >= 2, np.std(lr[:, -5:], axis=1), 0.0)
    cols = [lr, np.log(lvl / 1000.0)[:, None], spread[:, None], (np.minimum(cnt, 8) / 8.0)[:, None],
            ((rtt_now - 60.0) / 60.0)[:, None], ((rtt_prev - 60.0) / 60.0)[:, None]]
    return np.asarray(np.concatenate(cols, axis=1), dtype=np.float32)


def size_table(ladder: LadderConfig) -> NDArray[Any]:
    """(n_rungs, n_segments) segment sizes in kbit (nominal when the manifest is absent)."""
    seg = ladder.segment_duration_s
    if ladder.real_sizes:
        return np.asarray([list(r) for r in ladder.real_sizes], dtype=np.float64)
    return np.asarray([[b * seg] for b in ladder.bitrates_kbps], dtype=np.float64)


def batched_values(ch: _Channel, buf0: NDArray[Any], playing0: NDArray[Any], last0: NDArray[Any],
                   hist0: NDArray[Any], seg0: NDArray[Any], rtt0: NDArray[Any], rttp0: NDArray[Any],
                   ladder: LadderConfig, sizes: NDArray[Any], cfg: QPlanConfig,
                   cont_net: QNet | None = None) -> NDArray[Any]:
    """Rollout value of every (first rung, continuation) for B independent (state, future) pairs.

    Continuations: the rate rules ``cfg.alphas`` (same physics and rule as LookaheadPolicy._rollout),
    or, with ``cont_net``, that network's own greedy policy (fitted Q iteration). ``hist0`` is the last 8
    goodputs (NaN-padded). Returns (B, n_rungs, n_rules) with n_rules = 1 for a network continuation.
    """
    b = buf0.shape[0]
    n_r, n_c = ladder.n_rungs, (1 if cont_net is not None else len(cfg.alphas))
    nominal = np.asarray(ladder.bitrates_kbps, dtype=np.float64) * ladder.segment_duration_s
    per = n_r * n_c
    kidx = np.repeat(np.arange(b), per)
    first = np.tile(np.repeat(np.arange(n_r), n_c), b)
    alpha = np.tile(np.asarray(cfg.alphas[:n_c], dtype=np.float64), b * n_r)
    t = np.zeros(b * per)
    buf = np.repeat(buf0.astype(np.float64), per)
    playing = np.repeat(playing0.astype(bool), per)
    last = np.repeat(last0.astype(np.int64), per)
    hist = np.repeat(hist0.astype(np.float64), per, axis=0)
    rtt_prev = np.repeat(rttp0.astype(np.float64), per)
    seg_i = np.repeat(seg0.astype(np.int64), per)
    rtt_now = np.repeat(rtt0.astype(np.float64), per)
    q_l = np.asarray(ladder.bitrates_kbps, dtype=np.float64) / 1000.0
    top = q_l * 1000.0
    seg, cap = ladder.segment_duration_s, ladder.buffer_cap_s
    ncol = sizes.shape[1]
    total = np.zeros(b * per)
    for h in range(cfg.horizon):
        if REAL_TIME_PLAYBACK:
            wait = np.where(playing, np.maximum(0.0, buf + seg - cap), 0.0)
            t = t + wait
            buf = buf - wait
        if h > 0:
            rtt_prev, rtt_now = rtt_now, ch.rtt_at(kidx, t)
            if cont_net is not None:
                x = net_inputs(features_batch(hist, rtt_now, rtt_prev), buf, playing, last, seg_i + h,
                               sizes, n_r, nominal)
                with torch.no_grad():
                    rung = cont_net(torch.as_tensor(x)).amax(dim=2).argmax(dim=1).numpy()
            else:
                recent = hist[:, -4:]
                recent = np.where(np.isnan(recent), hist[:, -1:], recent)
                est = recent.shape[1] / np.sum(1.0 / np.maximum(recent, 1.0), axis=1)
                rung = np.clip(np.searchsorted(top, alpha * est, side="right") - 1, 0, n_r - 1)
                sz_all = sizes[:, (seg_i + h) % ncol].T                   # (lanes, n_r)
                room = np.maximum(buf - cfg.buf_floor_s, 0.0) + seg * 0.5
                fits = sz_all / np.maximum(est, 1.0)[:, None] <= room[:, None]
                fits[:, 0] = True
                best_fit = n_r - 1 - np.argmax(fits[:, ::-1], axis=1)
                rung = np.where(playing, np.minimum(rung, best_fit), rung)
        else:
            rung = first
        size = sizes[rung, (seg_i + h) % ncol]
        dl = ch.download(kidx, t, size, rtt_now / 1000.0)
        t = t + dl
        q = q_l[rung]
        reb = np.where(playing, np.maximum(0.0, dl - buf), dl)
        buf = np.where(playing, np.minimum(cap, np.maximum(0.0, buf - dl) + seg), np.minimum(cap, buf + seg))
        playing = playing | (buf >= ladder.startup_buffer_s)
        smooth = np.where(seg_i + h > 0, np.abs(q - q_l[last]), 0.0)
        total += q - cfg.mu * reb - smooth
        hist = np.concatenate([hist[:, 1:], (size / np.maximum(dl, 1e-6))[:, None]], axis=1)
        last = rung
    total += cfg.terminal_w * buf
    return total.reshape(b, n_r, n_c)


def net_inputs(feats: NDArray[Any], buf: NDArray[Any], playing: NDArray[Any], last: NDArray[Any],
               seg: NDArray[Any], sizes: NDArray[Any], n_rungs: int, nominal: NDArray[Any]) -> NDArray[Any]:
    """Network input rows: causal features, buffer, playing, last rung one-hot, next 4 size ratios."""
    n = feats.shape[0]
    ncol = sizes.shape[1]
    ratios = np.stack([(sizes[:, (seg + h) % ncol] / nominal[:, None]).mean(axis=0) for h in range(4)], axis=1)
    onehot = np.zeros((n, n_rungs), dtype=np.float32)
    onehot[np.arange(n), last] = 1.0
    return np.asarray(np.concatenate([feats, (buf / 15.0)[:, None], playing[:, None].astype(np.float32), onehot,
                           ratios - 1.0], axis=1), dtype=np.float32)


class QNet(nn.Module):
    """MLP: causal inputs -> predicted value per (first rung, continuation rule)."""

    def __init__(self, n_in: int, n_rungs: int, n_rules: int, hidden: int = 256) -> None:
        super().__init__()
        self.n_rungs, self.n_rules = n_rungs, n_rules
        self.body = nn.Sequential(nn.Linear(n_in, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU(),
                                  nn.Linear(hidden, hidden), nn.ReLU(), nn.Linear(hidden, n_rungs * n_rules))
        self.register_buffer("x_mu", torch.zeros(n_in))
        self.register_buffer("x_sd", torch.ones(n_in))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Predicted values, (B, n_rungs, n_rules), in units of value_scale."""
        out: torch.Tensor = self.body((x - self.x_mu) / self.x_sd)
        return out.view(-1, self.n_rungs, self.n_rules)


def collect_points(traces: list[Trace], ladder: LadderConfig, cfg: QPlanConfig, seed: int) -> dict[str, NDArray[Any]]:
    """Decision points of TRAINING traces x randomised player states, with each point's true future."""
    from abr.cli import BOLA_TARGET_S
    from abr.eval.simulator import PlayerState, _index, build_state, n_segments_for, player_step
    from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
    from abr.policy.lcb import ConformalLCB

    rng = np.random.default_rng(seed)
    beh: dict[str, Any] = {"robustmpc": RobustMPCPolicy(ladder, horizon=5, mu=16.0),
           "bola": BOLAPolicy(ladder, buffer_target_s=BOLA_TARGET_S), "ewma": EWMAPolicy(ladder)}
    keys = ("fut", "rfut", "buf", "play", "last", "hist", "seg", "rtt", "rttp")
    pts: dict[str, list[Any]] = {k: [] for k in keys}
    for tr in traces:
        bw = np.asarray([s.bandwidth_kbps for s in tr.samples], dtype=np.float32)
        rt = np.asarray([s.rtt_ms for s in tr.samples], dtype=np.float32)
        n = len(bw)
        for bname in cfg.behaviours:
            pol = beh[bname]
            pol.reset()
            ps = PlayerState(lcb=ConformalLCB(0.2))
            rtts: list[float] = []
            for si in range(n_segments_for(tr, ladder)):
                sample = tr.samples[_index(tr, ps.t_s)]
                rtts.append(sample.rtt_ms)
                if ps.tp_history:
                    i0 = int(ps.t_s)
                    idx = np.arange(i0, i0 + FUTURE_S)
                    idx = idx % n if REAL_TIME_PLAYBACK else np.minimum(idx, n - 1)
                    h8 = list(ps.tp_history[-8:])
                    h8 = [float("nan")] * (8 - len(h8)) + h8
                    states = [(ps.buffer_s, ps.playing, ps.last_rung)]
                    for _ in range(cfg.states_per_point):
                        states.append((float(rng.uniform(0.0, ladder.buffer_cap_s)), True,
                                       int(rng.integers(ladder.n_rungs))))
                    for b0, p0, l0 in states:
                        for k, v in (("fut", bw[idx]), ("rfut", rt[idx]), ("buf", b0), ("play", p0),
                                     ("last", l0), ("hist", h8), ("seg", si), ("rtt", rtts[-1]),
                                     ("rttp", rtts[-2] if len(rtts) >= 2 else rtts[-1])):
                            pts[k].append(v)
                rung = pol.decide(build_state(ps, sample, 10, None))
                player_step(ps, tr, ladder, max(0, min(ladder.n_rungs - 1, rung)))
    out = {k: np.asarray(v) for k, v in pts.items()}
    out["fut"] = out["fut"].astype(np.float32)
    out["rfut"] = out["rfut"].astype(np.float32)
    return out


def label(points: dict[str, NDArray[Any]], ladder: LadderConfig, cfg: QPlanConfig,
          cont_net: QNet | None = None, chunk: int = 4096) -> tuple[NDArray[Any], NDArray[Any]]:
    """(network inputs, rollout-value targets) for collected points; continuation rules or ``cont_net``."""
    sizes = size_table(ladder)
    nominal = np.asarray(ladder.bitrates_kbps, dtype=np.float64) * ladder.segment_duration_s
    x_in = net_inputs(features_batch(points["hist"], points["rtt"], points["rttp"]), points["buf"],
                   points["play"], points["last"], points["seg"], sizes, ladder.n_rungs, nominal)
    ys = []
    for i in range(0, len(x_in), chunk):
        sl = slice(i, i + chunk)
        ch = _Channel(points["fut"][sl].astype(np.float64), points["rfut"][sl].astype(np.float64))
        ys.append(batched_values(ch, points["buf"][sl], points["play"][sl], points["last"][sl],
                                 points["hist"][sl], points["seg"][sl], points["rtt"][sl], points["rttp"][sl],
                                 ladder, sizes, cfg, cont_net).astype(np.float32))
    return x_in, np.concatenate(ys)


def train_qnet(x_in: NDArray[Any], y_val: NDArray[Any], cfg: QPlanConfig, n_rungs: int, seed: int = 0,
               log: bool = True) -> QNet:  # y_val: (n, n_rungs, n_rules)
    """Least-squares fit of the conditional value (a held-out 5% of points reports the fit)."""
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    n = x_in.shape[0]
    perm = rng.permutation(n)
    n_val = max(1, n // 20)
    va, tr = perm[:n_val], perm[n_val:]
    net = QNet(x_in.shape[1], n_rungs, y_val.shape[2], cfg.hidden)
    net.x_mu.copy_(torch.as_tensor(x_in[tr].mean(axis=0)))
    net.x_sd.copy_(torch.as_tensor(x_in[tr].std(axis=0) + 1e-3))
    xt, yt = torch.as_tensor(x_in), torch.as_tensor(y_val / cfg.value_scale)
    opt = torch.optim.Adam(net.parameters(), lr=cfg.lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=cfg.epochs)
    for ep in range(cfg.epochs):
        net.train()
        order = torch.as_tensor(rng.permutation(tr))
        for i in range(0, len(order), cfg.batch):
            bi = order[i:i + cfg.batch]
            loss = nn.functional.mse_loss(net(xt[bi]), yt[bi])
            opt.zero_grad()
            loss.backward()  # type: ignore[no-untyped-call]  # torch stubs mark Tensor.backward untyped
            opt.step()
        sched.step()
        if log and (ep % 5 == 4 or ep == cfg.epochs - 1):
            net.eval()
            with torch.no_grad():
                vl = float(nn.functional.mse_loss(net(xt[va]), yt[va]))
            print(f"[qplan] epoch {ep + 1}/{cfg.epochs} train {float(loss):.4f} heldout {vl:.4f}", flush=True)
    return net.eval()


class QPlanPolicy:
    """Play the rung whose best continuation has the highest learned expected value."""

    def __init__(self, net: QNet, ladder: LadderConfig, name: str = "qplan_ml") -> None:
        self._net = net.eval()
        self._lad = ladder
        self._name = name
        self._sizes = size_table(ladder)
        self._nominal = np.asarray(ladder.bitrates_kbps, dtype=np.float64) * ladder.segment_duration_s
        self.reset()

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """Clear per-session state."""
        self._seg = 0
        self._rtts: list[float] = []

    def values(self, state: State) -> NDArray[Any] | None:
        """Predicted (rung, rule) values for the current state, or None before any goodput."""
        hist = [x for x in state.throughput_history_kbps if x > 0]
        if not hist:
            return None
        feats, _ = causal_features(hist, self._rtts, True)
        x = net_inputs(feats[None, :], np.asarray([state.buffer_s]), np.asarray([state.playing]),
                       np.asarray([state.last_rung]), np.asarray([self._seg - 1]), self._sizes,
                       self._lad.n_rungs, self._nominal)
        with torch.no_grad():
            return np.asarray(self._net(torch.as_tensor(x))[0].numpy())

    def decide(self, state: State) -> int:
        """Play the rung with the best predicted value (the lowest rung before any goodput)."""
        self._rtts.append(state.rtt_ms)
        self._seg += 1
        v = self.values(state)
        if v is None:
            return 0
        return int(np.argmax(v.max(axis=1)))


def save_qnet(path: str, net: QNet, cfg: QPlanConfig, meta: dict[str, Any]) -> None:
    """Persist a self-describing Q-plan checkpoint."""
    torch.save({"state_dict": net.state_dict(), "n_in": net.body[0].in_features, "n_rungs": net.n_rungs,
                "n_rules": net.n_rules, "cfg": cfg.__dict__, "meta": meta}, path)


def load_qnet(path: str) -> tuple[QNet, dict[str, Any]]:
    """Load a checkpoint written by save_qnet."""
    ck = torch.load(path, map_location="cpu", weights_only=False)
    c = ck["cfg"]
    net = QNet(int(ck["n_in"]), int(ck["n_rungs"]), int(ck.get("n_rules", len(c["alphas"]))), int(c["hidden"]))
    net.load_state_dict(ck["state_dict"])
    return net.eval(), ck
