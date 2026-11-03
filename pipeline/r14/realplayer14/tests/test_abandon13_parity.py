"""R13's graded refetch (abr.eval.abandon13): with frac 0 it is R11's rule; its step port names the same refetch rung.

    cd abr_v2 && python -m pytest ../realplayer14/tests/test_abandon13_parity.py -q

On TRAIN-select windows (open data) under physics v5 with r11c's seeds (cand13.specs("r11c")):
1. ``fetch_learned13`` with ``frac = 0`` returns exactly ``fetch_learned11``'s fetch at every download;
2. with ``frac = 0.7``, ``Learned13`` fed what a real player measures abandons at the same second as
   ``fetch_learned13`` and names the same refetch rung.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

import os
ROOT = Path(os.environ.get("FCABR_REPO") or Path(__file__).resolve().parents[2])
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))


def _setup(seed: int):  # type: ignore[no-untyped-def]
    import cand13
    import puffer6
    from abr.policy.stallnet import StallNet
    spec = cand13.specs("r11c")[f"ml_s{seed}"]
    ts, margin, fill, guard, min_k, smk, persist = spec["abandon"][1]
    args = (float(spec["abandon_threshold"]) * ts, margin, fill, guard, min_k, smk, int(persist))
    return puffer6.load("train6", list(range(8000, 8030))), spec, args, \
        lambda: StallNet(str(ROOT / spec["abandon_net"]))


@pytest.mark.parametrize("seed", [0, 2])
def test_frac_zero_is_r11s_rule(seed: int) -> None:
    import r11
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon9 import use
    from abr.eval.abandon11 import fetch_learned11
    from abr.eval.abandon13 import fetch_learned13
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    wins, spec, args, net = _setup(seed)
    n = 0
    for w in wins:
        pol = r11.build(spec)
        old, new = fetch_learned11(pol, net(), *args), fetch_learned13(pol, net(), *args, frac=0.0)

        def rule(*a, old=old, new=new):  # type: ignore[no-untyped-def]
            nonlocal n
            f = old(*a)
            assert f == new(*a)
            n += 1
            return f
        with use(penalized(rule, 0.5)):
            simulate(pol, w, Config().ladder, sim_config(True))
    assert n > 500, n


@pytest.mark.parametrize("seed", [1, 4])
def test_the_port_names_the_same_rung(seed: int) -> None:
    import r11
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon import _deliver
    from abr.eval.abandon9 import use
    from abr.eval.abandon13 import Learned13, fetch_learned13
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    wins, spec, args, net = _setup(seed)
    n = fired = 0
    for w in wins:
        pol = r11.build(spec)
        inner = fetch_learned13(pol, net(), *args, frac=0.7, refetch_margin_s=1.0)
        port = Learned13(pol, net(), *args, frac=0.7, refetch_margin_s=1.0)

        def rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap,  # type: ignore[no-untyped-def]
                 inner=inner, port=port):
            nonlocal n, fired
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
            if f.abandoned:
                fired += 1
                assert f.rung == port.refetch
            n += 1
            return f
        with use(penalized(rule, 0.5)):
            simulate(pol, w, Config().ladder, sim_config(True))
    assert n > 500, n
