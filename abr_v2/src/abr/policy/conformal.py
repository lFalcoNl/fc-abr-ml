"""Finite-sample split-conformal quantile index, shared by every bound in the system.

Both the classical bound (``policy/lcb.py``) and the learned bound
(``policy/neural.py``) subtract an empirical quantile of recent over-prediction
residuals. They previously computed that quantile two different ways, and both
ways were wrong in the same direction, so the correction is centralised here
and mirrored in the browser by ``features/codegen_js.py``'s sibling constant.

The rule. Given ``n`` exchangeable residuals ``R_(1) <= ... <= R_(n)``, the
one-sided split-conformal bound at level ``1 - delta`` subtracts the
``ceil((n + 1) * (1 - delta))``-th order statistic. That index exists only when

    ceil((n + 1) * (1 - delta)) <= n,  i.e.  n >= (1 - delta) / delta,

so below ``min_calibration(delta)`` samples NO finite-sample ``1 - delta``
bound exists at all and the caller must say so rather than return a number
that looks calibrated.

What was wrong before. The code used ``ceil(n * (1 - delta)) - 1`` (0-based),
which is one order statistic too small at essentially every ``n``: at
delta = 0.2 and n = 50 it took the 40th residual where the 41st is required.
A margin that is too small makes the lower bound too HIGH, which is
anti-conservative: it under-covers, and the certificate's premise fails more
often than the stated delta. It also ran from ``n = 3``, where at delta = 0.2
the required index is 4 and no valid quantile is representable.
"""

from __future__ import annotations

import math


def min_calibration(delta: float) -> int:
    """Smallest residual count for which a ``1 - delta`` conformal quantile exists.

    Below this the bound is not defined; callers fall back and must document
    that the finite-sample guarantee starts only once this many segments have
    been observed.
    """
    if not 0.0 < delta < 1.0:
        raise ValueError("delta must be in (0, 1)")
    return int(math.ceil((1.0 - delta) / delta))


def quantile_index(n: int, delta: float) -> int | None:
    """0-based index into sorted residuals for the ``1 - delta`` conformal quantile.

    Returns ``None`` when ``n`` is too small for the quantile to exist, which is
    the honest answer rather than a clamped index.
    """
    if n <= 0:
        return None
    k = int(math.ceil((n + 1) * (1.0 - delta)))  # 1-based order statistic
    if k > n:
        return None
    return k - 1


def conformal_margin(residuals: list[float], delta: float) -> float | None:
    """The amount to subtract from a point prediction, or ``None`` if uncalibrated.

    The margin is NOT clamped at zero: a systematically conservative predictor
    produces negative residuals, and subtracting a negative margin correctly
    raises the bound. Clamping would silently forbid that direction and leave
    the predictor's conservatism uncorrected (measured at -1.6 QoE on wifi_home
    before the clamp was removed from the learned path). Callers floor the
    FINAL bound at zero kbps, which is a different and legitimate operation.
    """
    idx = quantile_index(len(residuals), delta)
    if idx is None:
        return None
    return sorted(residuals)[idx]


def horizon_step_delta(delta: float, horizon: int) -> float:
    """Per-step miscoverage that spends ``delta`` as a budget over the WHOLE horizon.

    Why this exists. The safety lemma's premise is not a statement about one
    segment. It needs ``g_n >= lcb`` for every n < H, because the certified
    trajectory holds its rung for H segments and a single under-shoot anywhere in
    that window invalidates the drain calculation. A split-conformal bound built
    at level ``1 - delta`` delivers that per step and only per step, so the
    quantity the certificate actually promises is

        P(premise holds over H steps),  not  P(premise holds at the next step),

    and the two differ enormously. Measured on the deployed v5 bound: per-step
    coverage 0.781 on the synthetic suite and 0.812 on the real suite against a
    0.80 target, so the bound is correctly calibrated step by step, yet at that
    per-step miss rate the horizon premise fails most of the time rather than one
    time in five. This is audit finding B-01, as a measurement rather than an
    argument.

    The correction is Bonferroni over the H steps:

        P(any step misses) <= sum_n P(step n misses) <= H * delta_step,

    so setting ``delta_step = delta / H`` makes the horizon failure probability at
    most ``delta``, which is what the certificate claims. An independence-based
    split (``1 - (1 - delta)^(1/H)``) is slightly less conservative, 0.0436
    against 0.04 at delta = 0.2 and H = 5, but throughput misses are strongly
    positively correlated in exactly the fades that matter, so the independent
    version would be an assumption the data contradicts for a gain of 9 percent
    in one knob. The union bound needs no such assumption and is used instead.

    What this does NOT buy. Conformal coverage is marginal and assumes the
    residuals are exchangeable; a regime change breaks exchangeability, and no
    choice of level repairs that. This makes the budget ARITHMETIC correct under
    the assumption the per-step bound already needs, and nothing more.
    """
    if horizon <= 1:
        return delta
    return delta / float(horizon)
