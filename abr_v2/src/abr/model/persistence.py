"""Model checkpoint IO: weights plus the architecture and provenance needed to rebuild the exact network.

A checkpoint is self-describing (it carries its own ModelConfig, feature width, and rung count) so loading
never depends on ambient config matching. This is what the CLI writes after training and what eval and
export read back.
"""

from __future__ import annotations

import dataclasses
from pathlib import Path
from typing import Any

import torch

from abr.config import ModelConfig
from abr.model.network import ABRNetwork


def save_checkpoint(
    path: str | Path, state_dict: dict[str, torch.Tensor], model_cfg: ModelConfig,
    n_features: int, n_rungs: int, meta: dict[str, Any] | None = None,
) -> Path:
    """Write a self-describing checkpoint (weights + arch + provenance meta)."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    torch.save({
        "state_dict": state_dict,
        "model_cfg": dataclasses.asdict(model_cfg),
        "n_features": int(n_features),
        "n_rungs": int(n_rungs),
        "meta": meta or {},
    }, out)
    return out


def load_network(path: str | Path) -> ABRNetwork:
    """Rebuild and load an :class:`ABRNetwork` from a checkpoint written by :func:`save_checkpoint`."""
    ckpt = torch.load(path, map_location="cpu", weights_only=False)
    model_cfg = ModelConfig(**ckpt["model_cfg"])
    net = ABRNetwork(model_cfg, ckpt["n_features"], ckpt["n_rungs"])
    net.load_state_dict(ckpt["state_dict"])
    return net.eval()


def load_meta(path: str | Path) -> dict[str, Any]:
    """Read just the provenance meta from a checkpoint."""
    ckpt = torch.load(path, map_location="cpu", weights_only=False)
    meta = ckpt.get("meta", {})
    return meta if isinstance(meta, dict) else {}
