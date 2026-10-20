"""Audit 2026-10-20, A8: the open dev splits share no recording with the training windows (TRAIN-select does)."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent))

from common import recording_of  # noqa: E402
from puffer4 import CACHE  # noqa: E402


def _recordings(split: str, lo: int = 0, hi: int | None = None) -> set[str]:
    path = CACHE / f"windows6_{split}.npz"
    if not path.exists():
        pytest.skip(f"{path.name} not built")
    names = np.load(path)["names"][lo:hi]
    return {recording_of(str(n)) for n in names}


def test_dev_splits_share_no_recording_with_training() -> None:
    train = _recordings("train6", 0, 8000) | _recordings("train6", 10000, 30000)
    for split in ("dev6", "devcheck"):
        assert not (_recordings(split) & train), split


def test_train_select_does_share_recordings_with_training() -> None:
    """Why TRAIN-select is optimistic and never decides anything in PREREG8."""
    train = _recordings("train6", 0, 8000) | _recordings("train6", 10000, 30000)
    assert _recordings("train6", 8000, 10000) & train
