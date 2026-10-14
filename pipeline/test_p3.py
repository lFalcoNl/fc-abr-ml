"""Unit tests for the PREREG3 code on synthetic data (no Puffer data is read).

    cd abr_v2 && python -m pytest ../pipeline/test_p3.py -q
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

from metrics3 import DIRECTION, WIN_METRICS, metrics14  # noqa: E402
from puffer import chunks_of_day, session_windows  # noqa: E402


def _row(t_ns: int, sid: str, idx: str, ts: str, **kw) -> dict:  # type: ignore[no-untyped-def]
    return {"time (ns GMT)": str(t_ns), "session_id": sid, "index": idx, "video_ts": ts, **kw}


def test_chunks_join_on_session_index_and_ts_and_drop_bad_ones() -> None:
    sent = [_row(1_000_000_000, "s", "0", "1", size="125000", rtt="40000", delivery_rate="250000"),
            _row(2_000_000_000, "s", "0", "2", size="125000", rtt="40000", delivery_rate="250000"),
            _row(3_000_000_000, "s", "0", "3", size="125000", rtt="40000", delivery_rate="250000")]
    acked = [_row(1_500_000_000, "s", "0", "1"), _row(1_900_000_000, "s", "0", "2")]   # 2: negative, 3: none
    ch = chunks_of_day(sent, acked)
    assert list(ch) == ["s"] and len(ch["s"]) == 1
    t0, t1, size, rtt, rate = ch["s"][0]
    assert (t1 - t0) == 0.5 and size == 125000.0 and rtt == 40000.0 and rate == 250000.0


def test_capacity_rule_transfer_seconds_and_idle_seconds() -> None:
    # chunks every 4 s, each takes 1 s at 1000 kbit/s (125000 B); delivery_rate 500000 B/s = 4000 kbit/s
    ch = [(float(t), float(t) + 1.0, 125000.0, 40000.0, 500000.0) for t in range(0, 300, 4)]
    w = session_windows("s", ch)
    assert len(w) == 1 and w[0][0] == "puffer/s#0.0"
    cap, rtt = w[0][1], w[0][2]
    assert len(cap) == 240
    assert np.allclose(cap[0::4], 1000.0)          # seconds covered by a transfer: chunk throughput
    assert np.allclose(cap[1::4], 4000.0)          # idle seconds: last sent chunk's delivery rate
    assert np.allclose(rtt, 40.0)


def test_gap_over_10_s_splits_the_session() -> None:
    a = [(float(t), float(t) + 1.0, 125000.0, 40000.0, 500000.0) for t in range(0, 250, 4)]
    b = [(float(t), float(t) + 1.0, 125000.0, 40000.0, 500000.0) for t in range(270, 520, 4)]
    names = [x[0] for x in session_windows("s", a + b)]
    assert names == ["puffer/s#0.0", "puffer/s#1.0"]


class _Lad:
    bitrates_kbps = (200, 400, 800, 1500, 3000, 6000, 10000, 16000)
    segment_duration_s = 4.0


class _Sess:
    def __init__(self, rungs, rebuf, startup):  # type: ignore[no-untyped-def]
        self.rungs, self.rebuffer_s, self.startup_s, self.ladder = tuple(rungs), tuple(rebuf), startup, _Lad()


def test_metrics14_on_a_hand_computed_session(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    import abr.eval.extra_metrics as em
    monkeypatch.setattr(em, "session_metrics", lambda *a, **k: {"p1203_o46": 3.5})
    m = metrics14(_Sess([0, 6, 6, 7], [0.0, 2.0, 0.0, 1.0], 1.0))
    assert set(m) == set(DIRECTION) and len(WIN_METRICS) == 13
    rates = [0.2, 10.0, 10.0, 16.0]
    assert np.isclose(m["bitrate_mbps"], np.mean(rates))
    assert np.isclose(m["qoe_lin"], np.mean(rates) - (16 * 3.0 + 16 * 1.0) / 4 - (9.8 + 0 + 6) / 4)
    assert np.isclose(m["qoe_log"], np.mean(np.log(np.array(rates) / 0.2)) - (2.66 * 4.0) / 4
                      - (np.log(50) + 0 + np.log(1.6)) / 4)
    assert np.isclose(m["qoe_hd"], np.mean([1, 20, 20, 20]) - (8 * 4.0) / 4 - 19 / 4)
    assert m["top_share"] == 0.75 and m["stall_count"] == 2 and m["longest_stall_s"] == 2.0 and m["stalled"] == 1
    assert m["switches"] == 2 and np.isclose(m["switch_size_mbps"], (9.8 + 6.0) / 2)
    assert np.isclose(m["rebuffer_ratio"], 3.0 / (3.0 + 16.0)) and m["startup_s"] == 1.0 and m["p1203"] == 3.5


def test_gate3_passes_a_dominant_ml_and_fails_a_tie() -> None:
    from common import BASELINES
    from p3 import gate3
    rng = np.random.default_rng(0)

    def mrow(shift: float) -> dict:
        base = {k: float(rng.normal(5, 0.1)) for k in DIRECTION}
        ml = {k: base[k] + DIRECTION[k] * shift for k in DIRECTION}
        ml["startup_s"] = base["startup_s"]
        m = {b: dict(base) for b in BASELINES}
        m.update({f"ml_s{i}": dict(ml) for i in range(5)})
        return m

    win = [{"name": f"puffer/r{i}#0.0", "scenario": "L1", "m": mrow(1.0)} for i in range(60)]
    tie = [{"name": f"puffer/r{i}#0.0", "scenario": "L1", "m": mrow(0.0)} for i in range(60)]
    assert gate3(win, 0.05)["PASS"] and gate3(win, 0.05)["metrics_won"] == "13/13"
    assert not gate3(tie, 0.05)["PASS"]
