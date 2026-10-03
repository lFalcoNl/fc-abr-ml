"""Regressions for the DAgger driver, which crashed at the start of its second round."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from abr.config import Config, TrainConfig
from abr.training.dagger import build_dataset_parallel, collect_on_policy

ROOT = Path(__file__).resolve().parents[2]


def test_collectors_reject_a_train_config() -> None:
    """The original crash: a TrainConfig reached the teacher. It must fail at once, by name."""
    cfg = Config()
    with pytest.raises(TypeError, match="TeacherConfig"):
        build_dataset_parallel([], cfg.ladder, cfg.policy, cfg.features, TrainConfig())
    with pytest.raises(TypeError, match="TeacherConfig"):
        collect_on_policy([], {}, cfg.model, 34, 8, cfg.ladder, cfg.policy, cfg.features,
                          tcfg=TrainConfig())


@pytest.mark.skipif(not (ROOT / "artifacts/v6/model.pt").exists(),
                    reason="needs the v6 checkpoint to warm-start from")
def test_driver_survives_two_rounds(tmp_path: Path) -> None:
    """Run the real driver end to end through TWO DAgger rounds on a few traces."""
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"), DAGGER_SMOKE_TRACES="3",
               DAGGER_WORKERS="2")
    out = subprocess.run([sys.executable, str(ROOT / "scripts_train_v7.py"), str(tmp_path),
                          "2", "1", "10"], cwd=ROOT, env=env, capture_output=True, text=True,
                         timeout=1500)
    log = out.stdout + out.stderr
    assert out.returncode == 0, log[-3000:]
    assert "[v7] round 2 val_qoe=" in log, "never completed round 2"
    assert (tmp_path / "model.pt").exists()
