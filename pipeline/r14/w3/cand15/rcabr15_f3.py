"""rcabr15_f3 = F3 VMAF levers on top of the cand15 planner (development only; nothing in abr_v2 / sim14 / sim15 edited).

``install(planner)`` installs F1Mixin (a no-op while ``_f1 is None``) and then F3Mixin in front.  ``planner._f3`` = per-decision context or None; with None every method
delegates and the decisions are bit-identical.  Planner-side levers (the decision-side levers nr0 / mu / md / dd / fu live in candidate15.ReplAwarePolicy._f3_post):

  vu (w in {0, 0.5, 1}): the planner's per-rung per-segment utility of the h-th planned segment (index k+h, VMAF table indexed % 76 like the sizes) becomes
        u(r, s) = (1-w) * q[r] + w * a_scale * VMAF[r][s]      q = bitrate in Mb/s (RCABR9._q), the DP's quality term
      a_scale = (q[top] - q[0]) / mean_s(VMAF[top][s] - VMAF[0][s]) = (5.902218 - 0.145218) / 60.9786 = 0.094407 Mb/s per VMAF point (computed once, ``a_scale()``),
      so both utilities have the same top-minus-bottom range.  The switch penalty uses |u(next) - u(last)| of the same segment (same w), the F1 credit of a replaced
      index j uses u(.., j).  Implemented by the generalised ``F1Mixin._plan_copy`` (qv = ``_util_h(h)``; bit-identical to RCABR9._plan when qv is the planner's own q).
  ct: the planner's buffer cap (DP grid, ``_start``, chance rollout, F1 burst start) = target_s(last rung) (30 s at the top rung, else 12 s) by swapping ``self._lad``
      (buffer_cap_s) around _plan / _chance_ok / _start only; the stall classifier input still sees the original ladder.
"""
from __future__ import annotations

import dataclasses
from typing import Any

import numpy as np
from numpy.typing import NDArray

import rcabr15 as F1

TEST_FORCE = False       # test hook: build a context even when every planner-side lever is off (exercises the copy / swap code paths with off values)
_A: dict[str, float] = {}


def a_scale() -> float:
    if "a" not in _A:
        import ladder14 as L
        V = np.asarray(L.VMAF, dtype=float)
        q = np.asarray(L.BITRATES_KBPS, dtype=float) / 1000.0
        _A["a"] = float((q[-1] - q[0]) / (V[-1] - V[0]).mean())
    return _A["a"]


def util(w: float, q: NDArray[Any], idx: int) -> NDArray[Any]:
    import ladder14 as L
    return (1.0 - w) * q + w * a_scale() * np.array([L.VMAF[r][idx % len(L.VMAF[r])] for r in range(len(q))])


def la_bonus(beta: float, k: int, q: NDArray[Any]) -> NDArray[Any]:
    """la lever: h=0 bonus of rung r >= 1 = beta * a_scale * (VMAF[r][k] - VMAF[r-1][k]) if that marginal gain exceeds the median over the 76 segments of the
    same rung's marginal gain (the VMAF table is the known per-segment ladder; no look at future throughput), else 0; rung 0 has no bonus."""
    import ladder14 as L
    V = np.asarray(L.VMAF, dtype=float)
    gain = V[1:] - V[:-1]                                            # (n-1, 76)
    med = np.median(gain, axis=1)
    g = gain[:, k % V.shape[1]]
    out = np.zeros(len(q))
    out[1:] = beta * a_scale() * np.where(g > med, g, 0.0)
    return out


class F3Mixin:
    _f3: dict[str, Any] | None = None

    def _util_h(self, h: int) -> NDArray[Any]:
        c = self._f3
        if c is None or c["qh"] is None:
            return super()._util_h(h)  # type: ignore[misc]
        return c["qh"][min(h, len(c["qh"]) - 1)]

    def _ucred(self, q: int, e: int, j: int) -> float:
        c = self._f3
        if c is None or c["w"] is None:
            return super()._ucred(q, e, j)  # type: ignore[misc]
        u = util(c["w"], self._q, j)
        return u[q] - u[e]

    def _with_lad(self, fn: Any, *a: Any) -> Any:
        c = self._f3
        lad0 = self._lad
        if c is not None and c["cap"] is not None:
            cache = self.__dict__.setdefault("_f3_lads", {})
            if c["cap"] not in cache:
                cache[c["cap"]] = dataclasses.replace(lad0, buffer_cap_s=float(c["cap"]))
            self._lad = cache[c["cap"]]
        try:
            return fn(*a)
        finally:
            self._lad = lad0

    def _start(self, buffer_s: float) -> float:
        if self._f3 is None:
            return super()._start(buffer_s)  # type: ignore[misc]
        return self._with_lad(super()._start, buffer_s)  # type: ignore[misc]

    def _chance_ok(self, table: NDArray[Any], lvl: float, state: Any, sizes: NDArray[Any]) -> NDArray[Any]:
        if self._f3 is None:
            return super()._chance_ok(table, lvl, state, sizes)  # type: ignore[misc]
        return self._with_lad(super()._chance_ok, table, lvl, state, sizes)  # type: ignore[misc]

    def _plan(self, step_rates: NDArray[Any], state: Any, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        c = self._f3
        if c is None:
            return super()._plan(step_rates, state, sizes, rtts)  # type: ignore[misc]
        if c["qh"] is None:
            return self._with_lad(super()._plan, step_rates, state, sizes, rtts)  # type: ignore[misc]
        f1, calc = self._f1, getattr(self, "_f1_calc", None)
        if f1 is None or f1["trivial"] or calc is None:
            calc = None
        return self._with_lad(self._plan_copy, step_rates, state, sizes, rtts, calc)  # type: ignore[attr-defined]


def install(planner: Any) -> Any:
    F1.install(planner)
    if not isinstance(planner, F3Mixin):
        planner.__class__ = type("F3" + type(planner).__name__, (F3Mixin, type(planner)), {})
        planner._f3 = None
    return planner
