"""CLI + checkpoint tests: subcommands write the expected artifacts; checkpoints round-trip.

Training and the full pipeline are exercised in the smoke script, not here (too slow for a unit); these
tests cover the fast plumbing: data build, eval on the no-model roster, and checkpoint save/load.
"""

from __future__ import annotations

import argparse
import json

import torch

from abr.config import Config, ModelConfig
from abr.features.schema import N_FEATURES
from abr.model.network import ABRNetwork
from abr.model.persistence import load_meta, load_network, save_checkpoint


def _args(artifacts, duration=120):
    return argparse.Namespace(artifacts=str(artifacts), trace_duration=duration, epochs=2,
                              parity_tol=1e-4, config=None, command="", variants=1, jobs=1)


def test_checkpoint_roundtrip_preserves_outputs(tmp_path) -> None:
    cfg = ModelConfig(hidden=48, lstm_layers=1, trunk_mid=64)
    net = ABRNetwork(cfg, N_FEATURES, 8).eval()  # eval mode: dropout off, so outputs are deterministic
    x = torch.zeros(2, 10, N_FEATURES)
    with torch.no_grad():
        before = net(x).actor_logits
    save_checkpoint(tmp_path / "m.pt", net.state_dict(), cfg, N_FEATURES, 8, meta={"note": "unit"})
    back = load_network(tmp_path / "m.pt")
    with torch.no_grad():
        after = back(x).actor_logits
    assert torch.allclose(before, after)
    assert load_meta(tmp_path / "m.pt")["note"] == "unit"


def test_build_data_writes_disjoint_datasets(tmp_path) -> None:
    from abr.cli import cmd_build_data
    from abr.training.dataset import Dataset

    # shrink to one seed each pool for speed, but keep disjointness real
    cfg = Config()
    cfg = cfg.__class__(seeds=cfg.seeds.__class__(train=(7,), val=(5,), eval=(8,)))
    info = cmd_build_data(cfg, _args(tmp_path))
    assert (tmp_path / "train.npz").exists() and (tmp_path / "val.npz").exists()
    assert info["train_samples"] > 0 and info["val_samples"] > 0
    train_ds = Dataset.load(tmp_path / "train.npz")
    val_ds = Dataset.load(tmp_path / "val.npz")
    assert set(train_ds.seeds.tolist()) == {7.0}
    assert set(val_ds.seeds.tolist()) == {5.0}  # eval seed never appears in any built data


def test_eval_without_model_runs_the_safe_roster(tmp_path) -> None:
    from abr.cli import cmd_eval

    cfg = Config()
    cfg = cfg.__class__(seeds=cfg.seeds.__class__(train=(7,), val=(5,), eval=(8,)))
    payload = cmd_eval(cfg, _args(tmp_path))
    assert payload["method"] == "fcabr_safe"  # no model.pt present -> certificate-only is the method
    assert (tmp_path / "report.txt").exists()
    report = json.loads((tmp_path / "report.json").read_text())
    names = {s["name"] for s in report["summaries"]}
    assert {"ewma", "bola", "robustmpc", "fcabr_safe"}.issubset(names)
