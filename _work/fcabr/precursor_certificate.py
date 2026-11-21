"""
precursor_certificate.py -- FC-ABR policy driven by the precursor-aware LCB.

Reuses the PoC's proven buffer-reachability certificate (certificate.py) but with
one honest refinement: because the precursor LCB predicts effective *channel*
goodput (RTT excluded, an exogenous, policy-independent label), the download-time
model adds RTT explicitly instead of folding it into throughput:

        dl(r, n) = size_bits(r, n) / bw_LCB  +  rtt_UB

Lemma (extends certificate.py's Ф0 lemma; same proof structure).
    If, over the horizon, the realised channel goodput g_n >= bw_LCB AND the
    realised RTT rtt_n <= rtt_UB for all n in [0,H), then
        dl_n^true = size/g_n + rtt_n <= size/bw_LCB + rtt_UB = dl_n^cert,
    so the certified worst-case buffer trajectory (largest admissible dl, hence
    smallest admissible buffer) lower-bounds the true buffer; if it never touches
    zero, neither does the true one -> zero rebuffering. QED.

The two premises are exactly what the calibrated LCB (throughput coverage
>= 1-delta) and the conservative rtt_UB deliver; their joint empirical
violation rate is the soundness check reported by the evaluator.
"""

from __future__ import annotations

import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_PENSIEVE_DIR = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for _p in (_HERE, _PENSIEVE_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import A_DIM, SEGMENT_DURATION_S, BUFFER_THRESH_S  # noqa: E402


def certified_safe_set_rtt(b0: float,
                           bw_lcb_bps: float | None,
                           rtt_ub_s: float,
                           size_bits_horizon: np.ndarray,
                           horizon: int,
                           seg: float = SEGMENT_DURATION_S,
                           b_max: float = BUFFER_THRESH_S) -> np.ndarray:
    """Boolean (A_DIM,) mask: rungs certified never-stall over the horizon.

    Identical worst-case recursion to certificate.certified_safe_set, but the
    per-chunk download time is size/bw_lcb + rtt_ub (RTT added explicitly). Cold
    start (bw_lcb None) certifies only rung 0.
    """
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
        ok = True
        for n in range(horizon):
            col = min(n, size_bits_horizon.shape[1] - 1)
            dl = size_bits_horizon[r, col] / bw_lcb_bps + rtt_ub_s
            if dl > b + eps:
                ok = False
                break
            b = min(b_max, max(0.0, b - dl) + seg)
        safe[r] = ok
    return safe


class PrecursorFCABRPolicy:
    """FC-ABR: pick the highest rung certified never-stall under the
    precursor-aware LCB, with a smoothness up-cap. Down-shifts are never capped
    (a shrinking certificate is a safety signal obeyed immediately).

    Consumes obs['tel'] (from PrecursorEnv) to drive the LCB. Calling convention
    matches the sim: __call__(state, obs, last_quality) -> int rung, plus reset().
    """

    def __init__(self, video_sizes: np.ndarray, lcb, horizon: int = 5,
                 smooth: bool = True, max_up: int = 1):
        self.size_bits = np.asarray(video_sizes, dtype=np.float64) * 8.0
        self.n_chunks = self.size_bits.shape[1]
        self.lcb = lcb
        self.horizon = int(horizon)
        self.smooth = bool(smooth)
        self.max_up = int(max_up)
        self.reset()

    def reset(self):
        if hasattr(self.lcb, "reset"):
            self.lcb.reset()
        self.i = 0
        self.log: list = []

    def _horizon_sizes(self, start_idx: int) -> np.ndarray:
        idx = [(start_idx + n) % self.n_chunks for n in range(self.horizon)]
        return self.size_bits[:, idx]

    def __call__(self, state, obs, last_quality: int) -> int:
        tel = obs.get("tel") if isinstance(obs, dict) else None
        if tel is not None and obs.get("delay", 0.0) > 0.0:
            self.lcb.observe(tel)
            self.i += 1

        bw_lcb = self.lcb.lcb()
        rtt_ub = self.lcb.rtt_ub() if hasattr(self.lcb, "rtt_ub") else 0.0
        b0 = float(obs["buffer"])
        sizes_h = self._horizon_sizes(self.i)
        safe = certified_safe_set_rtt(b0, bw_lcb, rtt_ub, sizes_h, self.horizon)
        safe_rungs = np.nonzero(safe)[0]
        top = int(safe_rungs.max()) if safe_rungs.size else 0

        chosen = top
        if self.smooth and top > last_quality + self.max_up:
            chosen = last_quality + self.max_up

        self.log.append({
            "i": self.i,
            "buffer_before": b0,
            "bw_lcb_bps": float(bw_lcb) if bw_lcb is not None else None,
            "rtt_ub_s": float(rtt_ub),
            "certified_top": top,
            "safe_set_size": int(safe_rungs.size),
            "chosen": int(chosen),
            "last_quality": int(last_quality),
        })
        return int(chosen)


if __name__ == "__main__":
    # sanity: with a generous bw_lcb + tiny rtt, high rungs certify; starve -> not.
    sizes = np.zeros((A_DIM, 1))
    sizes[3, 0] = 4.0e6 / 8.0  # 4 Mbit chunk in BYTES
    s = certified_safe_set_rtt(b0=SEGMENT_DURATION_S, bw_lcb_bps=2.0e6,
                               rtt_ub_s=0.04, size_bits_horizon=sizes[:, 0] * 8.0,
                               horizon=5)
    assert s[3], "sustainable rung should certify"
    s2 = certified_safe_set_rtt(b0=SEGMENT_DURATION_S, bw_lcb_bps=0.5e6,
                                rtt_ub_s=0.04, size_bits_horizon=sizes[:, 0] * 8.0,
                                horizon=5)
    assert not s2[3], "starved rung must not certify"
    print("precursor_certificate self-test PASS")
