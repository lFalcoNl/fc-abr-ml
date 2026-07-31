"""Uniform seed ensemble: one network-shaped module averaging the outputs of N trained networks.

The deployed v2.2 system is the unweighted mean over the five training seeds' networks: mean actor
logits, mean per-rung stall risk, mean predictor outputs (including every quantile head). Averaging
logits before the in-set argmax is a standard deep-ensemble reduction of seed variance; because every
member is used symmetrically there is no seed selection of any kind. The module exposes the same
``forward`` contract and properties as :class:`~abr.model.network.ABRNetwork`, so the certified policy
(:class:`~abr.policy.neural.NeuralPolicy`) wraps it unchanged and the safety layer is untouched.
"""

from __future__ import annotations

import torch
from torch import Tensor, nn

from abr.model.network import ABRNetwork, ModelOutput


class EnsembleNet(nn.Module):
    """Unweighted output-mean over member :class:`ABRNetwork` instances."""

    def __init__(self, members: list[ABRNetwork]) -> None:
        """Wrap the (already trained) member networks; all must share feature/rung/predictor widths."""
        super().__init__()
        if not members:
            raise ValueError("ensemble needs at least one member")
        widths = {(m.n_features, m.n_rungs, m.predictor_dims) for m in members}
        if len(widths) != 1:
            raise ValueError(f"ensemble members disagree on widths: {widths}")
        self.members = nn.ModuleList(m.eval() for m in members)
        self.n_features = members[0].n_features
        self.n_rungs = members[0].n_rungs

    @property
    def predictor_dims(self) -> int:
        """Predictor width of the (identical) members."""
        first = self.members[0]
        assert isinstance(first, ABRNetwork)
        return first.predictor_dims

    def forward(self, x: Tensor) -> ModelOutput:
        """Mean of the members' outputs on the same input."""
        outs = [m(x) for m in self.members]
        return ModelOutput(
            actor_logits=torch.stack([o.actor_logits for o in outs]).mean(dim=0),
            stall_risk=torch.stack([o.stall_risk for o in outs]).mean(dim=0),
            predictor=torch.stack([o.predictor for o in outs]).mean(dim=0),
        )


def load_ensemble(paths: list[str]) -> EnsembleNet:
    """Build the ensemble from saved checkpoints (see model/persistence.py)."""
    from abr.model.persistence import load_network

    return EnsembleNet([load_network(p) for p in paths])
