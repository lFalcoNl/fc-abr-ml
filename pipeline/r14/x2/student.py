"""X2 student: a causal policy over the pick's own decision inputs, trained by cost-sensitive imitation of the clairvoyant search (DAgger data).

Features (all known to the decider at decision time; nothing of the future trace):
  forecaster features6 (28), the rq quantile table at 5 taus x 4 horizons (20), buffer, playing, k, last rung (one-hot 8), ABANDON_LOAD state (2),
  replacement state of the unplayed buffered segments (3), the three scenario paths' mean log rate over 2/6/20 s (9), RTT, the pick's combined values
  comb - max(comb) and per-scenario values J_s - max(comb) (8 + 24, /50, clipped at -10) and the pick's choice (one-hot 8).
Net: standardise -> 128 ReLU -> 128 ReLU -> 8 logits (numpy inference, float64).
Loss (per decision i, cost c_i = max Jt - Jt >= 0, s = median of positive costs of the training data):
  w_i * CE(z_i, argmax Jt)  +  E_{softmax z_i}[c_i] / s,      w_i = 1 + c_i[r_pick] / s
  decision weights: slow and normal strata each 0.5 of the total.
Deciders: 'a' argmax z; 'top3' argmax of the pick's comb over the student's 3 highest logits; 'prior' argmax(comb + s * log_softmax z).  Ties -> lower rung.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

N = 8
TAU_ROWS = (0, 3, 7, 11, 14)
H_COLS = (0, 3, 7, 11)


def features(rec: dict) -> np.ndarray:
    f6 = np.asarray(rec["f6"], float)
    tab = np.asarray(rec["tab"], float)[np.ix_(TAU_ROWS, H_COLS)].ravel()
    k, buf, last = int(rec["k"]), float(rec["buf"]), int(rec["last"])
    oh = np.zeros(N); oh[last] = 1.0
    ab = float(rec["ab"])
    lo = max(0, int((2.0 * k - buf) // 2.0)) if rec["playing"] else 0
    un = [x for x in rec["last_dl"][lo:k] if x >= 0]
    below = sum(1 for x in un if x < last)
    deficit = float(np.mean([last - x for x in un])) if un else 0.0
    mn = min(un) if un else last
    sc = np.asarray(rec["scen"], float)
    sf = np.array([[math.log(max(sc[s, :w].mean(), 1.0) / 1000.0) for w in (2, 6, 20)] for s in range(sc.shape[0])]).ravel()
    comb = np.asarray(rec["comb"], float)
    m = comb.max()
    cj = np.clip((comb - m) / 50.0, -10.0, 1.0)
    J = np.clip((np.asarray(rec["J"], float) - m) / 50.0, -10.0, 1.0).ravel()
    pk = np.zeros(N); pk[int(rec["r_pick"])] = 1.0
    st = np.array([buf / 12.0, float(rec["playing"]), k / 50.0, float(ab > 1e-9), min(ab, 10.0) / 10.0, below / 6.0, deficit / 7.0, mn / 7.0,
                   float(rec["rtt"]) / 100.0])
    return np.concatenate([f6, tab, st, oh, sf, cj, J, pk])


D = 28 + 20 + 9 + 8 + 9 + 8 + 24 + 8


class Net:
    def __init__(self, path: Path) -> None:
        z = np.load(path)
        self.mu, self.sd, self.s = z["mu"], z["sd"], float(z["s"])
        self.W = [z[f"W{i}"].astype(np.float64) for i in range(3)]
        self.b = [z[f"b{i}"].astype(np.float64) for i in range(3)]

    def logits(self, X: np.ndarray) -> np.ndarray:
        h = (np.atleast_2d(X) - self.mu) / self.sd
        for i in range(3):
            h = h @ self.W[i].T + self.b[i]
            if i < 2:
                h = np.maximum(h, 0.0)
        return h


def log_softmax(z: np.ndarray) -> np.ndarray:
    m = z.max(axis=-1, keepdims=True)
    return z - m - np.log(np.exp(z - m).sum(axis=-1, keepdims=True))


def first_max(v: np.ndarray) -> int:
    m = float(np.max(v))
    return int(np.flatnonzero(v >= m - 1e-12)[0])


def act(mode: str, z: np.ndarray, comb: np.ndarray, s: float) -> int:
    if mode == "a":
        return first_max(z)
    if mode == "top3":
        allow = np.argsort(-z, kind="stable")[:3]
        v = np.full(N, -np.inf); v[allow] = comb[allow]
        return first_max(v)
    if mode == "prior":
        return first_max(comb + s * log_softmax(z))
    raise ValueError(mode)


class Decider:
    """Callable used by harness.Probe: (rec, probe) -> rung.  Several models: mean logits (the SEL decider = both fold models of the final round)."""

    def __init__(self, paths: list[Path], mode: str) -> None:
        self.nets = [Net(p) for p in paths]
        self.mode = mode
        self.s = float(np.mean([n.s for n in self.nets]))

    def __call__(self, rec: dict, probe: Any = None) -> int:
        x = features(rec)
        z = np.mean([n.logits(x)[0] for n in self.nets], axis=0)
        rec["z"] = z
        return act(self.mode, z, np.asarray(rec["comb"], float), self.s)


# ---------------------------------------------------------------------------------------------------------------------------------------------
def train(X: np.ndarray, Jt: np.ndarray, r_pick: np.ndarray, slow: np.ndarray, out: Path, seed: int = 0, epochs: int = 30) -> dict:
    import torch
    torch.manual_seed(seed)
    np.random.seed(seed)
    c = (Jt.max(axis=1, keepdims=True) - Jt).astype(np.float64)
    pos = c[c > 1e-9]
    s = float(np.median(pos)) if len(pos) else 1.0
    y = np.array([first_max(j) for j in Jt])
    w = 1.0 + c[np.arange(len(c)), r_pick] / s
    sw = np.where(slow, 0.5 / max(slow.sum(), 1), 0.5 / max((~slow).sum(), 1)) * len(slow)
    mu = X.mean(axis=0); sd = X.std(axis=0) + 1e-6
    Xt = torch.tensor((X - mu) / sd, dtype=torch.float32)
    ct = torch.tensor(c / s, dtype=torch.float32)
    yt = torch.tensor(y, dtype=torch.long)
    wt = torch.tensor(w * sw, dtype=torch.float32)
    swt = torch.tensor(sw, dtype=torch.float32)
    net = torch.nn.Sequential(torch.nn.Linear(X.shape[1], 128), torch.nn.ReLU(), torch.nn.Linear(128, 128), torch.nn.ReLU(), torch.nn.Linear(128, N))
    opt = torch.optim.Adam(net.parameters(), lr=1e-3, weight_decay=1e-4)
    n = len(y)
    g = torch.Generator().manual_seed(seed)
    for ep in range(epochs):
        perm = torch.randperm(n, generator=g)
        tot = 0.0
        for i in range(0, n, 512):
            b = perm[i:i + 512]
            z = net(Xt[b])
            ls = torch.log_softmax(z, dim=1)
            ce = -(ls[torch.arange(len(b)), yt[b]])
            ec = (ls.exp() * ct[b]).sum(dim=1)
            loss = ((wt[b] * ce) + swt[b] * ec).mean()
            opt.zero_grad(); loss.backward(); opt.step()
            tot += float(loss) * len(b)
    lin = [m for m in net if isinstance(m, torch.nn.Linear)]
    arrs = {"mu": mu, "sd": sd, "s": np.array(s)}
    for i, m in enumerate(lin):
        arrs[f"W{i}"] = m.weight.detach().numpy().astype(np.float32)
        arrs[f"b{i}"] = m.bias.detach().numpy().astype(np.float32)
    out.parent.mkdir(parents=True, exist_ok=True)
    np.savez(out, **arrs)
    return {"n": n, "s": s, "final_loss": tot / n}
