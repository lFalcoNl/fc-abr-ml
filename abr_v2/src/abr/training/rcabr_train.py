"""Training data for RC-ABR 5's forecaster under physics v4 (PREREG4 Phase 2).

``bank_v4`` runs behaviour policies on TRAIN traces through the exact physics-v4 rollout of
``abr.eval.simulator.simulate`` (a test pins the two together: same rungs, same rebuffers) and records, at every
consulted decision, the causal forecaster features and the per-second capacity future relative to the
reference level. Each situation carries its trace index, so validation can hold out whole traces.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, Config, LadderConfig
from abr.data.traces import Trace
from abr.eval.simulator import PlayerState, _sample_at, build_state, n_segments_for, player_step
from abr.policy.lcb import ConformalLCB
from abr.policy.lookahead import FUTURE_S, causal_features


@dataclass
class Bank:
    """Forecaster training situations."""

    x: NDArray[Any]          # (n, d) causal features
    fut: NDArray[Any]        # (n, FUTURE_S) future per-second capacity / reference level
    group: NDArray[Any]      # (n,) trace index (for the grouped validation split)


def rollout_v4(policy: Any, trace: Trace, ladder: LadderConfig, window: int = 10,
               on_decision: Any = None) -> tuple[list[int], list[float]]:
    """The physics-v4 rollout of ``simulate`` (forced lowest first chunk, v4 states), with a decision hook.

    ``on_decision(ps, state)`` is called before each consulted decision. Returns (rungs, rebuffers).
    """
    ps = PlayerState(lcb=ConformalLCB(Config().policy.step_delta))
    policy.reset()
    rungs, rebuf = [], []
    for k in range(n_segments_for(trace, ladder)):
        if k == 0:
            rung = 0
        else:
            state = build_state(ps, _sample_at(trace, ps.t_s), window, None, "v4", ladder)
            if on_decision is not None:
                on_decision(ps, state)
            rung = max(0, min(ladder.n_rungs - 1, int(policy.decide(state))))
        step = player_step(ps, trace, ladder, rung)
        rungs.append(rung)
        rebuf.append(step.rebuffer_s)
    return rungs, rebuf


def bank_v4(traces: Sequence[Trace], ladder: LadderConfig, behaviours: Sequence[Any], use_rtt: bool = False,
            first_group: int = 0) -> Bank:
    """Run every behaviour on every trace; record (features, relative capacity future) at each decision."""
    xs: list[NDArray[Any]] = []
    fs: list[NDArray[Any]] = []
    gs: list[int] = []
    for g, tr in enumerate(traces):
        bw = np.asarray([s.bandwidth_kbps for s in tr.samples], dtype=np.float32)
        n = len(bw)
        for pol in behaviours:
            rtts: list[float] = []

            def record(ps: PlayerState, state: Any, bw: NDArray[Any] = bw, n: int = n,
                       rtts: list[float] = rtts, g: int = g) -> None:
                rtts.append(state.rtt_ms)
                hist = [x for x in state.throughput_history_kbps if x > 0]
                f, lvl = causal_features(hist, rtts, use_rtt)
                idx = np.arange(int(ps.t_s), int(ps.t_s) + FUTURE_S)
                idx = idx % n if REAL_TIME_PLAYBACK else np.minimum(idx, n - 1)
                xs.append(f)
                fs.append(bw[idx] / lvl)
                gs.append(first_group + g)

            rollout_v4(pol, tr, ladder, on_decision=record)
    return Bank(np.stack(xs), np.stack(fs).astype(np.float32), np.asarray(gs, dtype=np.int64))
