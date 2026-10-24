"""Parity: fed the simulator's own measurements, MeasuredSession decides and abandons exactly as the simulator.

    cd abr_v2 && python -m pytest ../realplayer9/tests/test_control_parity.py -q

Runs every controller of RP9 (PREREG9's frozen ML seeds and comparators) on TRAIN-select windows (open data)
through ``simulate`` (with the controller's own abandonment rule, as PREREG9 scores it) and through a loop that
replays each download into a MeasuredSession, and requires identical rung sequences. For an ML seed, the session's
own abandonment rule is also fed each download's progress as a player measures it (the kbit received by each whole
second, the request's time to first byte) and must abandon exactly where the simulator did.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "realplayer9"))

from control import (  # noqa: E402
    COMPARATORS,
    Download,
    MeasuredSession,
    dev_names,
    make_policy,
    policy_names,
)


def _windows(n: int) -> list:
    import puffer6
    return puffer6.load("train6", list(range(8000, 8000 + n)))


def _progress_abandons(ms: MeasuredSession, trace, ps, lad) -> bool:  # type: ignore[no-untyped-def]
    """Feed the session's rule the progress of the download ``player_step`` is about to make; whether it abandoned.

    As the player does: after the decision the request waits while the buffer is too full for one more segment,
    then the rule hears the kbit received by each whole second of the download until it ends.
    """
    from abr.config import REAL_TIME_PLAYBACK
    from abr.eval.abandon import _deliver
    from abr.eval.simulator import _sample_at
    assert REAL_TIME_PLAYBACK                               # physics v4: the player idles while the buffer is full
    rung, sizes, _ = ms._request
    wait = max(0.0, ps.buffer_s + lad.segment_duration_s - lad.buffer_cap_s) if ps.playing else 0.0
    t0, buffer_s = ps.t_s + wait, ps.buffer_s - wait
    rtt_s = _sample_at(trace, t0).rtt_ms / 1000.0
    end = _deliver(trace, t0, sizes[rung], rtt_s, REAL_TIME_PLAYBACK)[0]
    k = 1.0
    while t0 + k < end:
        if ms.check(k, _deliver(trace, t0, sizes[rung], rtt_s, REAL_TIME_PLAYBACK, stop_at=t0 + k)[1], rtt_s, buffer_s):
            return True
        k += 1.0
    return False


@pytest.mark.parametrize("name", policy_names() + dev_names())
def test_decisions_match_simulator(name: str) -> None:
    """Same rungs as ``simulate`` on every window; for an ML seed, the same abandonments, download by download."""
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon9 import use
    from abr.eval.simulator import PlayerState, n_segments_for, player_step, simulate
    lad, sc = Config().ladder, sim_config(True)
    checked = abandoned = 0
    for w in _windows(3 if name in COMPARATORS else 25):
        pol = make_policy(name)
        with use(pol.fetch_rule):
            want = simulate(pol, w, lad, sc).rungs
        ms, ps, got = MeasuredSession(name), PlayerState(), []
        for _ in range(n_segments_for(w, lad)):
            rung = ms.decide(ps.buffer_s, ps.playing)
            expect = None
            if ms.checking:
                expect = _progress_abandons(ms, w, ps, lad)
            n_before = len(ps.dl_history)
            with use(ms.policy.fetch_rule):                 # the simulator's own rule, on the session's controller
                st = player_step(ps, w, lad, rung, True)
            if expect is not None:
                assert st.abandoned == expect, f"{name} on {w.name}, segment {len(got)}"
                checked += 1
                abandoned += int(expect)
            else:
                assert not st.abandoned or ms.rule == "a1", f"{name} on {w.name}: abandoned an unchecked download"
            got.append(st.rung)
            assert len(ps.dl_history) == n_before + 1
            ms.record(Download(st.rung, ps.size_history[-1], ps.dl_history[-1],
                               ps.size_history[-1] / st.measured_tp_kbps, ps.last_rtt_ms, st.abandoned))
        assert tuple(got) == want, f"{name} on {w.name}"
    if name not in COMPARATORS:                       # PREREG9's seeds abandon more often than r10b's (stall10)
        assert checked > 1000 and abandoned > (5 if name.startswith("ml_") else 3), (checked, abandoned)
    else:
        assert checked == 0
