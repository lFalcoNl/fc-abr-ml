"""analysis14 --drop-first-rung-mismatch (registered sensitivity): windows whose arms did not all start at the same rung are dropped for ALL arms; the
count of such windows is always reported."""
import importlib.util
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("analysis14", ROOT / "pipeline" / "r14" / "w4" / "analysis14.py")
A = importlib.util.module_from_spec(spec)
sys.modules["analysis14"] = A
spec.loader.exec_module(A)


def rows(n=40, bad=(3, 17, 29)):
    rng = np.random.default_rng(0)
    out = []
    for i in range(n):
        arms = {}
        for k, a in enumerate(A.ARMS):
            base = 100.0 + 5 * (a == "ml") + rng.normal()
            arms[a] = {"primary": {"yin_qoe_bitrate": base * 30, "rebuffer_ratio": abs(rng.normal(0.01, 0.005)), "vmaf_mean": base - 10},
                       "first_rung": 0 if (i in bad and a == "dashjs_bola") else 2}
        out.append({"i": i, "name": f"puffer/s{i // 2}#0.{i}", "arms": arms})
    return out


def test_flag_drops_mismatch_windows_for_all_arms():
    R = rows()
    kw = dict(b=200, allow_incomplete=True, secondary=False)
    base = A.analyse(R, **kw)
    drop = A.analyse(R, drop_first_rung_mismatch=True, **kw)
    assert base["n_windows"] == 40 and drop["n_windows"] == 37
    assert base["first_rung_mismatch"] == {"dropped_for_all_arms": False, "n_windows_with_mismatch": 3, "windows": [3, 17, 29]}
    assert drop["first_rung_mismatch"]["dropped_for_all_arms"] and drop["first_rung_mismatch"]["windows"] == [3, 17, 29]


def test_no_mismatch_no_change():
    R = rows(bad=())
    a = A.analyse(R, b=200, allow_incomplete=True, secondary=False, drop_first_rung_mismatch=True)
    assert a["n_windows"] == 40 and a["first_rung_mismatch"]["n_windows_with_mismatch"] == 0
