"""r17_confirm_verdict.py verify mode refuses (exit 1, VERIFY FAIL) when the confirmation branches do not exist; no real data."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]


def test_verify_fails_cleanly_without_branches():
    r = subprocess.run([sys.executable, str(ROOT / "realdash14/r17_confirm_verdict.py"), "--mode", "verify", "--winner-config", "x", "--winner-tree", "y", "--s-slices", "2", "--s-expect", "10", "--g-slices", "2", "--g-expect", "10"], capture_output=True, text=True)
    assert r.returncode == 1 and "VERIFY FAIL" in r.stdout and "missing" in r.stdout


def test_unseal_is_refused_when_the_once_marker_exists(tmp_path):
    import os
    home = tmp_path / "home"; home.mkdir(); (home / ".r17_confirm_unsealed").write_text("{}")
    r = subprocess.run([sys.executable, str(ROOT / "realdash14/r17_confirm_verdict.py"), "--mode", "unseal", "--winner-config", "x", "--winner-tree", "y", "--s-slices", "1", "--s-expect", "1", "--g-slices", "1", "--g-expect", "1", "--out", str(tmp_path / "o")],
                       capture_output=True, text=True, env={**os.environ, "HOME": str(home)})
    assert r.returncode == 3 and "UNSEAL REFUSED" in r.stdout


def test_impute_takes_the_worst_arm_per_primary_metric():
    sys.path.insert(0, str(ROOT / "realdash14"))
    import r17_confirm_verdict as V
    arms = {"ml": {"rebuffer_ratio": 0.01, "yin_qoe_bitrate": 3000.0, "vmaf_mean": 90.0, "other": 1},
            "dashjs_throughput": {"rebuffer_ratio": 0.03, "yin_qoe_bitrate": 2500.0, "vmaf_mean": 85.0, "other": 2},
            "dashjs_bola": {"rebuffer_ratio": 0.02, "yin_qoe_bitrate": 2800.0, "vmaf_mean": 80.0, "other": 3}}
    f = V.impute(arms)
    assert f["rebuffer_ratio"] == 0.03 and f["yin_qoe_bitrate"] == 2500.0 and f["vmaf_mean"] == 80.0 and f["other"] == 2          # worst per metric; other fields from the worst-rebuffer arm
