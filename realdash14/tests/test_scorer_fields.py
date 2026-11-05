"""score_rows.score_window must emit every field analysis14 (main) reads: the 3 primaries (copy-on-screen rule), the SECONDARY block incl. ssim /
puffer_objective / redownload_bytes / total_bytes, and the Yin weight sensitivities; the on-screen sensitivities must bracket as designed."""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402

spec = importlib.util.spec_from_file_location("analysis14", ROOT / "pipeline" / "r14" / "w4" / "analysis14.py")
A = importlib.util.module_from_spec(spec)
sys.modules["analysis14"] = A
spec.loader.exec_module(A)

LOG = ROOT / "realdash14" / "results" / "precheck" / "precheck_2.jsonl.logs.jsonl.gz"


def _sessions():
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text())
    ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    for k, w in enumerate(SR.iter_windows(LOG)):
        if k >= 3:
            break
        arms, bad = SR.score_window(w, vmaf, ssim)
        assert not bad
        yield from arms.items()


def test_analysis14_fields_present():
    need = list(A.PRIMARY) + list(A.SECONDARY) + list(A.YIN_SENSITIVITY)
    n = 0
    for slot, a in _sessions():
        miss = [m for m in need if A._metric(a, m) is None]
        assert not miss, (slot, miss)
        assert set(a["primary"]) == set(A.PRIMARY)
        n += 1
    assert n >= 10


def test_onscreen_sensitivities_present():
    for slot, a in _sessions():
        for k in ("vmaf_mean_tw", "vmaf_mean_strict", "vmaf_mean_lastdl", "yin_qoe_bitrate_tw", "yin_qoe_bitrate_strict", "yin_qoe_bitrate_lastdl"):
            assert a[k] is not None, (slot, k)
        assert a["redownload_bytes"] <= a["total_bytes"]
