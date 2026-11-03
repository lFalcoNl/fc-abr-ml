"""R11's rule (abr.eval.abandon11): with the guard off it is R10's rule; its step port decides as the simulator's.

    cd abr_v2 && python -m pytest ../realplayer11/tests/test_abandon11_parity.py -q

On TRAIN-select windows (open data) under physics v5, with r10b's seeds (p10_specs/cand_r10b.json) and their
trigger networks and thresholds:
1. ``fetch_learned11`` with ``guard_s = inf`` and ``min_k = 1`` returns exactly ``fetch_learned10``'s fetch at every
   download;
2. with a guard, later starts and persistence, ``Learned11`` fed what a real player measures abandons at the same second as
   ``fetch_learned11``, or not at all.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import pytest

import os
ROOT = Path(os.environ.get("FCABR_REPO") or Path(__file__).resolve().parents[2])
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
def test_without_the_guard_it_is_r10s_rule(seed: int) -> None:
    import r10
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon9 import use
    from abr.eval.abandon10 import fetch_learned10
    from abr.eval.abandon11 import fetch_learned11
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    wins, spec, thr, net = _setup(seed)
    lad, sc = Config().ladder, sim_config(True)
    n = ab = 0
    for w in wins:
        pol = r10.build(spec)
        old, new = fetch_learned10(pol, net(), thr, 0.0, 0.5), fetch_learned11(pol, net(), thr, 0.0, 0.5, math.inf, 1.0)

        def rule(*a, old=old, new=new):  # type: ignore[no-untyped-def]
            nonlocal n, ab
            f, g = old(*a), new(*a)
            assert f == g
            n += 1
            ab += int(f.abandoned)
            return f
        with use(penalized(rule, 0.5)):
            simulate(pol, w, lad, sc)
    assert n > 500, n


@pytest.mark.parametrize("seed,guard,min_k,steady_min_k,persist", [(1, 3.0, 2.0, 1.0, 1), (4, math.inf, 1.0, 3.0, 2)])
def test_the_port_abandons_when_the_simulator_does(seed: int, guard: float, min_k: float, steady_min_k: float,
                                                   persist: int) -> None:
    import r10
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon import _deliver
    from abr.eval.abandon9 import use
    from abr.eval.abandon11 import Learned11, fetch_learned11
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    wins, spec, thr, net = _setup(seed)
    lad, sc = Config().ladder, sim_config(True)
    n = 0
    for w in wins:
        pol = r10.build(spec)
        inner = fetch_learned11(pol, net(), thr, 0.0, 0.5, guard, min_k, steady_min_k, persist)
        port = Learned11(pol, net(), thr, 0.0, 0.5, guard, min_k, steady_min_k, persist)

        def rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap,  # type: ignore[no-untyped-def]
                 inner=inner, port=port):
            nonlocal n
            f = inner(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            port.start(rung, sizes, seg_s, buffer_s, playing)
            end, _, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
            at, k = None, 1.0
            while t0 + k < end:
                if port.check(k, _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)[1], rtt_s):
                    at = k
                    break
                k += 1.0
            assert (f.abandoned, f.wasted_s if f.abandoned else None) == (at is not None, at)
            n += 1
            return f
        with use(penalized(rule, 0.5)):
            simulate(pol, w, lad, sc)
    assert n > 500, n
