"""Unit tests for the typed configuration and its invariants."""

from __future__ import annotations

from pathlib import Path

import pytest

from abr.config import Config, LadderConfig, Seeds


def test_default_seeds_are_disjoint() -> None:
    s = Seeds()
    assert set(s.train).isdisjoint(s.eval)
    assert set(s.train).isdisjoint(s.val)
    assert set(s.val).isdisjoint(s.eval)


def test_seed_overlap_is_rejected() -> None:
    with pytest.raises(ValueError, match="overlap"):
        Seeds(train=(7, 42), eval=(42, 8))


def test_forbidden_for_training_is_val_plus_eval() -> None:
    s = Seeds()
    forbidden = s.all_forbidden_for_training
    assert set(s.eval) <= forbidden
    assert set(s.val) <= forbidden
    assert set(s.train).isdisjoint(forbidden)


def test_ladder_math() -> None:
    lad = LadderConfig()
    assert lad.n_rungs == 8
    assert lad.r_max_mbps == 16.0
    assert lad.mbps(0) == 0.2
    assert lad.mbps(lad.n_rungs - 1) == lad.r_max_mbps


def test_config_to_dict_is_serializable() -> None:
    d = Config().to_dict()
    assert d["seeds"]["train"] == [7, 42, 123, 999]
    assert d["ladder"]["n_rungs"] if False else d["ladder"]["bitrates_kbps"][0] == 200
    # paths serialized as strings
    assert isinstance(d["paths"]["root"], str)


def test_config_from_yaml_overlays_defaults(tmp_path: Path) -> None:
    yml = tmp_path / "cfg.yaml"
    yml.write_text("model:\n  hidden: 128\ntrain:\n  epochs: 3\n")
    cfg = Config.from_yaml(yml)
    assert cfg.model.hidden == 128        # overridden
    assert cfg.train.epochs == 3          # overridden
    assert cfg.model.lstm_layers == 2     # default preserved
    assert cfg.seeds.train == (7, 42, 123, 999)  # default preserved


def test_config_is_frozen() -> None:
    cfg = Config()
    with pytest.raises(Exception):
        cfg.model.hidden = 999  # type: ignore[misc]
