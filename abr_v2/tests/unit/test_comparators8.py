"""PREREG8 comparators (audit 2026-10-20, findings A1-A3): each test fails on the PREREG4-7 planner and passes here."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

from abr.config import Config
from abr.policy.base import State
from abr.policy.comparators8 import MPC8, TTPMPC8, plan_first
from abr.policy.ttp_mpc import BIN_TIMES, N_BINS, N_FEAT, TTPMPCPolicy, TTPNet

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "pipeline"))

LAD = Config().ladder
NR = LAD.n_rungs
FULL = LAD.buffer_cap_s - LAD.segment_duration_s          # buffer at the start of a download after the wait


def _nets(n: int = 2) -> list[TTPNet]:
    w = [np.zeros((N_FEAT, 4), np.float32), np.zeros((4, N_BINS), np.float32)]
    b = [np.zeros(4, np.float32), np.zeros(N_BINS, np.float32)]
    return [TTPNet(np.zeros(N_FEAT, np.float32), np.ones(N_FEAT, np.float32), w, b) for _ in range(n)]


def _probs(top_bins: dict[int, float], horizon: int = 1) -> np.ndarray:
    """(horizon, rungs, bins): rungs below the top download in bin 0; the top rung's mass is ``top_bins``."""
    p = np.zeros((horizon, NR, N_BINS))
    p[:, :-1, 0] = 1.0
    for k, v in top_bins.items():
        p[:, -1, k] = v
    return p


def _state(buffer_s: float, tp_kbps: float, last_rung: int = NR - 1) -> State:
    ahead = tuple(tuple(r * LAD.segment_duration_s for r in LAD.bitrates_kbps) for _ in range(8))
    return State(buffer_s=buffer_s, last_rung=last_rung, throughput_kbps=tp_kbps, throughput_history_kbps=(tp_kbps,) * 5,
                 rtt_ms=40.0, lcb_kbps=0.0, playing=True, size_history_kbit=(4000.0,) * 5,
                 download_history_s=(1.0,) * 5, sizes_ahead_kbit=ahead)


def test_a1_the_planner_value_does_not_depend_on_buffer_above_cap_minus_segment() -> None:
    """After the full-buffer wait every download starts at cap - segment, so 15 s and 11 s plan the same."""
    rng = np.random.default_rng(0)
    p = rng.dirichlet(np.ones(N_BINS), size=(3, NR))
    times = np.broadcast_to(BIN_TIMES, (NR, N_BINS))
    steps = [(times, p[h]) for h in range(3)]
    q = np.asarray(LAD.bitrates_kbps) / 1000.0
    v_full = plan_first(steps, q, LAD, LAD.buffer_cap_s, 3, 16.0, 0.25)
    v_wait = plan_first(steps, q, LAD, FULL, 3, 16.0, 0.25)
    assert np.allclose(v_full, v_wait, atol=1e-6)


def test_a1_mpc_prices_the_wait_the_old_mpc_does_not() -> None:
    """The top rung downloads in 12 s; at a 14.5 s buffer the download starts at 11 s and stalls 1 s."""
    from common import mpc_policy
    tp = LAD.bitrates_kbps[-1] * LAD.segment_duration_s / 12.0
    st = _state(14.5, tp)
    assert mpc_policy(LAD, 1).decide(st) == NR - 1                    # the old planner sees no stall
    assert MPC8(LAD, horizon=1).decide(st) < NR - 1                   # the corrected one does


def test_a1_mpc8_equals_the_old_mpc_below_the_wait() -> None:
    from common import mpc_policy
    for buf in (2.0, 5.5, 9.0, FULL - 0.1):
        for tp in (900.0, 4000.0, 15000.0, 40000.0):
            for last in (0, 4, NR - 1):
                st = _state(buf, tp, last)
                assert MPC8(LAD, horizon=3).decide(st) == mpc_policy(LAD, 3).decide(st)


def test_a2_the_open_bin_is_priced_at_its_training_mean() -> None:
    """20% of the top rung's mass in the open bin: at 11 s it costs nothing at an 11 s buffer, at 40 s it costs a lot."""
    p = _probs({0: 0.8, N_BINS - 1: 0.2})
    old = TTPMPCPolicy(LAD, _nets(), horizon=1)
    new = TTPMPC8(LAD, _nets(), horizon=1, tail_s=40.0)
    assert old._plan(p, FULL, NR - 1) == NR - 1
    assert new._plan(p, FULL, NR - 1) < NR - 1


def test_ttp_mpc8_without_tail_equals_the_old_planner_below_the_wait() -> None:
    rng = np.random.default_rng(1)
    old, new = TTPMPCPolicy(LAD, _nets(3), horizon=3), TTPMPC8(LAD, _nets(3), horizon=3)
    for _ in range(40):
        p = rng.dirichlet(np.ones(N_BINS) * 0.3, size=(3, NR))
        buf, last = float(rng.uniform(0.0, FULL - 0.3)), int(rng.integers(0, NR))
        assert new._plan(p, buf, last) == old._plan(p, buf, last)


def test_a3_the_stall_weight_is_a_setting() -> None:
    """A larger planning stall weight turns a risky top-rung choice down."""
    p = _probs({0: 0.9, 18: 0.1})                                      # 10% chance of a 9.25 s download
    lo, hi = TTPMPC8(LAD, _nets(), horizon=1, mu=4.0), TTPMPC8(LAD, _nets(), horizon=1, mu=64.0)
    assert lo._plan(p, 6.0, NR - 1) == NR - 1
    assert hi._plan(p, 6.0, NR - 1) < NR - 1
