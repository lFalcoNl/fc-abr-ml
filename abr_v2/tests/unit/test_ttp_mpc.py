"""TTP-MPC (simulator-faithful Fugu approximation): binning, features, planner sanity, end-to-end run."""
from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.data.traces import Trace, TraceSample
from abr.eval.simulator import SimConfig, simulate
from abr.policy.base import State
from abr.policy.ttp_mpc import BIN_S, H_MAX, N_BINS, N_FEAT, TTPMPCPolicy, TTPNet, bin_of, history_features, with_size


def _flat_nets(probs: np.ndarray) -> list[TTPNet]:
    """Nets that ignore the input and return the given distribution."""
    w = [np.zeros((N_FEAT, 4)), np.zeros((4, 4)), np.zeros((4, N_BINS))]
    b = [np.zeros(4), np.zeros(4), np.log(np.maximum(probs, 1e-12))]
    return [TTPNet(np.zeros(N_FEAT), np.ones(N_FEAT), w, b) for _ in range(H_MAX)]


def test_bins() -> None:
    assert bin_of(0.0) == 0 and bin_of(0.49) == 0 and bin_of(0.5) == 1 and bin_of(9.9) == 19
    assert bin_of(10.0) == N_BINS - 1 and bin_of(100.0) == N_BINS - 1
    assert BIN_S == 0.5 and N_BINS == 21


def test_features_shape_and_causality() -> None:
    f = history_features([3000.0, 4000.0], [12000.0, 6000.0], 45.0, 40.0)
    assert f.shape == (N_FEAT - 1,)
    assert with_size(f, 24000.0).shape == (N_FEAT,)
    assert f[3 * 2] == 0.0          # third past slot empty: only two chunks seen


def test_planner_fast_link_goes_high_slow_link_goes_low() -> None:
    lad = Config().ladder
    pol = TTPMPCPolicy(lad, _flat_nets(np.full(N_BINS, 1.0 / N_BINS)))
    nr = lad.n_rungs
    fast = np.zeros((5, nr, N_BINS)); fast[:, :, 0] = 1.0              # every rung arrives within 0.5 s
    assert pol._plan(fast, 10.0, 3) == nr - 1
    # transmission time proportional to the chunk size on a 2 Mb/s link (size / 2 Mb/s, in 0.5 s bins)
    slow = np.zeros((5, nr, N_BINS))
    for r, kbps in enumerate(lad.bitrates_kbps):
        slow[:, r, bin_of(kbps * lad.segment_duration_s / 2000.0)] = 1.0
    choice = pol._plan(slow, 2.0, 3)                                    # 2 s of buffer: big chunks would stall
    assert lad.bitrates_kbps[choice] <= 2000


def test_end_to_end_run() -> None:
    lad = Config().ladder
    p = np.full(N_BINS, 1.0 / N_BINS)
    tr = Trace(name="t", seed=0, samples=tuple(TraceSample(bandwidth_kbps=4000.0, rtt_ms=45.0, queue_delay_ms=0.0,
                                                           jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                                               for _ in range(240)))
    s = simulate(TTPMPCPolicy(lad, _flat_nets(p)), tr, lad, SimConfig(policy=Config().policy))
    assert len(s.rungs) > 10 and all(0 <= r < lad.n_rungs for r in s.rungs)
