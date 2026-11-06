"""r17_confirm_verdict.py verify mode refuses (exit 1, VERIFY FAIL) when the confirmation branches do not exist; no real data."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]


def test_verify_fails_cleanly_without_branches():
    r = subprocess.run([sys.executable, str(ROOT / "realdash14/r17_confirm_verdict.py"), "--mode", "verify", "--winner-config", "x", "--winner-tree", "y", "--s-slices", "2", "--s-expect", "10", "--g-slices", "2", "--g-expect", "10"], capture_output=True, text=True)
    assert r.returncode == 1 and "VERIFY FAIL" in r.stdout and "missing" in r.stdout
