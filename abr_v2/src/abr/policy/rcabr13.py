"""RC-ABR 13 (research step R13): RC-ABR 10 with an SSIM-aware planning objective.

RC-ABR 10's planner maximises the expected linear QoE over its horizon: per segment, quality in Mb/s minus the stall
price times the stall, minus the size of each bitrate change. RC-ABR 13 adds Puffer's quality terms to every planned
segment h at rung r: ``ssim_w`` x SSIM_dB(r, segment k + h) and, for each change, ``ssim_var_w`` x |SSIM_dB(next) -
SSIM_dB(last)|, with the study's per-segment SSIM table (pipeline/p13/ssim_ladder.json, the same table Fugu plans
with). Everything else (forecasts, stall classifier, chance filter, stall price, abandonment rule) is RC-ABR 10's.

The object is an RC-ABR 10 whose class is switched in place (``upgrade``), so references held by its abandonment rule
stay valid. The segment index k is counted from the decisions (decide is called for every segment after the first).
"""
from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK
from abr.policy.base import State
from abr.policy.rcabr10 import RCABR10
from abr.policy.ttp_mpc import history_features, with_size


def upgrade(pol: Any, ssim_db: list[list[float]], ssim_w: float, ssim_var_w: float, max_up: int = 0,
            max_up_after: int = 0, after_n: int = 0) -> Any:
    """Turn a built RC-ABR 10 into RC-ABR 13 in place.

    ``max_up`` (0: off): a rung more than max_up above the last one is not allowed (graded recovery);
    ``max_up_after`` / ``after_n``: the same cap only for the ``after_n`` segments after a drop of 3 or more rungs
    (an abandonment's refetch, or a planned fall)."""
    pol.__class__ = RCABR13
    pol._ssim = np.asarray(ssim_db, dtype=np.float64)
    pol._ssim_w, pol._ssim_var_w = float(ssim_w), float(ssim_var_w)
    pol._max_up, pol._max_up_after, pol._after_n = int(max_up), int(max_up_after), int(after_n)
    pol._since_drop, pol._prev_last = 10**6, None
    pol._k = 0
    pol._name = "rcabr13"
    return pol


class RCABR13(RCABR10):
    def reset(self) -> None:
        super().reset()
        self._k = 0
        self._since_drop, self._prev_last = 10**6, None

    def decide(self, state: State) -> int:
        self._k += 1                                  # segment being chosen (segment 0 is the lowest rung)
        if self._prev_last is not None and state.last_rung <= self._prev_last - 3:
            self._since_drop = 0
        else:
            self._since_drop += 1
        scores = self.scores(state)
        if scores is None:
            r = 0
        else:
            cap = self._lad.n_rungs
            if self._max_up:
                cap = min(cap, state.last_rung + self._max_up + 1)
            if self._max_up_after and self._since_drop < self._after_n:
                cap = min(cap, state.last_rung + self._max_up_after + 1)
            scores = np.where(np.arange(len(scores)) < cap, scores, -np.inf)
            r = int(np.argmax(scores)) if np.isfinite(scores).any() else 0
        self._prev_last = state.last_rung
        return r

    def _sq(self, seg: int) -> NDArray[Any]:
        return self._ssim[:, seg % self._ssim.shape[1]]

    def _plan(self, step_rates: NDArray[Any], state: State, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        """RC-ABR 9's backward induction with the SSIM terms added to each segment's value and each change."""
        lad, cfg = self._lad, self.cfg
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        mu = cfg.stall_weight_after if self._cautious else cfg.stall_weight
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid
        rtt = state.rtt_ms / 1000.0
        hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                              min(rtts) if rtts else state.rtt_ms)
        base_sw = cfg.switch_weight * np.abs(self._q[None, :] - self._q[:, None])     # (last, next)
        b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
        value = np.zeros((nb, nr))
        k = self._k
        for h in range(cfg.horizon - 1, -1, -1):
            size = sizes[min(h, len(sizes) - 1)]
            net = self._ttp[min(h, len(self._ttp) - 1)]
            p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))
            s_now = self._sq(k + h)
            s_prev = self._sq(k + h - 1)
            util = self._q + self._ssim_w * s_now                                        # (rungs,)
            switch = base_sw + self._ssim_var_w * np.abs(s_now[None, :] - s_prev[:, None])
            expected = np.empty((nb, nr))
            for r in range(nr):
                times = np.concatenate([rtt + size[r] / step_rates[:, h], self._times])
                probs = np.concatenate([(1.0 - cfg.ttp_mix) * self._w, cfg.ttp_mix * p_ttp[r]])
                stall = np.maximum(0.0, times[None, :] - start[:, None])
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - times[None, :]) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                expected[:, r] = ((util[r] - mu * stall + value[ni, r]) * probs[None, :]).sum(axis=1)
            q_val = expected[:, None, :] - switch[None, :, :]
            value = q_val.max(axis=2)
            if h == 0:
                return np.asarray(q_val[b0, state.last_rung])
        raise AssertionError("horizon >= 1")
