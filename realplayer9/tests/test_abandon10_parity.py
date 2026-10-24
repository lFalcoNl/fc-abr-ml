"""Parity: the step-function port of the drain-aware rule (abandon_rt.Learned10) decides exactly as fetch_learned10.

    cd abr_v2 && python -m pytest ../realplayer9/tests/test_abandon10_parity.py -q

As test_abandon_parity.py, for R10's rule: PREREG9's frozen candidate's five seeds with their trigger networks and
thresholds, the rule ``learned10`` (abr.eval.abandon10), on TRAIN-select windows (open data) under physics v5. At
every download the simulator's rule decides; alongside, ``Learned10`` is fed what a real player would measure and must
abandon at the same second, or not at all.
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
    import r10
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon import _deliver
    from abr.eval.abandon9 import use
    from abr.eval.abandon_rt import Learned10
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    from abr.policy.stallnet import StallNet
    spec = gate9.candidate_specs()[f"ml_s{seed}"]
    threshold = float(spec["abandon_threshold"])
    spec10 = {**spec, "abandon": ("learned10", (threshold, 0.0, 0.5))}
    lad, sc = Config().ladder, sim_config(True)
    checked = abandoned = 0
    for w in _windows(25):
        pol = r10.build(spec10)
        port = Learned10(pol, StallNet(str(ROOT / spec["abandon_net"])), threshold, 0.0, 0.5)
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

        with use(penalized(rule, 0.5)):
            simulate(pol, w, lad, sc)
    assert checked > 1000 and abandoned > 3, (checked, abandoned)
