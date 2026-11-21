"""
certificate.py -- Feasibility-Certified ABR (FC-ABR) proof-of-concept core.

Implements the three pieces of _work/FC_ABR_PLAN.md section 2, in the SAME
chunk-level simulator used to gate Pensieve in Ф1
(_work/scopus/pensieve/sim.py):

  1. ThroughputLCB       - a calibrated empirical lower-confidence bound (LCB) on
                           per-chunk EFFECTIVE throughput over the recent window.
  2. certified_safe_set  - the formal core: a worst-case buffer-reachability
                           analysis that returns the CERTIFIED-SAFE SET of ladder
                           rungs -- rungs proven never to stall over a receding
                           horizon H as long as the true throughput stays >= LCB.
  3. FCABRPolicy         - picks the highest certified-safe rung (quality
                           maximisation *within* the certificate) with an
                           optional smoothness guard.

Information tier
----------------
Identical to Pensieve / BOLA / RobustMPC in this simulator: current buffer
level, the measured effective-throughput history, the bitrate ladder and the
chunk-size map. Throughput is measured as

        tp_eff = chunk_size_bits / total_delay        [bits/s]

so the fixed per-chunk RTT overhead is folded into the throughput sample exactly
as the agent observes it (the sim never exposes RTT/loss/queue separately). No
future trace is seen. This keeps FC-ABR at Pensieve's information tier, so any
win is a mechanism win and not an information win.

Soundness note on the RTT fold-in
----------------------------------
Because tp_eff is measured on the chunk just downloaded and then used to
size-scale the download time of a *candidate* rung as dl(r) = size(r)/tp_eff,
the fixed RTT term is implicitly scaled by size(r)/size(measured). When the
candidate rung is HIGHER than the measured one this INFLATES the RTT share and
so OVER-estimates the download time -> the certificate errs conservative (safe).
The LCB (a lower throughput quantile) adds a further safety margin. The residual
risk is measured directly as the empirical certificate-violation rate.

Formal lemma (Ф0)
-----------------
Let b0 be the current buffer (s), seg the segment duration (s), b_max the buffer
cap (s), and hold a single rung r over the horizon. Define the worst-case
trajectory under the throughput lower bound tp_LCB:

    dl        = size(r) / tp_LCB
    b_{n+1}   = min(b_max, max(0, b_n - dl) + seg),      n = 0 .. H-1

Rung r is CERTIFIED-SAFE iff dl <= b_n for every n in [0, H).  Claim: if the
realised throughput tp_n >= tp_LCB for all n in [0, H), then holding rung r
produces zero rebuffering over that horizon.

Proof. rebuf_n = max(0, dl_n^true - b_n^true) with dl_n^true =
size(r)/tp_n <= size(r)/tp_LCB = dl (throughput monotone -> download time
antitone). One step of the recursion, phi(b, d) = min(b_max, max(0, b - d) +
seg), is nondecreasing in b and nonincreasing in d, so induction from the
shared initial buffer gives b_n^true >= b_n for every n. Certification keeps
dl <= b_n, hence dl_n^true <= dl <= b_n <= b_n^true and every rebuf_n = 0. QED.
The full argument, with the induction written out, is Section 3.2 of the paper;
it is also checked empirically by the violation rate in evaluate_fcabr.py.
"""

from __future__ import annotations

import os
import sys

import numpy as np

# Reuse the exact Ф1 simulator constants so the certificate speaks the same
# units as the environment it is graded in.
_PENSIEVE_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "scopus", "pensieve",
)
if _PENSIEVE_DIR not in sys.path:
    sys.path.insert(0, _PENSIEVE_DIR)

from sim import (  # noqa: E402
    A_DIM,
    SEGMENT_DURATION_S,
    BUFFER_THRESH_S,
    VIDEO_BIT_RATE_KBPS,
    M_IN_K,
)


# --------------------------------------------------------------------------- #
# 1. Throughput lower-confidence bound
# --------------------------------------------------------------------------- #

class ThroughputLCB:
    """Calibrated empirical LCB on per-chunk effective throughput (bits/s).

    Estimators (all honest, all measured for coverage):

      * "quantile"  : the delta-quantile of the last K effective-throughput
                      samples. Coverage target 1 - delta. Cheapest defensible
                      LCB; np.quantile interpolates so it degrades gracefully for
                      small K.
      * "mean_std"  : mean - z * std of the last K samples (z = 1.2816 gives a
                      one-sided ~10% tail under normality). A parametric mirror
                      of the quantile estimator, useful when K is tiny.
      * "min"       : the window minimum (delta -> 0). Ultra-conservative
                      reference point for the sensitivity sweep.

    A per-sample multiplicative discount `margin` (<=1) can shave the estimate
    further; margin = 1.0 leaves the raw estimator untouched (default).
    """

    def __init__(self, window: int = 8, delta: float = 0.1,
                 method: str = "quantile", z: float = 1.2816,
                 margin: float = 1.0, floor_bps: float = 1e4):
        assert method in ("quantile", "mean_std", "min")
        self.window = int(window)
        self.delta = float(delta)
        self.method = method
        self.z = float(z)
        self.margin = float(margin)
        self.floor_bps = float(floor_bps)
        self.hist: list[float] = []

    def reset(self):
        self.hist = []

    def observe(self, chunk_size_bytes: float, delay_s: float):
        """Record the effective throughput of the chunk just downloaded."""
        if delay_s and delay_s > 0.0:
            tp = float(chunk_size_bytes) * 8.0 / float(delay_s)
            if tp > 0.0:
                self.hist.append(tp)
                if len(self.hist) > self.window:
                    self.hist.pop(0)

    def lcb(self) -> float | None:
        """Lower-confidence throughput bound in bits/s, or None on cold start."""
        if not self.hist:
            return None
        arr = np.asarray(self.hist, dtype=np.float64)
        if self.method == "quantile":
            est = float(np.quantile(arr, self.delta))
        elif self.method == "mean_std":
            est = float(arr.mean() - self.z * arr.std())
        else:  # "min"
            est = float(arr.min())
        est *= self.margin
        return max(self.floor_bps, est)

    def point(self) -> float | None:
        """Point (mean) throughput estimate in bits/s, for reporting."""
        if not self.hist:
            return None
        return float(np.mean(self.hist))


# --------------------------------------------------------------------------- #
# 2. Buffer-reachability certificate
# --------------------------------------------------------------------------- #

def certified_safe_set(b0: float,
                       tp_lcb_bps: float | None,
                       size_bits_horizon: np.ndarray,
                       horizon: int,
                       seg: float = SEGMENT_DURATION_S,
                       b_max: float = BUFFER_THRESH_S) -> np.ndarray:
    """Return a boolean array (A_DIM,): True where the rung is certified never-stall.

    Parameters
    ----------
    b0                : current buffer level (s).
    tp_lcb_bps        : throughput lower bound (bits/s), or None on cold start.
    size_bits_horizon : (A_DIM, horizon) chunk sizes in BITS for the upcoming
                        `horizon` chunks (column n = the (current+n)-th chunk).
                        A 1-D (A_DIM,) array is broadcast across the horizon.
    horizon           : number of future chunks H the certificate must cover.
    seg, b_max        : segment duration and buffer cap (s).

    The worst-case recursion holds a single rung r fixed and uses the LARGEST
    admissible download time dl_n = size(r,n)/tp_LCB (throughput at its lower
    bound). Rung r is certified iff dl_n <= b_n for every n in [0, H); the buffer
    then evolves b_{n+1} = min(b_max, max(0, b_n - dl_n) + seg).

    Cold start (tp_lcb None) certifies only rung 0 -- the safe floor -- so the
    policy always has a non-empty fallback and pays the minimal startup delay.

    The certified-safe set is always a prefix {0,1,...,r*} because download time
    is monotone increasing in the rung; the caller reads off r* as the top.
    """
    safe = np.zeros(A_DIM, dtype=bool)
    if tp_lcb_bps is None or tp_lcb_bps <= 0.0:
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
            dl = size_bits_horizon[r, min(n, size_bits_horizon.shape[1] - 1)] / tp_lcb_bps
            if dl > b + eps:                      # buffer would hit zero -> stall
                ok = False
                break
            b = min(b_max, max(0.0, b - dl) + seg)
        safe[r] = ok
    return safe


# --------------------------------------------------------------------------- #
# 3. FC-ABR policy
# --------------------------------------------------------------------------- #

class FCABRPolicy:
    """Feasibility-certified ABR.

    Every tick: refresh the throughput LCB from the chunk just downloaded,
    compute the certified-safe set over horizon H, and play the HIGHEST certified
    rung (quality maximisation within the certificate). An optional smoothness
    guard caps the per-chunk UP-shift (down-shifts are never capped -- shrinking
    the certificate is a safety signal that must be obeyed immediately).

    Matches the sim's policy calling convention: __call__(state, obs, last_quality)
    -> int rung, plus reset(). Records a per-chunk decision log for the soundness
    and coverage analysis in evaluate_fcabr.py.
    """

    def __init__(self, video_sizes: np.ndarray,
                 delta: float = 0.1, window: int = 8, horizon: int = 5,
                 method: str = "quantile", margin: float = 1.0,
                 smooth: bool = True, max_up: int = 1):
        self.video_sizes = np.asarray(video_sizes, dtype=np.float64)   # bytes
        self.size_bits = self.video_sizes * 8.0
        self.n_chunks = self.video_sizes.shape[1]
        self.horizon = int(horizon)
        self.smooth = bool(smooth)
        self.max_up = int(max_up)
        self.lcb = ThroughputLCB(window=window, delta=delta,
                                 method=method, margin=margin)
        self.reset()

    def reset(self):
        self.lcb.reset()
        self.i = 0                 # index of the chunk about to be requested
        self.log: list[dict] = []

    def _horizon_sizes(self, start_idx: int) -> np.ndarray:
        idx = [(start_idx + n) % self.n_chunks for n in range(self.horizon)]
        return self.size_bits[:, idx]           # (A_DIM, horizon)

    def __call__(self, state, obs, last_quality: int) -> int:
        # Fold the chunk just downloaded into the throughput history.
        if obs["delay"] and obs["delay"] > 0.0:
            self.lcb.observe(obs["chunk_size"], obs["delay"])
            self.i += 1

        tp_lcb = self.lcb.lcb()
        b0 = float(obs["buffer"])
        sizes_h = self._horizon_sizes(self.i)
        safe = certified_safe_set(b0, tp_lcb, sizes_h, self.horizon)
        safe_rungs = np.nonzero(safe)[0]
        top = int(safe_rungs.max()) if safe_rungs.size else 0

        chosen = top
        if self.smooth and top > last_quality + self.max_up:
            # last_quality + max_up < top, and the safe set is a prefix, so the
            # capped rung is still certified. Down-shifts pass through unclamped.
            chosen = last_quality + self.max_up

        self.log.append({
            "i": self.i,
            "buffer_before": b0,
            "tp_lcb_bps": float(tp_lcb) if tp_lcb is not None else None,
            "tp_point_bps": self.lcb.point(),
            "certified_top": top,
            "safe_set_size": int(safe_rungs.size),
            "chosen": int(chosen),
            "last_quality": int(last_quality),
        })
        return int(chosen)


# --------------------------------------------------------------------------- #
# Convenience: bitrate helpers (kept local so this module stands alone)
# --------------------------------------------------------------------------- #

LADDER_MBPS = np.asarray(VIDEO_BIT_RATE_KBPS, dtype=np.float64) / M_IN_K


if __name__ == "__main__":
    # Tiny self-test of the certificate recursion against hand arithmetic.
    seg = SEGMENT_DURATION_S
    # One rung, chunk = 4.0 Mbit, tp = 1.0 Mbit/s -> dl = 4.0 s < seg -> sustainable.
    sizes = np.zeros((A_DIM, 1))
    sizes[3, 0] = 4.0e6         # BITS for a 4.0 Mbit chunk
    safe = certified_safe_set(b0=0.0 + seg, tp_lcb_bps=1.0e6,
                              size_bits_horizon=sizes[:, 0], horizon=5)
    # dl = 4.0 s <= b0 = 4.004 s at n=0; b1 = 4.004 - 4.0 + 4.004 = 4.008 -> grows.
    assert safe[3], "sustainable rung should be certified"
    # Now starve it: tp = 0.5 Mbit/s -> dl = 8.0 s > 4.004 buffer -> unsafe.
    safe2 = certified_safe_set(b0=seg, tp_lcb_bps=0.5e6,
                               size_bits_horizon=sizes[:, 0], horizon=5)
    assert not safe2[3], "starved rung must not be certified"
    print("certificate.py self-test PASS")
