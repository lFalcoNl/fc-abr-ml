"""The ABR policy network: a causal LSTM with an attention pool and three heads.

Heads:
- actor: logits over the ladder rungs (the quality decision). Softmax is applied by the policy/export
  layer, not here, so the raw logits stay available for temperature and masking.
- stall_risk: per-rung P(stall within the horizon), sigmoid, a calibrated safety signal the policy uses
  as an interpretable veto and that feeds the safety layer.
- predictor: an auxiliary near-future head (throughput / buffer / rtt / pressure regression plus two
  sigmoid drop/recovery probabilities) that shapes the shared representation. It is a training auxiliary,
  not a runtime decision input.

Dropped versus v1: the critic and action-value heads. The audit found the action-value head was trained
at a large coefficient yet distrusted to a 0.20 blend weight at runtime; we do not spend capacity on a
head the policy discounts. The design is revisited in DESIGN_REVIEW.md if training shows they help.
"""

from __future__ import annotations

from typing import NamedTuple

import torch
from torch import Tensor, nn

from abr.config import ModelConfig


class ModelOutput(NamedTuple):
    """Typed forward output. Shapes are (batch, ...)."""

    actor_logits: Tensor   # (B, n_rungs)
    stall_risk: Tensor     # (B, n_rungs) in [0, 1]
    predictor: Tensor      # (B, predictor_dims)


class _AttentionPool(nn.Module):
    """Additive attention over time: collapse (B, T, H) to (B, H) with learned weights."""

    def __init__(self, hidden: int) -> None:
        """Build the attention scorer over a hidden dimension."""
        super().__init__()
        self.score = nn.Sequential(nn.Linear(hidden, hidden), nn.Tanh(), nn.Linear(hidden, 1))

    def forward(self, seq: Tensor) -> Tensor:
        """Pool a (B, T, H) sequence to (B, H) via softmax-weighted sum over T."""
        weights = torch.softmax(self.score(seq), dim=1)  # (B, T, 1)
        return (weights * seq).sum(dim=1)                 # (B, H)


class ABRNetwork(nn.Module):
    """Causal LSTM policy network. Input (B, window, n_features) -> :class:`ModelOutput`."""

    def __init__(self, cfg: ModelConfig, n_features: int, n_rungs: int) -> None:
        """Construct the network from the model config and the feature/rung dimensions."""
        super().__init__()
        self.n_features = int(n_features)
        self.n_rungs = int(n_rungs)
        self.lstm = nn.LSTM(
            input_size=n_features,
            hidden_size=cfg.hidden,
            num_layers=cfg.lstm_layers,
            batch_first=True,
            dropout=cfg.lstm_dropout if cfg.lstm_layers > 1 else 0.0,
        )
        self.pool = _AttentionPool(cfg.hidden)
        self.trunk = nn.Sequential(
            nn.Linear(cfg.hidden, cfg.trunk_mid),
            nn.LayerNorm(cfg.trunk_mid),
            nn.ReLU(),
            nn.Dropout(cfg.trunk_dropout),
            nn.Linear(cfg.trunk_mid, cfg.hidden),
            nn.ReLU(),
        )
        self.actor_head = nn.Sequential(nn.Linear(cfg.hidden, 96), nn.ReLU(), nn.Linear(96, n_rungs))
        self.stall_head = nn.Sequential(nn.Linear(cfg.hidden, 64), nn.ReLU(), nn.Linear(64, n_rungs))
        self.predictor_head = nn.Sequential(
            nn.Linear(cfg.hidden, 96), nn.ReLU(), nn.Linear(96, 64), nn.ReLU(), nn.Linear(64, cfg.predictor_dims)
        )
        self._predictor_dims = int(cfg.predictor_dims)
        self._quantile_taus = tuple(float(t) for t in cfg.quantile_taus)

    @property
    def predictor_dims(self) -> int:
        """Width of the predictor head (7 includes the learned lower-quantile throughput dim)."""
        return self._predictor_dims

    @property
    def quantile_taus(self) -> tuple[float, ...]:
        """Taus the quantile dims were pinball-trained at, as recorded in the checkpoint."""
        return self._quantile_taus

    def forward(self, x: Tensor) -> ModelOutput:
        """Run the network on a (B, window, n_features) batch."""
        seq, _ = self.lstm(x)          # (B, T, H)
        pooled = self.pool(seq)        # (B, H)
        h = self.trunk(pooled)         # (B, H)
        logits = self.actor_head(h)
        stall_risk = torch.sigmoid(self.stall_head(h))
        pred = self.predictor_head(h)
        # last two predictor dims are drop/recovery probabilities
        if self._predictor_dims >= 2:
            reg = pred[:, :-2]
            prob = torch.sigmoid(pred[:, -2:])
            pred = torch.cat([reg, prob], dim=1)
        return ModelOutput(actor_logits=logits, stall_risk=stall_risk, predictor=pred)

    def num_parameters(self) -> int:
        """Total trainable parameter count."""
        return sum(p.numel() for p in self.parameters() if p.requires_grad)
