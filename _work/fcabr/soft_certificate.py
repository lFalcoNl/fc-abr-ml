"""
soft_certificate.py -- FC-ABR 2.0 U1: the soft bounded-rebuffer certificate.

Generalizes the hard stall-freedom certificate (precursor_certificate.py, buffer
never touches 0) to an operator rebuffer-time budget: a rung is certified iff its
certified worst-case accumulated stall over the horizon is at most tau seconds.
tau = 0 reproduces the hard certificate exactly (any underflow disqualifies).

Worst-case download and buffer recursion are identical to certificate.py:
    dl_n = size(r,n)/bw_LCB + rtt_UB
    stall_n = max(0, dl_n - b_n)                 (the worst-case underflow)
    b_{n+1} = min(b_max, max(0, b_n - dl_n) + seg)
Rung r certified iff sum_n stall_n <= tau.

Soundness (extends the Ф0 lemma): if realized goodput g_n >= bw_LCB and rtt_n <=
rtt_UB over the horizon, the true buffer dominates the certified worst-case one,
so the true accumulated stall is at most the certified one, at most tau. The
guarantee becomes P(session stall > tau within H | rung certified) <= delta,
a rebuffer-budget SLO of which stall-freedom (tau = 0) is the special case.
"""

from __future__ import annotations

import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_PEN = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for _p in (_HERE, _PEN):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import A_DIM, SEGMENT_DURATION_S, BUFFER_THRESH_S  # noqa: E402


def certified_safe_set_soft(b0, bw_lcb_bps, rtt_ub_s, size_bits_horizon, horizon,
                            tau=0.0, seg=SEGMENT_DURATION_S, b_max=BUFFER_THRESH_S):
    """Boolean (A_DIM,) mask: rungs whose certified worst-case horizon stall <= tau."""
    safe = np.zeros(A_DIM, dtype=bool)
    if bw_lcb_bps is None or bw_lcb_bps <= 0.0:
        safe[0] = True
        return safe
    size_bits_horizon = np.asarray(size_bits_horizon, dtype=np.float64)
    if size_bits_horizon.ndim == 1:
        size_bits_horizon = np.repeat(size_bits_horizon[:, None], horizon, axis=1)
    eps = 1e-9
    for r in range(A_DIM):
        b = float(b0)
        stall = 0.0
        ok = True
        for n in range(horizon):
            col = min(n, size_bits_horizon.shape[1] - 1)
            dl = size_bits_horizon[r, col] / bw_lcb_bps + rtt_ub_s
            if dl > b:
                stall += (dl - b)
                if stall > tau + eps:
                    ok = False
                    break
                b_after = 0.0
            else:
                b_after = b - dl
            b = min(b_max, b_after + seg)
        safe[r] = ok
    return safe


class SoftPrecursorFCABRPolicy:
    """FC-ABR 2.0: highest rung whose certified worst-case horizon stall <= tau,
    with the same smoothness up-cap as FC-ABR. tau = 0 == FC-ABR."""

    def __init__(self, video_sizes, lcb, horizon=5, smooth=True, max_up=1, tau=0.0):
        self.size_bits = np.asarray(video_sizes, dtype=np.float64) * 8.0
        self.n_chunks = self.size_bits.shape[1]
        self.lcb = lcb
        self.horizon = int(horizon)
        self.smooth = bool(smooth)
        self.max_up = int(max_up)
        self.tau = float(tau)
        self.reset()

    def reset(self):
        if hasattr(self.lcb, "reset"):
            self.lcb.reset()
        self.i = 0
        self.log = []

    def _horizon_sizes(self, start_idx):
        idx = [(start_idx + n) % self.n_chunks for n in range(self.horizon)]
        return self.size_bits[:, idx]

    def __call__(self, state, obs, last_quality):
        tel = obs.get("tel") if isinstance(obs, dict) else None
        if tel is not None and obs.get("delay", 0.0) > 0.0:
            self.lcb.observe(tel)
            self.i += 1
        bw_lcb = self.lcb.lcb()
        rtt_ub = self.lcb.rtt_ub() if hasattr(self.lcb, "rtt_ub") else 0.0
        b0 = float(obs["buffer"])
        sizes_h = self._horizon_sizes(self.i)
        safe = certified_safe_set_soft(b0, bw_lcb, rtt_ub, sizes_h, self.horizon, self.tau)
        safe_rungs = np.nonzero(safe)[0]
        top = int(safe_rungs.max()) if safe_rungs.size else 0
        chosen = top
        if self.smooth and top > last_quality + self.max_up:
            chosen = last_quality + self.max_up
        return int(chosen)


if __name__ == "__main__":
    from precursor_certificate import certified_safe_set_rtt
    sizes = np.zeros((A_DIM, 1))
    sizes[3, 0] = 4.0e6 / 8.0
    # tau=0 must equal the hard certificate
    hard = certified_safe_set_rtt(SEGMENT_DURATION_S, 0.5e6, 0.04, sizes[:, 0] * 8.0, 5)
    soft0 = certified_safe_set_soft(SEGMENT_DURATION_S, 0.5e6, 0.04, sizes[:, 0] * 8.0, 5, tau=0.0)
    assert np.array_equal(hard, soft0), "tau=0 must reproduce the hard certificate"
    # a positive budget admits at least as many rungs
    soft1 = certified_safe_set_soft(SEGMENT_DURATION_S, 0.5e6, 0.04, sizes[:, 0] * 8.0, 5, tau=1.0)
    assert soft1.sum() >= soft0.sum(), "a budget must not shrink the safe set"
    print("soft_certificate self-test PASS (tau=0 == hard; tau>0 monotone)")
