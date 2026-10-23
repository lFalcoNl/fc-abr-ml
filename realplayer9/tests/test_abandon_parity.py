"""Parity: the step-function port of PREREG9's abandonment rule decides exactly as the simulator's fetch_learned.

    cd abr_v2 && python -m pytest ../realplayer9/tests/test_abandon_parity.py -q

Plays the frozen candidate's five seeds (``gate9.candidate_specs``) on TRAIN-select windows (open data) in the
simulator. At every download, the simulator's own rule (``fetch_learned``) decides; alongside, ``abandon_rt.Learned``
is fed what a real player would measure (the kbit delivered by each whole second, the request's time to first byte)
and must abandon at the same second, or not at all.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))


def _windows(n: int) -> list:
    import puffer6
    return puffer6.load("train6", list(range(8000, 8000 + n)))


@pytest.mark.parametrize("seed", range(5))
def test_the_port_abandons_exactly_when_the_simulator_does(seed: int) -> None:
    """Every download of seed ``seed`` on 25 TRAIN-select windows: same abandonment, same second."""
    import gate9
    import r9
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon import _deliver
    from abr.eval.abandon9 import use
    from abr.eval.abandon_rt import Learned
    from abr.eval.simulator import simulate
    from abr.policy.stallnet import StallNet
    spec = gate9.candidate_specs()[f"ml_s{seed}"]
    threshold = float(spec.get("abandon_threshold", spec["abandon"][1][0]))
    _, fallback, margin = spec["abandon"][1]
    lad, sc = Config().ladder, sim_config(True)
    checked = abandoned = 0
    for w in _windows(25):
        pol = r9.build(spec)
        port = Learned(pol, StallNet(str(ROOT / spec["abandon_net"])), threshold, fallback, margin)
        inner = pol.fetch_rule

        def rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap,  # type: ignore[no-untyped-def]
                 inner=inner, port=port, name=w.name):
            nonlocal checked, abandoned
            f = inner(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            port.start(rung, sizes, seg_s, buffer_s, playing)
            end, _, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
            at, k = None, 1.0
            while t0 + k < end:
                got = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)[1]
                if port.check(k, got, rtt_s):
                    at = k
                    break
                k += 1.0
            assert (f.abandoned, f.wasted_s if f.abandoned else None) == (at is not None, at), (name, t0, rung)
            checked += 1
            abandoned += int(f.abandoned)
            return f

        with use(rule):
            simulate(pol, w, lad, sc)
    assert checked > 1000 and abandoned > 5, (checked, abandoned)
