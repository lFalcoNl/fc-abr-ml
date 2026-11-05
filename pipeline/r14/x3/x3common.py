"""X3 forecaster training-variant sweep: shared paths, data, variant definitions and the variant forecaster (train + serve).

Data rules (LEDGER_X3.md): training rows = W3's clean pool f100 banks rebuilt by x3bank.py (default) or, for G14, W3's V1 ladder14 banks filtered to
clean-pool recordings. No SEL/CONF/protected recording is ever a training row.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
W3 = ROOT / "pipeline" / "r14" / "w3"
BANK = Path(os.environ.get("X3_BANK", "/home/user/bank/pipeline/r14/w3/retrain/out/V1/bank"))
DATA = Path(os.environ.get("X3_DATA", "/home/user/data"))
OUT = Path(os.environ.get("X3_OUT", "/home/user/x3out"))
TAUS = np.array([0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99])
GRID = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], dtype=float)
N_PAST = 8
# recipe of rc8_g8c / V1 (pipeline/p8_cycles/g8c.json): hidden 256, 16 epochs, bank_max 4M, Adam 1e-3 cosine, batch 1024, val 10% of windows
RECIPE = {"hidden": 256, "epochs": 16, "bank_max": 4_000_000, "lr": 1e-3, "batch": 1024, "val_frac": 0.1}

# ---------------------------------------------------------------------------------------------------- variants (pre-registered, LEDGER_X3.md)
VARIANTS: dict[str, dict[str, Any]] = {
    "B0": {"desc": "control: V1 recipe retrained on the X3 training rows"},
    "A1": {"desc": "slow oversampling: rows whose own level (causal feature) is in the bottom 10% of training levels weighted x3", "w_lvl_q": [0.10, 3.0]},
    "A2": {"desc": "slow loss weighting: weight = (density of log level)^-0.5, normalised, clipped [0.5, 4]", "w_lvl_inv": 0.5},
    "Bq1": {"desc": "pinball weight x2 on taus <= 0.1", "tau_w": [[0.1, 2.0]]},
    "Bq2": {"desc": "pinball weight x4 on taus <= 0.2", "tau_w": [[0.2, 4.0]]},
    "C4": {"desc": "history 4 (older per-segment inputs zeroed, length feature capped at 4)", "hist": 4},
    "C2": {"desc": "history 2", "hist": 2},
    "D128": {"desc": "capacity half: hidden 128", "hidden": 128},
    "D512": {"desc": "capacity double: hidden 512", "hidden": 512},
    "E1": {"desc": "extra causal inputs derived from the logged per-segment history: std / min / max / slope of the last-8 log goodput ratios, "
                   "std of the last-8 log download times", "extra": 1},
    "F1": {"desc": "per-horizon training: 12 independent MLPs (hidden 64 each, ~same total parameters), one per horizon column", "per_h": 64},
    "G8C": {"desc": "TEST ONLY (not a sweep variant): the pick's g8c nets loaded into the X3 serving path; must reproduce the pick bit for bit"},
    "N6A1": {"desc": "N6: A1 on R15-0's exact training rows (x3r15.py sub)", "w_lvl_q": [0.10, 3.0], "r15": 1},
    "N6A2": {"desc": "N6: A2 on R15-0's exact training rows (x3r15.py sub)", "w_lvl_inv": 0.5, "r15": 1},
    "G14": {"desc": "deployed-ladder banks: W3 V1 (retrain14, ladder14) forecaster banks r1+dag filtered to clean-pool recordings", "banks": "v1"},
}


def vhash(v: str) -> str:
    return hashlib.sha256(json.dumps(VARIANTS[v], sort_keys=True).encode()).hexdigest()[:12]


# ---------------------------------------------------------------------------------------------------- recordings / held-out
def train6_names() -> np.ndarray:
    return np.load(DATA / "windows6_train6.npz")["names"]


def rec_of(name: str) -> str:
    return str(name).split("#")[0]


def slow_window(c: np.ndarray) -> bool:
    """W4b window stratum (first 100 s) -- used for REPORTING strata only, never as a training input or weight."""
    c = np.asarray(c[:100], float)
    return bool(np.convolve(c, np.ones(8) / 8, "valid").min() < 1500 or np.median(c) < 6000)


def pool_positions() -> list[int]:
    return json.loads((Path(os.environ.get("X3_LC", "/home/user/x3lc")) / "subsets.json").read_text())["subsets"]["f100"]["positions"]


def heldout_positions() -> list[int]:
    p = list(range(20000, 20500))
    f = OUT / "bank_hslow" / "positions.json"
    if f.exists():
        p += json.loads(f.read_text())
    return p


def excluded_recordings() -> set[str]:
    names = train6_names()
    ex = {rec_of(names[p]) for p in heldout_positions()}
    for lst in ("sel", "conf"):
        ex |= {rec_of(w["name"]) for w in json.loads((W3 / "cand15" / "lists" / f"{lst}.json").read_text())["windows"]}
    return ex


# ---------------------------------------------------------------------------------------------------- features
def transform(x: np.ndarray, v: dict[str, Any]) -> np.ndarray:
    """(n, 28) features6+context -> the variant's input.  Layout: lr[0:8] (oldest first), ls[8:16], log lvl, spread, rtt, rtt_min, hist_len/8, ctx[21:28]."""
    x = np.array(x, dtype=np.float32, copy=True, ndmin=2)
    h = v.get("hist")
    if h:
        x[:, 0:N_PAST - h] = 0.0
        x[:, N_PAST:2 * N_PAST - h] = 0.0
        x[:, 20] = np.minimum(x[:, 20], h / N_PAST)
    if v.get("extra"):
        n = np.maximum(np.round(x[:, 20] * N_PAST).astype(int), 0)            # valid history entries (newest last)
        m = (np.arange(N_PAST)[None, :] >= N_PAST - n[:, None])
        lr, ls = x[:, 0:N_PAST], x[:, N_PAST:2 * N_PAST]
        ldt = ls - lr                                                          # log download time up to a per-decision constant (size / goodput)
        cnt = np.maximum(m.sum(1), 1)

        def mstd(a):
            mu = (a * m).sum(1) / cnt
            return np.sqrt((((a - mu[:, None]) ** 2) * m).sum(1) / cnt)
        mn = np.where(m, lr, np.inf).min(1)
        mx = np.where(m, lr, -np.inf).max(1)
        t = np.arange(N_PAST, dtype=np.float32)[None, :]
        tm = (t * m).sum(1) / cnt
        lm = (lr * m).sum(1) / cnt
        slope = (((t - tm[:, None]) * (lr - lm[:, None])) * m).sum(1) / np.maximum((((t - tm[:, None]) ** 2) * m).sum(1), 1e-6)
        ok = n > 0
        ex = np.stack([mstd(lr), np.where(ok, mn, 0), np.where(ok, mx, 0), np.where(n > 1, slope, 0), mstd(ldt)], 1).astype(np.float32)
        x = np.concatenate([x, ex], 1)
    return x


# ---------------------------------------------------------------------------------------------------- nets
def make_net(d_in: int, v: dict[str, Any], mu: np.ndarray, sd: np.ndarray):
    import torch
    from torch import nn
    nq, nh = len(TAUS), len(GRID)

    class Joint(nn.Module):
        def __init__(self, hidden: int) -> None:
            super().__init__()
            self.register_buffer("mu", torch.as_tensor(mu, dtype=torch.float32))
            self.register_buffer("sd", torch.as_tensor(sd, dtype=torch.float32))
            self.body = nn.Sequential(nn.Linear(d_in, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU(), nn.Linear(hidden, nq * nh))

        def forward(self, x):
            return self.body((x - self.mu) / self.sd).view(-1, nq, nh)

    class PerH(nn.Module):
        """nh independent 2-hidden-layer MLPs (batched), each predicting the nq quantiles of its own horizon."""

        def __init__(self, hidden: int) -> None:
            super().__init__()
            self.register_buffer("mu", torch.as_tensor(mu, dtype=torch.float32))
            self.register_buffer("sd", torch.as_tensor(sd, dtype=torch.float32))
            g = torch.Generator().manual_seed(0)

            def p(*s, fan):
                return nn.Parameter((torch.rand(*s, generator=g) * 2 - 1) / fan ** 0.5)
            self.w1, self.b1 = p(nh, d_in, hidden, fan=d_in), p(nh, 1, hidden, fan=d_in)
            self.w2, self.b2 = p(nh, hidden, hidden, fan=hidden), p(nh, 1, hidden, fan=hidden)
            self.w3, self.b3 = p(nh, hidden, nq, fan=hidden), p(nh, 1, nq, fan=hidden)

        def forward(self, x):
            z = ((x - self.mu) / self.sd).unsqueeze(0).expand(nh, -1, -1)
            z = torch.relu(torch.baddbmm(self.b1, z, self.w1))
            z = torch.relu(torch.baddbmm(self.b2, z, self.w2))
            z = torch.baddbmm(self.b3, z, self.w3)                            # (nh, n, nq)
            return z.permute(1, 2, 0)

    return PerH(v["per_h"]) if v.get("per_h") else Joint(v.get("hidden", RECIPE["hidden"]))


def model_path(v: str, seed: int) -> Path:
    return OUT / "models" / v / f"fc_s{seed}.pt"


def load_forecaster(v: str, seed: int):
    """-> callable feats(28,) -> (15, 12) table (unsorted, like capacity6.as_forecaster)."""
    import torch
    d = torch.load(model_path(v, seed), map_location="cpu", weights_only=False)
    vd = VARIANTS[v]
    net = make_net(d["d_in"], vd, np.zeros(d["d_in"]), np.ones(d["d_in"]))
    net.load_state_dict(d["state"])
    net.eval()
    torch.set_num_threads(1)

    def f(feats):
        with torch.no_grad():
            return net(torch.as_tensor(transform(np.asarray(feats, np.float32)[None, :], vd)))[0].numpy()
    f.net = net
    return f


def log_mean_capacity(fut: np.ndarray) -> np.ndarray:
    cum = np.cumsum(np.maximum(fut.astype(np.float32), 1e-3), axis=1)
    idx = GRID.astype(np.int64) - 1
    return np.log(cum[:, idx] / GRID).astype(np.float32)
