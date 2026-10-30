"""R12's rule (abr.eval.abandon12): with up_max 0 it is R11's rule; its step port decides and refetches as the simulator.

    cd abr_v2 && python -m pytest ../realplayer12/tests/test_abandon12_parity.py -q

On TRAIN-select windows (open data) under physics v5, with r10b's seeds and their trigger networks and thresholds:
1. ``fetch_learned12`` with ``up_max = 0`` returns exactly ``fetch_learned11``'s fetch at every download;
2. ``Learned12`` fed what a real player measures abandons at the same second as ``fetch_learned12`` and answers the
   same refetch rung; 3. the real player's controller (``realplayer12/control``) answers that rung for r12a.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))


def _setup(seed: int):  # type: ignore[no-untyped-def]
    import puffer6
    import r10
    from abr.policy.stallnet import StallNet
    specs = r10.ml_specs(json.loads((ROOT / "pipeline" / "p10_specs" / "cand_r10b.json").read_text()),
                         "learned10:0.2,0,0.5", "c")
    spec = specs[f"ml_s{seed}"]
    return puffer6.load("train6", list(range(8000, 8020))), spec, float(spec["abandon_threshold"]), \
        lambda: StallNet(str(ROOT / spec["abandon_net"]))


@pytest.mark.parametrize("seed", [0, 3])
def test_up_max_0_is_r11s_rule(seed: int) -> None:
    import r10
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon9 import use
    from abr.eval.abandon11 import fetch_learned11
    from abr.eval.abandon12 import fetch_learned12
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    wins, spec, thr, net = _setup(seed)
    lad, sc = Config().ladder, sim_config(True)
    n = 0
    for w in wins:
        pol = r10.build(spec)
        old = fetch_learned11(pol, net(), thr * 1.5, 0.0, 0.5, math.inf, 1.0, 1.0, 1)
        new = fetch_learned12(pol, net(), thr * 1.5, 0.0, 0.5, math.inf, 1.0, 1.0, 4.0, 1.0, 0)

        def rule(*a, old=old, new=new):  # type: ignore[no-untyped-def]
            nonlocal n
            f, g = old(*a), new(*a)
            assert f == g
            n += 1
            return f
        with use(penalized(rule, 0.5)):
            simulate(pol, w, lad, sc)
    assert n > 500, n


@pytest.mark.parametrize("seed,keep_s,hist", [(1, 4.0, 1.0), (4, 6.0, 0.8)])
def test_the_port_refetches_as_the_simulator(seed: int, keep_s: float, hist: float) -> None:
    import r10
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon import _deliver
    from abr.eval.abandon9 import use
    from abr.eval.abandon12 import Learned12, fetch_learned12
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    wins, spec, thr, net = _setup(seed)
    lad, sc = Config().ladder, sim_config(True)
    n = ab = up = 0
    for w in wins:
        pol = r10.build(spec)
        inner = fetch_learned12(pol, net(), thr, 0.0, 0.5, math.inf, 1.0, 1.0, keep_s, hist, 99)
        port = Learned12(pol, net(), thr, 0.0, 0.5, math.inf, 1.0, 1.0, keep_s, hist, 99)

        def rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap,  # type: ignore[no-untyped-def]
                 inner=inner, port=port):
            nonlocal n, ab, up
            f = inner(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            port.start(rung, sizes, seg_s, buffer_s, playing)
            end, _, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
            at, r, k = None, None, 1.0
            while t0 + k < end:
                r = port.check(k, _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)[1], rtt_s)
                if r is not None:
                    at = k
                    break
                k += 1.0
            assert (f.abandoned, f.wasted_s if f.abandoned else None) == (at is not None, at)
            if f.abandoned:
                assert f.rung == r
                ab += 1
                up += int(r > 0)
            n += 1
            return f
        with use(penalized(rule, 0.5)):
            simulate(pol, w, lad, sc)
    assert n > 500, n
    assert ab > 0, ab


def test_control_answers_the_rung() -> None:
    sys.path.insert(0, str(ROOT / "realplayer12"))
    import control
    assert "r12a_s0" in control.dev_names()
    ms = control.MeasuredSession("r12a_s0")
    from abr.eval.abandon12 import Learned12
    assert isinstance(ms.abandon, Learned12)
