"""RC-ABR 8: RC-ABR 6 (``abr.policy.rcabr6``, locked) with Part B changes of PREREG8, each a setting.

RC-ABR 6 stays unchanged because sealed results were scored with it. Changes here:

* ``tail_s``: the open last bin of the ML's own transmission-time predictor (>= 10 s) is priced at its
  conditional mean in that predictor's training data, as audit finding A2 does for TTP-MPC. RC-ABR 6 priced
  it at 11 s.
"""
from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK
from abr.policy.base import State
from abr.policy.rcabr6 import RCABR6


class RCABR8(RCABR6):
    """RC-ABR 6 with the Part B settings above."""

    def __init__(self, *args: Any, tail_s: float | None = None, **kw: Any) -> None:
        super().__init__(*args, **kw)
        from abr.policy.ttp_mpc import BIN_TIMES
        self._times = BIN_TIMES.copy()
        if tail_s is not None:
            self._times[-1] = float(tail_s)

    def _dp_mix(self, rates: NDArray[Any], state: State, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        """``RCABR6._dp_mix`` with the TTP atoms at ``self._times``."""
        from abr.policy.ttp_mpc import history_features, with_size
        lad, cfg = self._lad, self.cfg
        seg, cap, mu = lad.segment_duration_s, lad.buffer_cap_s, cfg.stall_weight
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        step_rates = self.segment_rates(rates)
        rtt = state.rtt_ms / 1000.0
        hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                              min(rtts) if rtts else state.rtt_ms)
        start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid
        sw = np.abs(self._q[None, :] - self._q[:, None])
        value = np.zeros((nb, nr))
        b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
        assert self._ttp is not None
        for h in range(cfg.horizon - 1, -1, -1):
            size = sizes[min(h, len(sizes) - 1)]
            net = self._ttp[min(h, len(self._ttp) - 1)]
            p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))
            expected = np.empty((nb, nr))
            for r in range(nr):
                times = np.concatenate([rtt + size[r] / step_rates[:, h], self._times])
                probs = np.concatenate([(1.0 - cfg.ttp_mix) * self._w, cfg.ttp_mix * p_ttp[r]])
                stall = np.maximum(0.0, times[None, :] - start[:, None])
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - times[None, :]) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                expected[:, r] = ((self._q[r] - mu * stall + value[ni, r]) * probs[None, :]).sum(axis=1)
            q_val = expected[:, None, :] - sw[None, :, :]
            value = q_val.max(axis=2)
            if h == 0:
                return np.asarray(q_val[b0, state.last_rung])
        raise AssertionError("horizon >= 1")
