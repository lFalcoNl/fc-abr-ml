"""Physics v4 (PREREG4 section 3): each audit fix is pinned by a test."""
from __future__ import annotations

from dataclasses import replace

import pytest

from abr.config import LadderConfig
from abr.data.traces import Trace, TraceSample
from abr.eval.simulator import SimConfig, simulate
from abr.policy.base import State
from abr.policy.classics import RobustMPCPolicy


def _trace(bw: list[float], rtt: list[float] | None = None, name: str = "t") -> Trace:
    rtt = rtt or [50.0] * len(bw)
    return Trace(name=name, seed=0, samples=tuple(TraceSample(bandwidth_kbps=b, rtt_ms=r, queue_delay_ms=0.0,
                                                              jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                                                  for b, r in zip(bw, rtt)))


class Spy:
    """Records every state it is shown; always picks ``rung``."""

    def __init__(self, rung: int = 3) -> None:
        self.rung, self.states = rung, []

    @property
    def name(self) -> str:
        return "spy"

    def reset(self) -> None:
        self.states = []

    def decide(self, state: State) -> int:
        self.states.append(state)
        return self.rung


def test_first_segment_is_lowest_and_policy_not_consulted() -> None:
    lad = LadderConfig()
    spy = Spy()
    s = simulate(spy, _trace([20000.0] * 240), lad, SimConfig(physics="v4"))
    assert s.rungs[0] == 0
    assert len(spy.states) == s.n_segments - 1
    assert all(len(st.throughput_history_kbps) >= 1 for st in spy.states)


def test_no_oracle_capacity_in_first_consulted_state() -> None:
    # capacity at t = 0 is 50 Mb/s but the first chunk is tiny; the policy must see the MEASURED goodput
    lad = LadderConfig()
    spy = Spy()
    simulate(spy, _trace([50000.0] + [3000.0] * 239), lad, SimConfig(physics="v4"))
    first = spy.states[0]
    assert first.throughput_kbps == first.throughput_history_kbps[-1]
    assert first.throughput_kbps < 50000.0


def test_rtt_is_last_completed_download() -> None:
    from abr.eval.simulator import PlayerState, _sample_at, build_state, player_step
    lad = LadderConfig()
    tr = _trace([20000.0] * 240, [10.0] * 3 + [500.0] * 237)
    ps = PlayerState()
    player_step(ps, tr, lad, 0)                            # starts at t = 0 with RTT 10 ms
    while ps.t_s < 3.0:
        ps.t_s += 0.5                                      # the next request will start in the 500 ms region
    st = build_state(ps, _sample_at(tr, ps.t_s), 10, None, "v4", lad)
    assert _sample_at(tr, ps.t_s).rtt_ms == 500.0
    assert st.rtt_ms == 10.0                               # the completed download's, not the upcoming one's
    st3 = build_state(ps, _sample_at(tr, ps.t_s), 10, None, "v3", lad)
    assert st3.rtt_ms == 500.0                             # v3 kept for reproduction


def test_sizes_ahead_are_the_manifest_sizes() -> None:
    sizes = tuple(tuple(float(1000 * (r + 1) + j) for j in range(5)) for r in range(8))
    lad = replace(LadderConfig(), real_sizes=sizes)
    spy = Spy(rung=0)
    simulate(spy, _trace([20000.0] * 240), lad, SimConfig(physics="v4"))
    st = spy.states[0]                                     # decision for segment index 1
    assert st.sizes_ahead_kbit[0][2] == sizes[2][1]
    assert st.sizes_ahead_kbit[3][7] == sizes[7][4]
    assert st.size_history_kbit == (sizes[0][0],)


def test_mpc_plans_with_real_sizes() -> None:
    lad = LadderConfig()
    nominal = [r * lad.segment_duration_s for r in lad.bitrates_kbps]
    st = State(buffer_s=12.0, last_rung=5, throughput_kbps=9000.0, throughput_history_kbps=(9000.0,) * 5,
               rtt_ms=50.0, lcb_kbps=9000.0)
    heavy = replace(st, sizes_ahead_kbit=tuple(tuple(3.0 * x for x in nominal) for _ in range(8)),
                    size_history_kbit=(1.0,), download_history_s=(1.0,))
    assert RobustMPCPolicy(lad).decide(heavy) < RobustMPCPolicy(lad).decide(st)


def test_capped_download_and_wraparound_are_reported() -> None:
    lad = LadderConfig()
    s = simulate(Spy(rung=7), _trace([0.0] * 30 + [100.0] * 30), lad, SimConfig(physics="v4"))
    assert s.wrapped_s > 0.0
    s2 = simulate(Spy(rung=7), _trace([30000.0] * 2 + [0.0] * 700), lad, SimConfig(physics="v4"))
    assert s2.capped_downloads >= 1


def test_unknown_physics_rejected() -> None:
    with pytest.raises(ValueError):
        SimConfig(physics="v5")
