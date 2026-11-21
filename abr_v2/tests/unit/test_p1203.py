"""P.1203 mode 0 input built from the player's per-second samples (BROWSER_PUBLICATION_RULE.md, amendment 2)."""
from __future__ import annotations

import json
import sys
import types
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import scripts_p1203 as p1203  # noqa: E402


def ticks(kbps: list[float], cum_stall: list[float] | None = None) -> list[dict]:
    cum_stall = cum_stall or [0.0] * len(kbps)
    return [{"delivered_bitrate": k, "total_stall_duration_s": c} for k, c in zip(kbps, cum_stall)]


def test_constant_rung_is_one_segment_without_stalls() -> None:
    r = p1203.build_input(ticks([6000.0] * 240))
    (seg,) = r["I13"]["segments"]
    assert seg == {"bitrate": 6000, "codec": "h264", "duration": 240.0, "fps": 30.0,
                   "resolution": "1920x1080", "start": 0.0}
    assert r["I23"]["stalling"] == []
    assert r["I11"]["segments"] == []
    assert r["IGen"]["displaySize"] == "3840x2160"


def test_switches_split_segments_at_media_time() -> None:
    segs = p1203.build_input(ticks([200.0] * 3 + [16000.0] * 2 + [3000.0]))["I13"]["segments"]
    assert [(s["bitrate"], s["resolution"], s["start"], s["duration"]) for s in segs] == [
        (200, "256x144", 0.0, 3.0), (16000, "3840x2160", 3.0, 2.0), (3000, "1280x720", 5.0, 1.0)]


def test_delivered_bitrate_maps_to_nearest_rung() -> None:
    segs = p1203.build_input(ticks([5800.0, 6150.0, 9000.0]))["I13"]["segments"]
    assert [(s["bitrate"], s["duration"]) for s in segs] == [(6000, 2.0), (10000, 1.0)]


def test_consecutive_stall_seconds_merge_into_one_event_at_media_time() -> None:
    # 2 s playing, a 2.5 s stall spread over 3 samples, 2 s playing
    r = p1203.build_input(ticks([800.0] * 7, [0.0, 0.0, 1.0, 2.0, 2.5, 2.5, 2.5]))
    assert r["I23"]["stalling"] == [[2.0, 2.5]]
    (seg,) = r["I13"]["segments"]
    assert seg["duration"] == pytest.approx(7 - 2.5)


def test_separate_stalls_and_noise_below_threshold() -> None:
    cum = [0.0, 0.5, 0.5, 0.52, 0.52, 1.52]   # 0.5 s stall, 0.02 s noise, 1.0 s stall
    r = p1203.build_input(ticks([400.0] * 6, cum))
    assert r["I23"]["stalling"] == [[1.0, 0.5], [4.5, 1.0]]
    assert r["I13"]["segments"][0]["duration"] == pytest.approx(6 - 1.5)


def test_samples_without_a_rendition_play_no_media() -> None:
    segs = p1203.build_input(ticks([0.0, 1500.0, 1500.0]))["I13"]["segments"]
    assert [(s["start"], s["duration"]) for s in segs] == [(0.0, 2.0)]


def test_o46_feeds_the_built_report_to_the_reference_model(monkeypatch: pytest.MonkeyPatch) -> None:
    seen = {}

    class Fake:
        def __init__(self, report: dict) -> None:
            seen["report"] = report

        def calculate_complete(self) -> dict:
            return {"O46": 3.7}

    monkeypatch.setitem(sys.modules, "itu_p1203", types.SimpleNamespace(P1203Standalone=Fake))
    t = ticks([3000.0] * 10)
    assert p1203.o46(t) == 3.7
    assert seen["report"] == p1203.build_input(t)


def test_o46_fails_loudly_without_the_package(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(sys.modules, "itu_p1203", None)
    with pytest.raises(SystemExit, match="amendment 2"):
        p1203.o46(ticks([3000.0]))


def test_publication_scorer_reports_p1203(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """End to end: fcabr_v22 gets a higher O46 than every baseline on every recording."""
    pytest.importorskip("scipy")

    class Fake:
        def __init__(self, report: dict) -> None:
            self.kbps = report["I13"]["segments"][0]["bitrate"]

        def calculate_complete(self) -> dict:
            return {"O46": 1.0 + self.kbps / 4000.0}

    monkeypatch.setitem(sys.modules, "itu_p1203", types.SimpleNamespace(P1203Standalone=Fake))
    import scripts_score_browser_publication as pub
    from scripts_score_browser_gps import ALGOS

    res = tmp_path / "res"
    res.mkdir()
    nets = ["3G", "3G", "4G", "4G", "5G", "5G"]
    (tmp_path / "man.json").write_text(json.dumps(
        [{"seed": s, "network": n, "recording": f"rec{s}"} for s, n in enumerate(nets)]))
    for s in range(len(nets)):
        for rnd in (1, 2):
            for a in ALGOS:
                kbps = 16000.0 if a == "fcabr_v22" else 3000.0 + 100 * (s + rnd)
                run = {"summary": {"duration_sec": 240, "mean_delivered_bitrate": kbps, "samples": 240},
                       "results": [{"delivered_bitrate": kbps, "algorithm_target_bitrate": kbps,
                                    "total_stall_duration_s": 0.0}] * 240}
                (res / f"R{rnd}_{a}_real_pub_seed{s}.json").write_text(json.dumps(run))
    monkeypatch.setattr(sys, "argv", ["x", str(res), str(tmp_path / "man.json"), str(tmp_path / "out")])
    pub.main()
    md = (tmp_path / "out.md").read_text()
    sec = md.split("ITU-T P.1203 mode 0 overall MOS O46")[1]
    assert "| fcabr_v22 | 5.0000 |" in sec
    assert "6/0" in sec
    assert json.loads((tmp_path / "out.json").read_text())["runs"][0]["p1203"] > 1.0
