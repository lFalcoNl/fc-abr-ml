"""
precursor_lcb.py -- a calibrated, PRECURSOR-AWARE lower-confidence bound on
near-future channel throughput, to feed the FC-ABR buffer-reachability
certificate.

The PoC's LCB was the trailing delta-quantile of throughput history alone
(Pensieve's information tier). It lags fades (stalls) and recoveries (wastes
bitrate); coverage capped at ~0.80. This module replaces it with a quantile
predictor conditioned on the CROSS-LAYER precursor telemetry the trace carries
and a real telemetry-tier controller measures -- RTT/queue-delay, loss,
cross-traffic, plus throughput velocity/acceleration -- and conformalizes it
(CQR, Romano-Patterson-Candes 2019) for distribution-free coverage >= 1-delta.

Two feature tiers (for the ablation that isolates the information gain):
    * "thr"       throughput history only  (Pensieve tier; strengthened PoC LCB)
    * "precursor" throughput + RTT/queue/loss/cross/jitter (OUR telemetry tier)

Target (causal): the delta-lower-quantile of the MINIMUM effective channel
goodput over the next H chunks -- the quantity the certificate needs a lower
bound on. Features use only measurements available at decision time.

All fitting/calibration happens on TRAINING seeds only (see train_precursor_lcb).
"""

from __future__ import annotations

import json
import os

import numpy as np
import torch
import torch.nn as nn

BPS_PER_MBPS = 1e6


# --------------------------------------------------------------------------- #
# 1. Causal feature extraction from measured telemetry history
# --------------------------------------------------------------------------- #

def _slope(y: np.ndarray) -> float:
    """Least-squares slope of y vs 0..len-1 (per-step), 0 if <2 pts."""
    m = len(y)
    if m < 2:
        return 0.0
    x = np.arange(m, dtype=np.float64)
    x -= x.mean()
    denom = float((x * x).sum())
    if denom <= 0:
        return 0.0
    return float((x * (y - y.mean())).sum() / denom)


def build_features(hist: list, use_precursor: bool) -> np.ndarray | None:
    """Feature vector from a list of per-chunk telemetry dicts (oldest..newest).

    Every feature is a function of PAST measurements only (causal). Returns None
    on cold start (need >= 2 chunks of history). Units are chosen for MLP
    stability: throughput in Mb/s, delays in units of 100 ms, loss/cross as
    fractions.
    """
    if hist is None or len(hist) < 2:
        return None

    g = np.array([h["g_bps"] for h in hist], dtype=np.float64) / BPS_PER_MBPS  # Mb/s

    # --- throughput-tier features (Pensieve information tier) ---------------- #
    feats = [
        g[-1],                       # last goodput
        float(g.mean()),             # window mean
        float(g.min()),              # window min (the naive-LCB flavour)
        float(g.max()),
        float(g.std()),
        g[-1] - g[-2],               # velocity (first difference)
        (g[-1] - g[-2]) - (g[-2] - g[-3]) if len(g) >= 3 else 0.0,  # acceleration
        _slope(g[-min(len(g), 6):]),  # short-window trend slope
        g[-1] - float(g.mean()),     # deviation of last from mean
    ]

    if not use_precursor:
        return np.asarray(feats, dtype=np.float64)

    # --- cross-layer precursor tier (OUR telemetry advantage) --------------- #
    rtt = np.array([h["rtt_ms"] for h in hist], dtype=np.float64) / 100.0
    q = np.array([h["queue_ms"] for h in hist], dtype=np.float64) / 100.0
    loss = np.array([h["loss_frac"] for h in hist], dtype=np.float64)
    cross = np.array([h["cross_frac"] for h in hist], dtype=np.float64)
    jit = np.array([h["jitter_ms"] for h in hist], dtype=np.float64) / 100.0

    feats += [
        rtt[-1], float(rtt.mean()), rtt[-1] - rtt[-2], _slope(rtt[-min(len(rtt), 6):]),
        q[-1], float(q.mean()), q[-1] - q[-2], _slope(q[-min(len(q), 6):]),
        loss[-1], float(loss.mean()), loss[-1] - loss[-2],
        cross[-1], float(cross.mean()), cross[-1] - cross[-2],
        jit[-1], float(jit.mean()), jit[-1] - jit[-2],
    ]
    return np.asarray(feats, dtype=np.float64)


def feature_names(use_precursor: bool) -> list:
    base = ["g_last", "g_mean", "g_min", "g_max", "g_std", "g_vel", "g_acc",
            "g_slope", "g_dev"]
    if not use_precursor:
        return base
    return base + [
        "rtt_last", "rtt_mean", "rtt_vel", "rtt_slope",
        "q_last", "q_mean", "q_vel", "q_slope",
        "loss_last", "loss_mean", "loss_vel",
        "cross_last", "cross_mean", "cross_vel",
        "jit_last", "jit_mean", "jit_vel",
    ]


# --------------------------------------------------------------------------- #
# 2. Quantile MLP + pinball loss
# --------------------------------------------------------------------------- #

class QuantileMLP(nn.Module):
    def __init__(self, in_dim: int, hidden=(64, 64)):
        super().__init__()
        layers = []
        d = in_dim
        for h in hidden:
            layers += [nn.Linear(d, h), nn.ReLU()]
            d = h
        layers += [nn.Linear(d, 1)]
        self.net = nn.Sequential(*layers)

    def forward(self, x):
        return self.net(x).squeeze(-1)


def pinball_loss(pred, target, alpha: float):
    e = target - pred
    return torch.mean(torch.maximum(alpha * e, (alpha - 1.0) * e))


def fit_quantile_mlp(X: np.ndarray, y: np.ndarray, alpha: float,
                     hidden=(64, 64), epochs: int = 400, lr: float = 3e-3,
                     weight_decay: float = 1e-4, batch: int = 256,
                     seed: int = 0, verbose: bool = False):
    """Fit an MLP to the alpha-quantile of y (Mb/s). Returns (model, scaler)."""
    torch.manual_seed(seed)
    np.random.seed(seed)
    mu = X.mean(0)
    sd = X.std(0)
    sd[sd < 1e-8] = 1.0
    Xs = (X - mu) / sd
    Xt = torch.tensor(Xs, dtype=torch.float32)
    yt = torch.tensor(y, dtype=torch.float32)

    model = QuantileMLP(X.shape[1], hidden)
    opt = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    n = X.shape[0]
    idx = np.arange(n)
    for ep in range(epochs):
        np.random.shuffle(idx)
        model.train()
        tot = 0.0
        for s in range(0, n, batch):
            b = idx[s:s + batch]
            opt.zero_grad()
            pred = model(Xt[b])
            loss = pinball_loss(pred, yt[b], alpha)
            loss.backward()
            opt.step()
            tot += float(loss) * len(b)
        if verbose and (ep % 100 == 0 or ep == epochs - 1):
            print(f"    epoch {ep:4d}  pinball={tot / n:.4f}")
    model.eval()
    scaler = {"mu": mu, "sd": sd}
    return model, scaler


def predict_mlp(model, scaler, X: np.ndarray) -> np.ndarray:
    Xs = (X - scaler["mu"]) / scaler["sd"]
    with torch.no_grad():
        p = model(torch.tensor(Xs, dtype=torch.float32)).numpy()
    return p


# --------------------------------------------------------------------------- #
# 3. Conformalized quantile regression (one-sided lower bound)
# --------------------------------------------------------------------------- #

def cqr_lower_offset(model, scaler, Xcal: np.ndarray, ycal: np.ndarray,
                     delta: float) -> float:
    """One-sided CQR offset Q so that L(x)=q_hat(x)-Q has P(y>=L)>=1-delta.

    Conformity score s_i = q_hat(x_i) - y_i (positive when the prediction sits
    ABOVE the realised value, i.e. the LCB was violated). Q is the
    ceil((1-delta)(n+1))/n empirical quantile of the scores -> finite-sample
    distribution-free coverage under exchangeability (Romano et al. 2019).
    """
    q_hat = predict_mlp(model, scaler, Xcal)
    scores = q_hat - ycal
    n = len(scores)
    if n == 0:
        return 0.0
    level = min(1.0, np.ceil((1.0 - delta) * (n + 1)) / n)
    return float(np.quantile(scores, level, method="higher"))


# --------------------------------------------------------------------------- #
# 4. Online LCB used by the certificate policy
# --------------------------------------------------------------------------- #

class PrecursorLCB:
    """Online precursor-aware LCB. Mirrors certificate.ThroughputLCB's interface
    (observe/lcb) but predicts from cross-layer telemetry and conformalizes.

    lcb() returns a lower bound on effective channel goodput (bits/s). The
    certificate must add RTT explicitly (see precursor_certificate); rtt_ub()
    supplies a conservative recent RTT bound.
    """

    def __init__(self, model, scaler, cqr_offset: float, use_precursor: bool,
                 window: int = 8, floor_bps: float = 1e4,
                 rtt_window: int = 4, rtt_inflate: float = 1.0):
        self.model = model
        self.scaler = scaler
        self.q = float(cqr_offset)
        self.use_precursor = bool(use_precursor)
        self.window = int(window)
        self.floor_bps = float(floor_bps)
        self.rtt_window = int(rtt_window)
        self.rtt_inflate = float(rtt_inflate)
        self.reset()

    def reset(self):
        self.hist: list = []

    def observe(self, tel: dict):
        """Record the cross-layer telemetry of the chunk just downloaded."""
        self.hist.append(dict(tel))
        if len(self.hist) > self.window:
            self.hist.pop(0)

    def lcb(self) -> float | None:
        feats = build_features(self.hist, self.use_precursor)
        if feats is None:
            return None
        pred_mbps = float(predict_mlp(self.model, self.scaler, feats[None, :])[0])
        lb_mbps = pred_mbps - self.q          # conformalised lower bound
        return max(self.floor_bps, lb_mbps * BPS_PER_MBPS)

    def rtt_ub(self) -> float:
        """Conservative recent RTT bound (s) for the certificate download model."""
        if not self.hist:
            return 0.0
        recent = [h["rtt_ms"] for h in self.hist[-self.rtt_window:]]
        return (max(recent) * self.rtt_inflate) / 1000.0

    def point(self) -> float | None:
        if not self.hist:
            return None
        return float(np.mean([h["g_bps"] for h in self.hist]))


# --------------------------------------------------------------------------- #
# 5. Persistence
# --------------------------------------------------------------------------- #

def save_lcb(path: str, model, scaler, cqr_offset: float, cfg: dict):
    torch.save(model.state_dict(), path + ".pt")
    np.savez(path + ".scaler.npz", mu=scaler["mu"], sd=scaler["sd"])
    meta = {"cqr_offset": float(cqr_offset), **cfg}
    json.dump(meta, open(path + ".json", "w"), indent=2)


def load_lcb(path: str, window: int = 8) -> PrecursorLCB:
    meta = json.load(open(path + ".json"))
    use_prec = bool(meta["use_precursor"])
    in_dim = len(feature_names(use_prec))
    model = QuantileMLP(in_dim, tuple(meta.get("hidden", (64, 64))))
    model.load_state_dict(torch.load(path + ".pt", map_location="cpu"))
    model.eval()
    sc = np.load(path + ".scaler.npz")
    scaler = {"mu": sc["mu"], "sd": sc["sd"]}
    return PrecursorLCB(model, scaler, meta["cqr_offset"], use_prec,
                        window=window,
                        rtt_window=meta.get("rtt_window", 4),
                        rtt_inflate=meta.get("rtt_inflate", 1.0))
