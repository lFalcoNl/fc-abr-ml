"""V4 probe analysis on synthetic sessions: frame-size transitions decide which rule (time-weighted / strict) matches what was on screen."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "pipeline" / "r14" / "metrics")]
import v4_probe as V  # noqa: E402

R = V.res_map(json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()))


def session():
    c = lambda t, i, r: {"type": "segment_loaded", "t": t, "index": i, "rung": r, "bytes": 1000, "media_duration_s": 2.0}   # noqa: E731
    ev = [{"type": "play_request", "t": 0}, {"type": "first_frame", "t": 0.0}, {"type": "playing", "t": 0.0},
          c(100, 0, 1), c(500, 1, 1), c(3000, 1, 5),          # segment 1 (media 2-4 s): rung 1 (640x266), replaced at media 3.0 s by rung 5 (1280x534)
          c(1500, 2, 5), c(2500, 3, 5), {"type": "session_end", "t": 8000.0, "media_time_s": 8.0}]
    return ev


def frames(switch_mt):
    return [{"t": 0, "mt": 0.0, "w": 640, "h": 266, "pf": 1}, {"t": 1, "mt": switch_mt, "w": 1280, "h": 534, "pf": 2}]


def test_time_weighted_wins_when_replacement_shows_mid_segment():
    s = V.analyse_session(session(), frames(3.0), R)
    assert s["contested"] == 1 and s["replacements_resolution_changing"] == 1
    assert s["agree"]["tw"] > s["agree"]["strict"] and s["agree"]["tw"] >= s["agree"]["lastdl"] - 1
    assert abs(s["delays_s"][0] - 0.0) < 0.1


def test_strict_wins_when_replacement_shows_only_at_next_boundary():
    s = V.analyse_session(session(), frames(4.0), R)
    assert s["agree"]["strict"] > s["agree"]["tw"]
    assert abs(s["delays_s"][0] - 1.0) < 0.1                 # first new-size frame one second after the arrival (media 3.0 -> 4.0)


def test_no_frames_none():
    assert V.analyse_session(session(), [], R) is None
