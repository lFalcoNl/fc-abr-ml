"""
Reference ABR policies inside the chunk simulator.

These exist for ONE purpose: the convergence gate.  An undertrained Pensieve is a
straw man, so before the agent is accepted it must beat these two in-simulator at
Pensieve's own reward, reproducing the qualitative result Mao et al. published.

Both policies are held to the same information tier as the agent: buffer level,
measured throughput history, the bitrate ladder and the chunk-size map.  Neither
sees rtt / queue / jitter / loss telemetry, and neither sees the future trace.

BOLA      - port of the project's own frontend/public/abr/bolaPolicy.js, which is
            the canonical dash.js BolaBasic (Spiteri et al., INFOCOM 2016).
            Same objective, same anchors, same throughput safeguard, so the
            in-sim baseline is the same algorithm the browser runner uses.
RobustMPC - Yin et al., SIGCOMM 2015, as re-implemented in Pensieve's own
            comparison (sim/mpc.py): harmonic-mean predictor over the past 5
            chunks, discounted by the worst prediction error over the same
            window, then exhaustive 5-step lookahead on the linear QoE.
"""

from __future__ import annotations

import itertools
import numpy as np

from sim import (
    VIDEO_BIT_RATE_KBPS, A_DIM, SEGMENT_DURATION_S, BUFFER_THRESH_S,
    MU_REBUF, M_IN_K,
)


# --------------------------------------------------------------------------- #

class BolaSim:
    """dash.js BolaBasic, identical parameterisation to bolaPolicy.js."""

    def __init__(self, buf_low_s: float = SEGMENT_DURATION_S, buf_high_s: float = 12.0):
        levels = np.array(VIDEO_BIT_RATE_KBPS, dtype=np.float64)
        u = np.log(levels / levels[0]) + 1.0            # dash.js base-1 utility
        gp = (u[-1] - 1.0) / (buf_high_s / buf_low_s - 1.0)
        self.u, self.gp, self.vp = u, gp, buf_low_s / gp
        self.levels = levels
        self.tp_hist: list[float] = []
        self.history_limit = 8

    def reset(self):
        self.tp_hist = []

    @staticmethod
    def _harmonic(vals):
        f = [v for v in vals if v > 0]
        if not f:
            return 0.0
        return len(f) / sum(1.0 / v for v in f)

    def __call__(self, state, obs, last_quality: int) -> int:
        buffer_s = obs["buffer"]
        if obs["delay"] > 0:
            tp_kbps = obs["chunk_size"] * 8.0 / obs["delay"] / M_IN_K
            self.tp_hist.append(tp_kbps)
            if len(self.tp_hist) > self.history_limit:
                self.tp_hist.pop(0)

        score = (self.vp * (self.u - 1.0 + self.gp) - buffer_s) / self.levels
        best = int(np.argmax(score))

        # dash.js throughput safeguard at thin buffer
        safe_tp = self._harmonic(self.tp_hist)
        if safe_tp > 0:
            tp_safe = 0
            for q in range(A_DIM):
                if self.levels[q] <= safe_tp:
                    tp_safe = q
            if buffer_s < SEGMENT_DURATION_S:
                best = min(best, tp_safe)
        if buffer_s < 0.5:
            best = 0
        return best


# --------------------------------------------------------------------------- #

class RobustMpcSim:
    """RobustMPC with exhaustive H-step lookahead, vectorised over all sequences."""

    def __init__(self, video_sizes: np.ndarray, horizon: int = 5, err_window: int = 5):
        self.video_sizes = video_sizes
        self.horizon = horizon
        self.err_window = err_window
        self.combos = np.array(
            list(itertools.product(range(A_DIM), repeat=horizon)), dtype=np.int64
        )
        self.q_mbps = np.array(VIDEO_BIT_RATE_KBPS, dtype=np.float64) / M_IN_K
        self.reset()

    def reset(self):
        self.past_bw_kbps: list[float] = []
        self.past_errors: list[float] = []
        self.last_est_kbps: float | None = None
        self.chunk_idx = 0

    def __call__(self, state, obs, last_quality: int) -> int:
        if obs["delay"] > 0:
            measured = obs["chunk_size"] * 8.0 / obs["delay"] / M_IN_K   # kbps
            if self.last_est_kbps is not None and measured > 0:
                self.past_errors.append(abs(self.last_est_kbps - measured) / measured)
            self.past_bw_kbps.append(measured)
            self.chunk_idx += 1

        if not self.past_bw_kbps:
            return 0

        window = self.past_bw_kbps[-self.err_window:]
        harmonic = len(window) / sum(1.0 / max(v, 1e-6) for v in window)
        self.last_est_kbps = harmonic
        max_err = max(self.past_errors[-self.err_window:], default=0.0)
        future_kbps = harmonic / (1.0 + max_err)          # the "robust" discount
        future_bps = max(future_kbps * M_IN_K, 1.0)

        n_chunks = self.video_sizes.shape[1]
        n_combo = self.combos.shape[0]
        buffer = np.full(n_combo, obs["buffer"], dtype=np.float64)
        prev_q = np.full(n_combo, last_quality, dtype=np.int64)
        reward = np.zeros(n_combo, dtype=np.float64)
        remaining = obs["chunks_remaining"]

        for k in range(self.horizon):
            if k >= remaining:
                break
            q = self.combos[:, k]
            size_bits = self.video_sizes[q, (self.chunk_idx + k) % n_chunks] * 8.0
            dl = size_bits / future_bps
            rebuf = np.maximum(0.0, dl - buffer)
            buffer = np.minimum(
                np.maximum(0.0, buffer - dl) + SEGMENT_DURATION_S, BUFFER_THRESH_S
            )
            reward += (
                self.q_mbps[q]
                - MU_REBUF * rebuf
                - np.abs(self.q_mbps[q] - self.q_mbps[prev_q])
            )
            prev_q = q

        return int(self.combos[int(np.argmax(reward)), 0])


# --------------------------------------------------------------------------- #

class FixedSim:
    """Constant-rung control, useful for reading the reward scale."""

    def __init__(self, quality: int):
        self.quality = quality

    def reset(self):
        pass

    def __call__(self, state, obs, last_quality: int) -> int:
        return self.quality
