"""ablate15: classical stand-ins for the learned components of the ML planner (R14 W3 ablation levers; LEDGER 488475f3 'ablation').  Development only.

Every lever replaces ONE learned component and nothing else; all default off (not present in the normalised lever dict) = bit-identical to the cell without it.

  ab_hm      the capacity forecaster (quantile net, ``inner._fc``) -> harmonic mean of the last 5 measured per-segment throughputs (dash.js / MPC style).
             Throughput = rcabr6.transfer_goodputs (size / (download time - RTT), the quantity the net's own features are built from; the planner adds the RTT
             itself: ``rtt + size / rate``).  HM = 5 / sum(1/g_i) over the last min(5, n) downloads of the session (``inner._hist``).
             Output: the table the planner expects, (15 quantile rows, 12 horizons) of log(rate / lvl) with lvl the level of ``features6`` of the same history,
             so rates = exp(table) * lvl = HM * m_row, flat over the horizons (HM held for the whole 48 s grid).
               ab_hm = 1       'point': m = 1.0 in every row (every quantile row = HM; the chance filter, the P10 curve and the DP see a deterministic forecast)
               ab_hm = 'spread' fixed multiplicative spread: m(tau) = interp(tau, [0.05, 0.5, 0.95], [0.6, 1.0, 1.2]) (P05 = 0.6x, P50 = 1.0x, P95 = 1.2x,
                                constant outside [0.05, 0.95], linear in tau between: P10 = 0.644x)
             Applies to every consumer of ``inner._fc`` (planner, srch scenarios).  rq (quantile recalibration) has nothing to recalibrate: refused with ab_hm.
  ab_nottp   TTP net off: ``cfg.ttp_mix = 0`` (RCABR9Config validation bypassed on a copy of the config), the download time is the capacity forecast alone.
             No-op for srch (srch never reads the TTP net): refused there.
  ab_nostall the planner's stall classifier (``inner._clf``, the stall_net behind the p_stall <= stall_cap filter, the stall_p0 price and chance_eps) -> a buffer check:
             P(stall of rung r) = 1 if rtt + size_r / rate_P10 > start buffer else 0, where rate_P10 = the planner's own per-segment rate of the P10 row of the (possibly
             recalibrated / HM) forecast for the next segment (``RCABR9._segment_rates``[P10, 0]), size_r the next segment's size at rung r (incl. any lever's
             augmentation: the classifier's own input), start buffer = min(buffer, cap - segment) (the buffer a download starts with after the full-buffer wait).
             Inputs are read back from the classifier's input matrix (``stall_inputs``) and the forecast of the same decision (tapped from ``inner._fc``).  Because the
             values are {0, 1} the cap filter (<= 0.002) forbids exactly the rungs whose P10 download outlasts the buffer (the lowest rung stays allowed, planner rule)
             and the stall_p0 price only applies to them.  The ABANDONMENT trigger net (abandon_net, a StallNet too) is a different component: ab_a1.  No-op for srch: refused.
  ab_a1      the learned abandonment rule (abandon11.Learned11 / fetch_learned11) -> the player rule A1 (abr.eval.abandon.fetch_a1): Candidate15.fetch_rule is None
             (the simulator then uses fetch_a1 + physics v5 cost, exactly as for every non-ML arm), Candidate15.stepwise_abandon() is None (the browser keeps dash.js'
             own AbandonRequestsRule).  Does not combine with ab_ts / ab_g (they tune the learned rule).
  ab_all     all four together (srch: ab_hm + ab_a1 only, the other two do not exist in srch).

All wrapper objects hold the policy's ``inner`` and read its ``_hist`` at call time (the History is replaced on reset()).
"""
from __future__ import annotations

import copy
import math
from typing import Any

import numpy as np

SPREAD_TAUS = (0.05, 0.5, 0.95)
SPREAD_MULT = (0.6, 1.0, 1.2)
N_HM = 5
N_PAST = 8                    # rcabr6.N_PAST: index of log(lvl/1000) in a features6 vector is 2 * N_PAST


def hm_rows(taus: np.ndarray, mode: Any) -> np.ndarray:
    """Per-row multiplier m of the harmonic mean for the quantile levels ``taus``."""
    if mode == "spread":
        return np.interp(np.asarray(taus, float), SPREAD_TAUS, SPREAD_MULT)
    return np.ones(len(taus))


def harmonic_mean(gp: list[float], n: int = N_HM) -> float:
    g = [max(float(x), 1e-9) for x in gp[-n:]]
    return len(g) / sum(1.0 / x for x in g)


class HMForecaster:
    """Drop-in for the planner's forecaster callable: feats -> (15, 12) log relative capacity table of the harmonic mean (module docstring)."""

    def __init__(self, inner: Any, mode: Any) -> None:
        from abr.policy.rcabr6 import TAUS6
        self.inner, self.mode = inner, mode
        self.mult = hm_rows(TAUS6, mode)
        self.n_cols = len(inner._grid)

    def __call__(self, feats: Any) -> Any:
        from abr.policy.rcabr6 import features6, transfer_goodputs
        h = self.inner._hist
        gp = transfer_goodputs(h.sizes_kbit, h.dls_s, h.rtts_ms)
        _, lvl = features6(h.sizes_kbit, h.dls_s, h.rtts_ms, context=True)
        hm = harmonic_mean(gp) if gp else lvl
        col = np.log(self.mult * hm / lvl)
        return np.repeat(col[:, None], self.n_cols, axis=1).astype(np.float32)


class FcTap:
    """Records the (sorted) output of the forecaster of the current decision (for the buffer-check stall stand-in); otherwise transparent."""

    def __init__(self, fc: Any) -> None:
        self.fc = fc
        self.table: Any = None

    def __getattr__(self, a: str) -> Any:
        if a in ("fc", "table"):
            raise AttributeError(a)
        return getattr(self.fc, a)

    def __call__(self, feats: Any) -> Any:
        out = self.fc(feats)
        self.table = np.sort(np.asarray(out, float), axis=0)
        return out


class BufferCheckStall:
    """Replaces ``inner._clf``: ``prob(x)`` = 1.0 where the P10-forecast download of the rung's next segment outlasts the start buffer, else 0.0.  ``last`` as the
    r6common Tap (the planner's own p_stall per rung)."""

    def __init__(self, inner: Any, tap: FcTap) -> None:
        from abr.policy.rcabr6 import TAUS6
        self.inner, self.tap = inner, tap
        self.i10 = int(np.flatnonzero(np.isclose(TAUS6, 0.1))[0])
        self.last: Any = None

    def prob(self, x: Any, *a: Any, **k: Any) -> Any:
        from abr.policy.rcabr9 import RCABR9
        inner, lad = self.inner, self.inner._lad
        x = np.asarray(x, float)
        lvl = 1000.0 * math.exp(x[0, 2 * N_PAST])
        start = float(x[0, -4]) * 10.0
        rtt_s = float(x[0, -1]) * 100.0 / 1000.0
        size = np.exp(x[:, -3]) * lvl * lad.segment_duration_s
        rates = np.exp(self.tap.table) * lvl
        r10 = float(RCABR9._segment_rates(inner, rates)[self.i10, 0])     # the planner's own per-segment rate (pure: no side effect, unlike RCABR10's override)
        p = (rtt_s + size / r10 > start).astype(np.float64)
        self.last = p
        return p


def install_stall_check(inner: Any) -> None:
    """Tap the forecaster and replace the stall classifier (call AFTER any other wrapper of inner._fc so the tap sees the final table)."""
    tap = FcTap(inner._fc)
    inner._fc = tap
    inner._clf = BufferCheckStall(inner, tap)


def install_hm(inner: Any, mode: Any) -> None:
    inner._fc = HMForecaster(inner, mode)


def install_nottp(inner: Any) -> None:
    cfg = copy.copy(inner.cfg)
    object.__setattr__(cfg, "ttp_mix", 0.0)       # RCABR9Config.__post_init__ requires ttp_mix > 0; the planner itself only multiplies by it
    inner.cfg = cfg
