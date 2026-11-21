"""Parity: fed the simulator's own measurements, MeasuredSession makes exactly the simulator's decisions.

    cd abr_v2 && python -m pytest ../realplayer/tests/test_control_parity.py -q

Runs every registered controller on TRAIN-select windows (open data) through ``simulate`` and through a loop that
replays each download into a MeasuredSession, and requires identical rung sequences.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "realplayer"))

from control import Download, MeasuredSession, make_policy, policy_names  # noqa: E402


def _windows(n: int = 3) -> list:
    import puffer4
    return puffer4.load("train", list(range(8000, 8000 + n)))


@pytest.mark.parametrize("name", policy_names())
def test_decisions_match_simulator(name: str) -> None:
    from abr.config import Config
    from abr.eval.simulator import PlayerState, n_segments_for, player_step, simulate
    from p4 import sim_config
    lad, sc = Config().ladder, sim_config(True)
    for w in _windows():
        want = simulate(make_policy(name), w, lad, sc).rungs
        ms, ps, got = MeasuredSession(make_policy(name)), PlayerState(), []
        for _ in range(n_segments_for(w, lad)):
            rung = ms.decide(ps.buffer_s, ps.playing)
            n_before = len(ps.dl_history)
            st = player_step(ps, w, lad, rung, True)
            got.append(st.rung)
            assert len(ps.dl_history) == n_before + 1
            ms.record(Download(st.rung, ps.size_history[-1], ps.dl_history[-1],
                               ps.size_history[-1] / st.measured_tp_kbps, ps.last_rtt_ms, st.abandoned))
        assert tuple(got) == want, f"{name} on {w.name}"
