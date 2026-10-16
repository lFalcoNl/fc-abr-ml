"""Real-world competitors (policy/realworld.py) against hand-computed decisions."""

from __future__ import annotations

from abr.config import Config
from abr.policy.base import State
from abr.policy.realworld import BBA0Policy, DynamicPolicy, FestivePolicy, HlsJsPolicy

LAD = Config().ladder   # 200, 400, 800, 1500, 3000, 6000, 10000, 16000 kbps


def _st(buf: float, last: int, hist: tuple[float, ...]) -> State:
    return State(buffer_s=buf, last_rung=last, throughput_kbps=hist[-1] if hist else 0.0,
                 throughput_history_kbps=hist, rtt_ms=50.0, lcb_kbps=0.0, playing=True)


def test_bba0_reservoir_cushion_and_crossing_rule() -> None:
    p = BBA0Policy(LAD)                       # reservoir 5.625 s, cushion 7.875 s
    assert p.decide(_st(5.0, 4, ())) == 0     # inside the reservoir
    assert p.decide(_st(14.0, 0, ())) == 7    # above reservoir + cushion
    # buffer 9 s: f = 200 + 15800 * (9 - 5.625) / 7.875 = 6971 kbps
    assert p.decide(_st(9.0, 3, ())) == 5     # f >= rate+ (3000): highest rung strictly below f -> 6000
    assert p.decide(_st(9.0, 5, ())) == 5     # between rate- (3000) and rate+ (10000): stay


def test_dynamic_switches_with_hysteresis() -> None:
    p = DynamicPolicy(LAD)
    p.reset()
    h = (2000.0,) * 5                         # throughput rule: 0.9 * 2000 = 1800 -> rung 3
    assert p.decide(_st(4.0, 3, h)) == 3
    p.decide(_st(11.0, 3, h))                 # crosses 10 s: BOLA mode (capped by the same throughput)
    assert p._use_bola
    p.decide(_st(7.0, 3, h))                  # between 5 and 10: stays in BOLA
    assert p._use_bola
    p.decide(_st(4.0, 3, h))                  # below 5: back to throughput
    assert not p._use_bola


def test_hlsjs_factors() -> None:
    p = HlsJsPolicy(LAD)
    p.reset()
    # steady 2000 kbps: estimate 2000; up factor 0.7 -> 1400 -> rung 2; factor 0.95 -> 1900 -> rung 3
    assert p.decide(_st(10.0, 3, (2000.0,) * 6)) == 3     # keeps rung 3 (supported at 0.95)
    q = HlsJsPolicy(LAD)
    q.reset()
    assert q.decide(_st(10.0, 1, (2000.0,) * 6)) == 2     # from rung 1 it may only climb to 0.7 x est


def test_festive_gradual_up_and_immediate_down() -> None:
    p = FestivePolicy(LAD)
    p.reset()
    assert p.decide(_st(10.0, 3, (1000.0,) * 5)) == 2     # 0.85 * 1000 < 1500: down one level
    q = FestivePolicy(LAD)
    q.reset()
    assert q.decide(_st(10.0, 1, (5000.0,) * 5)) == 1     # rich link, but must stay 2 segments on level 1


def test_festive_climbs_on_a_fast_link() -> None:
    """Amendment P3-1: with the paper's efficiency target (the reference rung) FESTIVE leaves the lowest rung."""
    from abr.config import LadderConfig
    from abr.data.traces import Trace, TraceSample
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.realworld import FestivePolicy

    lad = LadderConfig()
    tr = Trace(name="c", seed=0, samples=tuple(TraceSample(bandwidth_kbps=20000.0, rtt_ms=40.0, queue_delay_ms=0.0,
                                                           jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                                               for _ in range(240)))
    s = simulate(FestivePolicy(lad), tr, lad, SimConfig(physics="v4"))
    assert s.rungs[-1] == lad.n_rungs - 1 and sum(s.rebuffer_s) == 0.0
