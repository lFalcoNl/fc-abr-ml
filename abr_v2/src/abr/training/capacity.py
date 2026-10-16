"""The learned capacity forecaster of the risk-controlled ABR (policy/riskctl.py).

A small MLP from the causal decision features (lookahead.causal_features, with the RTT precursor) to
quantiles of log mean relative capacity over the next 1..32 seconds, trained with the pinball loss on the
situations of a TRAINING world bank (lookahead.build_bank). Situations are split into train and validation
by contiguous blocks, so neighbouring decisions of one trace do not straddle the split.
"""

from __future__ import annotations

from typing import Any

import numpy as np
import torch
from numpy.typing import NDArray
from torch import nn

from abr.policy.riskctl import CUM_GRID_S, TAUS, capacity_targets


class QuantileCapacityNet(nn.Module):
    """features -> (len(TAUS) * len(CUM_GRID_S)) quantiles of log relative mean capacity."""

    def __init__(self, d_in: int, hidden: int = 128, mu: NDArray[Any] | None = None,
                 sd: NDArray[Any] | None = None) -> None:
        super().__init__()
        self.d_in = d_in
        self.hidden = hidden
        self.register_buffer("mu", torch.as_tensor(mu if mu is not None else np.zeros(d_in), dtype=torch.float32))
        self.register_buffer("sd", torch.as_tensor(sd if sd is not None else np.ones(d_in), dtype=torch.float32))
        self.body = nn.Sequential(nn.Linear(d_in, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU(),
                                  nn.Linear(hidden, len(TAUS) * len(CUM_GRID_S)))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Quantile table, flattened tau-major."""
        out: torch.Tensor = self.body((x - self.mu) / self.sd)
        return out


def pinball(pred: torch.Tensor, y: torch.Tensor, w: torch.Tensor | None = None) -> torch.Tensor:
    """Mean pinball loss; pred (n, tau*s), y (n, s). w (tau, s): optional cell weights with mean 1."""
    taus = torch.as_tensor(TAUS, dtype=torch.float32)[None, :, None]
    p = pred.view(-1, len(TAUS), len(CUM_GRID_S))
    e = y[:, None, :] - p
    loss = torch.maximum(taus * e, (taus - 1) * e)
    if w is not None:
        loss = loss * w[None, :, :]
    return torch.mean(loss)


def cell_weights(tau_w: NDArray[Any] | None, s_w: NDArray[Any] | None) -> torch.Tensor | None:
    """Outer product of per-quantile and per-horizon weights, normalised to mean 1 (None: unweighted)."""
    if tau_w is None and s_w is None:
        return None
    a = np.ones(len(TAUS)) if tau_w is None else np.asarray(tau_w, dtype=np.float64)
    b = np.ones(len(CUM_GRID_S)) if s_w is None else np.asarray(s_w, dtype=np.float64)
    w = np.outer(a, b)
    return torch.as_tensor(w / w.mean(), dtype=torch.float32)


def train_capacity(x: NDArray[Any], fut: NDArray[Any], epochs: int = 12, seed: int = 0, block: int = 2000,
                   val_frac: float = 0.1, log: Any = print,
                   hidden: int = 128, tau_w: NDArray[Any] | None = None,
                   s_w: NDArray[Any] | None = None, groups: NDArray[Any] | None = None
                   ) -> tuple[QuantileCapacityNet, dict[str, Any]]:
    """Fit the forecaster; returns the net at its best validation loss and a summary.

    ``groups`` (one id per situation, e.g. the trace window): validation holds out whole groups, so no
    capacity future appears on both sides through different behaviour policies (audit 2026-10-16, P1.2).
    Without it, contiguous blocks of ``block`` situations are held out (the legacy split).
    """
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    y = capacity_targets(fut)
    n = len(x)
    blocks = np.arange(n) // block if groups is None else np.unique(np.asarray(groups), return_inverse=True)[1]
    vb = rng.choice(blocks.max() + 1, size=max(1, int((blocks.max() + 1) * val_frac)), replace=False)
    is_val = np.isin(blocks, vb)
    xt, yt = torch.as_tensor(x[~is_val]), torch.as_tensor(y[~is_val])
    xv, yv = torch.as_tensor(x[is_val]), torch.as_tensor(y[is_val])
    net = QuantileCapacityNet(x.shape[1], hidden=hidden, mu=x[~is_val].mean(0), sd=x[~is_val].std(0) + 1e-3)
    opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
    best, best_state, hist = float("inf"), None, []
    cw = cell_weights(tau_w, s_w)
    for ep in range(epochs):
        net.train()
        perm = torch.randperm(len(xt))
        for i in range(0, len(xt), 1024):
            bi = perm[i:i + 1024]
            loss = pinball(net(xt[bi]), yt[bi], cw)
            opt.zero_grad()
            loss.backward()  # type: ignore[no-untyped-call]
            opt.step()
        sched.step()
        net.eval()
        with torch.no_grad():
            pv = net(xv)
            vl = float(pinball(pv, yv, cw))
            p = pv.view(-1, len(TAUS), len(CUM_GRID_S))
            cover = (yv[:, None, :] >= torch.sort(p, dim=1).values).float().mean(dim=(0, 2)).numpy()
        hist.append(vl)
        log(f"[capacity] epoch {ep + 1} val pinball {vl:.4f} exceedance at tau 0.05/0.1/0.5: "
            f"{1 - cover[3]:.3f}/{1 - cover[5]:.3f}/{1 - cover[10]:.3f}")
        if vl < best:
            best, best_state = vl, {k: v.clone() for k, v in net.state_dict().items()}
    assert best_state is not None
    net.load_state_dict(best_state)
    return net.eval(), {"val_pinball": best, "history": hist, "n_train": int((~is_val).sum()),
                        "n_val": int(is_val.sum())}


def save_capacity(path: str, net: QuantileCapacityNet, meta: dict[str, Any]) -> None:
    """Write the net with its shape and provenance."""
    torch.save({"state": net.state_dict(), "d_in": net.d_in, "hidden": net.hidden, "meta": meta}, path)


def load_capacity(path: str) -> tuple[QuantileCapacityNet, dict[str, Any]]:
    """Load a net written by save_capacity."""
    d = torch.load(path, map_location="cpu")
    net = QuantileCapacityNet(d["d_in"], d["hidden"])
    net.load_state_dict(d["state"])
    return net.eval(), d["meta"]
