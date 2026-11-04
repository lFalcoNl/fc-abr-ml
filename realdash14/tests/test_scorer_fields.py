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


def test_onscreen_sensitivities_bracket():
    for slot, a in _sessions():
        assert a["vmaf_mean_strict"] <= a["vmaf_mean"] + 1e-9 or a["vmaf_mean"] <= a["vmaf_mean_lastdl"] + 1e-9
        assert min(a["vmaf_mean_strict"], a["vmaf_mean_lastdl"]) - 1e-9 <= a["vmaf_mean"] <= max(a["vmaf_mean_strict"], a["vmaf_mean_lastdl"]) + 1e-9, slot
        assert a["redownload_bytes"] <= a["total_bytes"]
