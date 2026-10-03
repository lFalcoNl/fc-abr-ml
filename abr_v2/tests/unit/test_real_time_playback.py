"""Real-time playback: a player cannot play video faster than wall-clock time passes.

Before this fix the simulator downloaded the next segment immediately even at a full buffer and
discarded the overflow, so a low-bitrate controller "played" a 236 s video in 25 to 64 s of trace
and never reached later outages. These tests pin the physical invariant and the legacy switch.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from abr.config import Config
from abr.data.traces import Trace, TraceSample
from abr.eval.simulator import PlayerState, _index, n_segments_for, player_step

SRC = Path(__file__).resolve().parents[2] / "src"


def _trace(kbps: list[float], name: str = "t") -> Trace:
    return Trace(name=name, seed=0, samples=tuple(
        TraceSample(bandwidth_kbps=k, rtt_ms=50.0, queue_delay_ms=0.0, jitter_ms=0.0,
                    packet_loss=0.0, cross_traffic=0.0) for k in kbps))


def _run(trace: Trace, rung: int):
    lad = Config().ladder
    ps = PlayerState()
    startup = 0.0
    n = n_segments_for(trace, lad)
    for _ in range(n):
        was = ps.playing
        st = player_step(ps, trace, lad, rung)
        if not was:
            startup += st.download_time_s
    return ps, n, startup, lad


def test_video_never_plays_faster_than_wall_clock():
    # 20 Mb/s link, lowest rung (0.2 Mb/s): the case the old simulator raced through
    ps, n, startup, lad = _run(_trace([20000.0] * 240), rung=0)
    played = n * lad.segment_duration_s - ps.buffer_s
    assert ps.t_s >= startup + played - 1e-6, (ps.t_s, startup, played)
    assert ps.buffer_s <= lad.buffer_cap_s + 1e-9


def test_session_reaches_a_late_outage():
    # good link for 120 s, then nothing usable: a cautious controller must live through it
    ps, n, _, lad = _run(_trace([20000.0] * 120 + [50.0] * 120), rung=0)
    assert ps.t_s > 150.0
    assert ps.cum_stall_s > 0.0


def test_video_leaves_room_for_startup_and_stalls():
    lad = Config().ladder
    n = n_segments_for(_trace([1000.0] * 240), lad)
    assert n * lad.segment_duration_s <= 240.0 - 39.0


def test_trace_continues_from_start_after_its_end():
    t = _trace([1.0, 2.0, 3.0])
    assert _index(t, 0.5) == 0 and _index(t, 3.2) == 0 and _index(t, 4.1) == 1


def test_legacy_switch_reproduces_old_behaviour():
    code = (
        "from abr.config import Config\n"
        "from abr.data.traces import Trace, TraceSample\n"
        "from abr.eval.simulator import PlayerState, n_segments_for, player_step\n"
        "lad = Config().ladder\n"
        "t = Trace(name='t', seed=0, samples=tuple(TraceSample(bandwidth_kbps=20000.0, rtt_ms=50.0,"
        " queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0) for _ in range(240)))\n"
        "ps = PlayerState(); n = n_segments_for(t, lad)\n"
        "[player_step(ps, t, lad, 0) for _ in range(n)]\n"
        "print(n, ps.t_s)\n")
    env = dict(os.environ, ABR_LEGACY_NO_WAIT="1", PYTHONPATH=str(SRC))
    out = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True,
                         check=True).stdout.split()
    n, wall = int(out[0]), float(out[1])
    assert n == 59                      # the old 240 s video
    assert wall < 59 * 4.004 / 2        # and the old race through it
