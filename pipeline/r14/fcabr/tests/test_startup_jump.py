"""R19i / R19j (startup_jump) and R19h (startup_switch over r19d_f15): slow sessions unchanged; the offsets are restored after the decision; stacks are the composed variants."""

from __future__ import annotations

import random

from fcabr.state import Download, Observation
from fcabr.variants import named


def _run(name, scale, n=10, seed=1):
    ctl = named.build_named(seed, name)
    rng = random.Random(3)
    out, last, buf = [], ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps, rtt = scale * rng.uniform(0.8, 1.2), rng.uniform(10, 20)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        out.append(ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl))))
        last = out[-1]
    return ctl, out


def test_slow_session_unchanged() -> None:
    assert _run("r19i", 1500.0)[1] == _run("r19g_m0", 1500.0)[1]
    assert _run("r19j", 1500.0)[1] == _run("r19h", 1500.0)[1]


def test_offsets_restored_and_fast_session_runs() -> None:
    ctl, out = _run("r19i", 60000.0)
    assert len(ctl.batch.offsets) == 5  # jump 2: [0, -1, 1, -2, 2]
    assert out[0] >= 2


def test_stacks() -> None:
    assert type(named.build_named(0, "r19h")).__mro__[1].__name__ == "StartSwitchMixin" or "StartSwitch" in type(named.build_named(0, "r19h")).__name__
    ctl = named.build_named(0, "r19h")
    assert ctl.abandon.__class__.__name__ == "StartupAbandonRule"  # fix A is in the stack
    assert named.build_named(0, "r19j").abandon.__class__.__name__ == "StartupAbandonRule"
    assert named.build_named(0, "r19i").abandon.__class__.__name__ == "AbandonRule"  # no fix A
