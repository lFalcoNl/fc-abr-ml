"""Training of the RC-ABR 6 forecaster: a quantile MLP over ``abr.policy.rcabr6.TAUS6`` x a horizon grid.

Targets are the log of the mean capacity over the next s seconds (s in the grid, by default ``CUM_GRID_S``; the
grid is stored in the checkpoint) relative to the decision's reference level. Loss: pinball. Validation holds out whole trace windows (``groups``), so no capacity future
appears on both sides of the split through different behaviour policies.
"""

from __future__ import annotations

from typing import Any

import numpy as np
import torch
from numpy.typing import NDArray
from torch import nn

from abr.policy.rcabr6 import CUM_GRID_S, TAUS6


def log_mean_capacity(fut: NDArray[Any], grid: NDArray[Any] = CUM_GRID_S) -> NDArray[Any]:
    """(n, seconds) relative capacity per future second -> (n, len(grid)) log mean over [0, s)."""
    cum = np.cumsum(np.maximum(fut, 1e-3), axis=1)
    idx = np.asarray(grid).astype(np.int64) - 1
    return np.asarray(np.log(cum[:, idx] / np.asarray(grid)), dtype=np.float32)


class QuantileNet(nn.Module):
    """Standardised features -> two hidden ReLU layers -> (len(TAUS6) * len(grid)) quantiles."""

    def __init__(self, d_in: int, hidden: int = 256, mu: NDArray[Any] | None = None,
                 sd: NDArray[Any] | None = None, grid: NDArray[Any] = CUM_GRID_S) -> None:
        super().__init__()
        self.d_in, self.hidden, self.grid = d_in, hidden, np.asarray(grid, dtype=np.float64)
        self.register_buffer("mu", torch.as_tensor(np.zeros(d_in) if mu is None else mu, dtype=torch.float32))
        self.register_buffer("sd", torch.as_tensor(np.ones(d_in) if sd is None else sd, dtype=torch.float32))
        self.body = nn.Sequential(nn.Linear(d_in, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU(),
                                  nn.Linear(hidden, len(TAUS6) * len(self.grid)))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Quantile table, flattened tau-major."""
        out: torch.Tensor = self.body((x - self.mu) / self.sd)
        return out


def pinball(pred: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    """Mean pinball loss of pred (n, taus * horizons) against y (n, horizons)."""
    taus = torch.as_tensor(TAUS6, dtype=torch.float32)[None, :, None]
    e = y[:, None, :] - pred.view(-1, len(TAUS6), y.shape[1])
    return torch.mean(torch.maximum(taus * e, (taus - 1) * e))


def train(x: NDArray[Any], fut: NDArray[Any], groups: NDArray[Any], seed: int, hidden: int = 256, epochs: int = 16,
          val_frac: float = 0.1, log: Any = print, grid: NDArray[Any] = CUM_GRID_S) -> tuple[QuantileNet, dict[str, Any]]:
    """Fit on the situations (x, fut); return the net at its best held-out-window pinball loss and a summary."""
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    y = log_mean_capacity(fut, grid)
    gid = np.unique(groups, return_inverse=True)[1]
    held = rng.choice(gid.max() + 1, size=max(1, int((gid.max() + 1) * val_frac)), replace=False)
    is_val = np.isin(gid, held)
    xt, yt = torch.as_tensor(x[~is_val]), torch.as_tensor(y[~is_val])
    xv, yv = torch.as_tensor(x[is_val]), torch.as_tensor(y[is_val])
    net = QuantileNet(x.shape[1], hidden, mu=x[~is_val].mean(0), sd=x[~is_val].std(0) + 1e-3, grid=grid)
    opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
    best, best_state, history = float("inf"), None, []
    for ep in range(epochs):
        net.train()
        perm = torch.randperm(len(xt))
        for i in range(0, len(xt), 1024):
            b = perm[i:i + 1024]
            loss = pinball(net(xt[b]), yt[b])
            opt.zero_grad()
            loss.backward()  # type: ignore[no-untyped-call]
            opt.step()
        sched.step()
        net.eval()
        with torch.no_grad():
            pv = net(xv)
            vl = float(pinball(pv, yv))
            q = torch.sort(pv.view(-1, len(TAUS6), len(net.grid)), dim=1).values
            exceed = (yv[:, None, :] < q).float().mean(dim=(0, 2)).numpy()       # share below each quantile
        history.append(vl)
        log(f"[capacity6] epoch {ep + 1} held-out pinball {vl:.4f} coverage at tau 0.1/0.5/0.9/0.99: "
            f"{exceed[3]:.3f}/{exceed[7]:.3f}/{exceed[11]:.3f}/{exceed[14]:.3f}")
        if vl < best:
            best, best_state = vl, {k: v.clone() for k, v in net.state_dict().items()}
    assert best_state is not None
    net.load_state_dict(best_state)
    return net.eval(), {"val_pinball": best, "history": history, "n_train": int((~is_val).sum()),
                        "n_val": int(is_val.sum()), "taus": TAUS6.tolist(),
                        "grid": net.grid.tolist()}


def save(path: str, net: QuantileNet, meta: dict[str, Any]) -> None:
    """Write the net with its shape, quantile grid and provenance."""
    torch.save({"state": net.state_dict(), "d_in": net.d_in, "hidden": net.hidden, "taus": TAUS6.tolist(),
                "grid": net.grid.tolist(), "meta": meta}, path)


def load(path: str) -> tuple[QuantileNet, dict[str, Any]]:
    """Load a net written by ``save``; refuses a checkpoint trained on another quantile grid."""
    d = torch.load(path, map_location="cpu")
    if list(d["taus"]) != TAUS6.tolist():
        raise ValueError(f"{path}: quantile grid {d['taus']} differs from TAUS6")
    net = QuantileNet(d["d_in"], d["hidden"], grid=np.asarray(d.get("grid", CUM_GRID_S)))
    net.load_state_dict(d["state"])
    return net.eval(), d["meta"]


def as_forecaster(net: QuantileNet) -> Any:
    """features -> (len(TAUS6), len(net.grid)) table, the callable RCABR6 expects."""
    def f(feats: NDArray[Any]) -> NDArray[Any]:
        with torch.no_grad():
            out = net(torch.as_tensor(feats[None, :], dtype=torch.float32))[0].numpy()
        return out.reshape(len(TAUS6), len(net.grid))
    return f
