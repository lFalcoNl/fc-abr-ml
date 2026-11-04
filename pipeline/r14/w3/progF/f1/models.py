"""Program F1 models: GRU / TCN / small Transformer over the per-download sequence (+ features6 context), monotone multi-horizon quantile head.
Development only.

Input of every net (see fcommon.seq_inputs): x (B, 32, 9) derived per-download tokens (newest last, front zero-padded), mask (B, 32) bool, ctx (B, 28) = features6
(context=True), scal (B, 7) decision scalars.  Output (B, 15, 12) = log relative capacity quantiles (rows TAUS, columns GRID), monotone in the quantile axis
by construction (base + cumulative softplus increments), the layout of the current forecaster's table.

Adapter for the deployed policy (candidate15._decide_srch):

    fc = models.F1Forecaster.load("runs/<tag>/final.pt")            # net + optional conformal offsets
    trk = models.TokenTracker()                                     # one per session; trk.reset() at session start
    # in _decide_srch, right after  sizes, dls, rtts = inner._hist.observe(state)  and  feats, lvl = features6(sizes, dls, rtts, context=True):
    trk.update(size_kbit=sizes[-1], dl_s=dls[-1], rtt_ms=rtts[-1], buffer_s=float(state.buffer_s), aband=float(bool(abandoned)),
               rung=int(state.last_rung), t_end_s=<decider clock at the download's end>)
    table = np.sort(fc.predict(trk.seq(), feats, trk.scal(t_now_s, buffer_s, playing, last_rung, cum_stall_s, n_abandons), slow=<online W4b flag>), axis=0)
    # then exactly as before:  scenario_traces(np.exp(table) * lvl, ...)
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np
import torch
from torch import nn

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fcommon as F  # noqa: E402

TD = 9                                  # derived token width (fcommon.seq_inputs)
SCAL_SCALE = torch.tensor([200.0, 15.0, 1.0, 5.0, 64.0, 20.0, 8.0])        # fixed scaling of the decision scalars
ARCHS = ("gru", "tcn", "transformer", "mlp")
MIN_INC = 1e-3


class MonotoneHead(nn.Module):
    """h (B, d) -> (B, 15, 12): q_0 = base, q_i = q_{i-1} + softplus(d_i) + MIN_INC."""

    def __init__(self, d: int):
        super().__init__()
        self.lin = nn.Linear(d, F.NQ * F.NH)
        with torch.no_grad():
            self.lin.bias.view(F.NQ, F.NH)[1:] = -3.0           # softplus(-3) ~ 0.05 initial spacing
            self.lin.bias.view(F.NQ, F.NH)[0] = -0.5

    def forward(self, h: torch.Tensor) -> torch.Tensor:
        raw = self.lin(h).view(-1, F.NQ, F.NH)
        inc = nn.functional.softplus(raw[:, 1:]) + MIN_INC
        return torch.cat([raw[:, :1], raw[:, :1] + torch.cumsum(inc, dim=1)], dim=1)


class Net(nn.Module):
    """Sequence encoder (arch) + context MLP -> trunk -> monotone head."""

    def __init__(self, arch: str = "gru", hidden: int = 96, ctx_mu: np.ndarray | None = None, ctx_sd: np.ndarray | None = None,
                 layers: int = 2, heads: int = 4, dropout: float = 0.0):
        super().__init__()
        if arch not in ARCHS:
            raise ValueError(arch)
        self.arch, self.hidden = arch, hidden
        self.hp = {"arch": arch, "hidden": hidden, "layers": layers, "heads": heads, "dropout": dropout}
        self.register_buffer("mu", torch.as_tensor(np.zeros(F.N_FEAT6C) if ctx_mu is None else ctx_mu, dtype=torch.float32))
        self.register_buffer("sd", torch.as_tensor(np.ones(F.N_FEAT6C) if ctx_sd is None else ctx_sd, dtype=torch.float32))
        self.register_buffer("sscale", SCAL_SCALE.clone())
        H = hidden
        self.ctx = nn.Sequential(nn.Linear(F.N_FEAT6C + F.N_SCAL, H), nn.ReLU(), nn.Linear(H, H), nn.ReLU())
        if arch == "gru":
            self.inp = nn.Linear(TD + 1, H)
            self.enc: Any = nn.GRU(H, H, num_layers=layers, batch_first=True, dropout=dropout if layers > 1 else 0.0)
        elif arch == "tcn":
            self.inp = nn.Conv1d(TD + 1, H, 1)
            dil = [1, 2, 4, 8][:max(layers, 1) + 2]                       # receptive field (k=3): 1 + 2 * sum(dil) = 31 for 4 blocks
            self.enc = nn.ModuleList([nn.Conv1d(H, H, 3, dilation=d) for d in dil])
            self.dil = dil
        elif arch == "transformer":
            self.inp = nn.Linear(TD + 1, H)
            self.pos = nn.Parameter(torch.zeros(F.SEQ_LEN, H))
            nn.init.normal_(self.pos, std=0.02)
            layer = nn.TransformerEncoderLayer(H, heads, 2 * H, dropout, batch_first=True, norm_first=True)
            self.enc = nn.TransformerEncoder(layer, layers, enable_nested_tensor=False)
        trunk_in = H if arch == "mlp" else 2 * H
        self.trunk = nn.Sequential(nn.Linear(trunk_in, 2 * H), nn.ReLU(), nn.Linear(2 * H, H), nn.ReLU())
        self.head = MonotoneHead(H)

    def encode(self, x: torch.Tensor, mask: torch.Tensor) -> torch.Tensor:
        z = torch.cat([x, mask.unsqueeze(-1).float()], dim=-1)            # (B, L, TD + 1)
        if self.arch == "gru":
            out, _ = self.enc(torch.relu(self.inp(z)))
            return out[:, -1]
        if self.arch == "tcn":
            h = torch.relu(self.inp(z.transpose(1, 2)))                   # (B, H, L)
            for conv, d in zip(self.enc, self.dil, strict=True):
                h = h + torch.relu(conv(nn.functional.pad(h, (2 * d, 0))))       # causal: left padding only
            return h[:, :, -1]
        h = self.inp(z) + self.pos[None]
        h = self.enc(h, src_key_padding_mask=~mask)
        return h[:, -1]                                                   # newest token (attends over the whole history)

    def forward(self, x: torch.Tensor, mask: torch.Tensor, ctx: torch.Tensor, scal: torch.Tensor) -> torch.Tensor:
        c = self.ctx(torch.cat([(ctx - self.mu) / self.sd, torch.clamp(scal / self.sscale, 0.0, 3.0)], dim=-1))
        h = c if self.arch == "mlp" else torch.cat([self.encode(x, mask), c], dim=-1)
        return self.head(self.trunk(h))


def n_params(net: nn.Module) -> int:
    return sum(p.numel() for p in net.parameters())


# ------------------------------------------------------------------------------------------------ deployment adapter
class TokenTracker:
    """Per-session raw token / scalar bookkeeping a player can do from its own request log (same layout as dataset.TOK_COLS / SCAL_COLS)."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.tok: list[list[float]] = []
        self.prev_end = 0.0

    def update(self, size_kbit: float, dl_s: float, rtt_ms: float, buffer_s: float, aband: float, rung: int, t_end_s: float) -> None:
        """Register the download that preceded this decision (t_end_s = clock at its end; idle_before = its start minus the previous end)."""
        idle = max(0.0, (t_end_s - dl_s) - self.prev_end) if self.tok else 0.0
        self.tok.append([size_kbit, dl_s, rtt_ms, buffer_s, aband, float(rung), idle])
        self.prev_end = t_end_s

    def seq(self) -> np.ndarray:
        return np.asarray(self.tok[-F.SEQ_LEN:], np.float32).reshape(-1, F.N_TOK)

    def scal(self, t_now_s: float, buffer_s: float, playing: bool, last_rung: int, cum_stall_s: float = 0.0, n_abandons: float = 0.0) -> np.ndarray:
        return np.asarray([t_now_s, buffer_s, float(playing), float(last_rung), float(len(self.tok)), cum_stall_s, n_abandons], np.float32)


class F1Forecaster:
    """predict(seq, feats6, scal, slow) -> (15, 12) log relative capacity table (sorted over the quantile axis), optionally conformal-recalibrated."""

    def __init__(self, net: Net, conformal: Any = None) -> None:
        self.net, self.conformal = net.eval(), conformal

    def predict_batch(self, tok: np.ndarray, n_valid: np.ndarray, feats6: np.ndarray, scal: np.ndarray, slow: np.ndarray | None = None) -> np.ndarray:
        """tok (B, 32, 7) raw front-padded, n_valid (B,), feats6 (B, 28), scal (B, 7) -> (B, 15, 12) float64."""
        x, mask = F.seq_inputs(tok, n_valid, F.lvl_of_feats(feats6))
        with torch.no_grad():
            t = self.net(torch.as_tensor(x), torch.as_tensor(mask), torch.as_tensor(np.asarray(feats6, np.float32)),
                         torch.as_tensor(np.asarray(scal, np.float32))).numpy().astype(np.float64)
        if self.conformal is not None:
            t = self.conformal.apply(t, slow)
        return t

    def predict(self, seq: np.ndarray, feats6: np.ndarray, scal: np.ndarray, slow: bool = False) -> np.ndarray:
        seq = np.asarray(seq, np.float32).reshape(-1, F.N_TOK)[-F.SEQ_LEN:]
        n = len(seq)
        tok = np.zeros((1, F.SEQ_LEN, F.N_TOK), np.float32)
        tok[0, F.SEQ_LEN - n:] = seq
        return self.predict_batch(tok, np.asarray([n]), np.asarray(feats6)[None], np.asarray(scal)[None], np.asarray([slow]))[0]

    def save(self, path: str | Path) -> None:
        torch.save({"hp": self.net.hp, "state": self.net.state_dict(), "conformal": None if self.conformal is None else self.conformal.to_json()}, path)

    @classmethod
    def load(cls, path: str | Path) -> "F1Forecaster":
        import metrics
        d = torch.load(path, map_location="cpu")
        net = Net(**d["hp"])
        net.load_state_dict(d["state"])
        return cls(net, None if d.get("conformal") is None else metrics.ConformalRecal.from_json(d["conformal"]))
