"""rcabr15 = F1: the exact h=0 dash.js fastSwitch burst inside the ML planner (RCABR10 / StallThr).  Development only.

Nothing in abr_v2 / sim14 / sim15 is edited: ``install(planner)`` re-classes the built planner instance (the way r4common/r6common do) to
``F1Mixin + <its class>``.  With ``planner._f1 = None`` every method delegates to the original and the decisions are bit-identical (tested).

What the mixin changes, only for the first plan step (h=0) of a decision for which ``ctx`` was set by candidate15.ReplAwarePolicy:

  burst(q)  = [dead time qc] + n_rep(q) replacement requests (real sizes of indices cov..k-1 at rung q) + segment k at q, sequentially on the
              capacity-quantile path (the cumulative-capacity curve of one forecaster quantile row, the same curve ``RCABR9._chance_ok`` rolls out),
              one RTT per request, the buffer draining the whole time, no buffer gain until segment k lands.
  extra(q, row) = burst time(q, row) - plain time of segment k alone on the same path     (zero if q triggers no replacement and qc = 0)

  * ``_plan`` (DP, h=0): every capacity atom (weight 1-ttp_mix) of rung q takes ``+ extra(q, its quantile row)``; every TTP atom (weight ttp_mix) takes
    ``+ extra(q, row at level 1-u)`` with u the atom's mid cumulative rank in the TTP distribution of that rung (slow transfer <-> low capacity quantile:
    comonotone coupling).  The burst part is therefore NEVER priced by the TTP net.  Non-burst atoms keep the planner's own ``rtt + size/step_rate``.
  * credit: replaced segment j (= cov+i) that lands (end of request i) before the playhead reaches it (2 j - p seconds after the request start) adds the planner's own
    utility difference ``q[r] - q[E[j]]`` (bitrate in Mb/s, the DP's quality term; negative if the buffered rung was higher) to that atom.
  * ``_chance_ok``: the h=0 download of a rollout sequence that starts with rung q is the burst time on the risk_tau capacity path.
  * backstop (``floor``): for q > last, T_floor(q) = burst time on the tau_cal path; the rung is blocked if  start_buffer - T_floor(q) < F + 0.15 s
    (``scores_f1`` returns the planner's scores with the blocked rungs at -inf; at least the rungs <= last stay open).

Time unit conventions follow the planner: RTT in s, size in kbit, rates in kbit/s, segment 2 s, ``_start`` = buffer at the start of the request.
"""
from __future__ import annotations

import math
from typing import Any

import numpy as np
from numpy.typing import NDArray

SEG_S = 2.0
SAFE_S = 1.5 * SEG_S
FLOOR_MARGIN_S = 0.15
ABANDON_LOAD_S = 10.0
TEST_MODE: str | None = None     # 'full_noburst': test hook (candidate15 builds a context that exercises the copied _plan/_chance_ok with zero extras)


# ---------------------------------------------------------------------------------------------------------------------------
# fs_replay: dash.js 4.7.4 fastSwitch replacement, predicted from the ML's own executed rungs  (sim15/SOURCE.md R2/R3/R6)
# ---------------------------------------------------------------------------------------------------------------------------
def playhead(k: int, buffer_s: float, target_s: float) -> float:
    """p = 2 k - min(buffer, target): playback position at the moment dash.js checks (the simulator waits down to the target first)."""
    return SEG_S * k - min(float(buffer_s), float(target_s))


def fs_replay(E: Any, k: int, buffer_s: float, last: int, q: int, target_s: float, abandon_load: bool = False, playing: bool = True) -> tuple[int, int, int | None]:
    """Pure function.  -> (n_rep, cov, E[cov] or None).

    E[i] = rung of the latest executed request of index i (0..k-1), the ML's own record.  A decision q for segment k replaces iff q > last (an up-switch of
    the requested rung), playing, buffer >= 3 s, not in ABANDON_LOAD (dash.js then refuses the increase), cov = floor((p+3)/2) <= k-1 and E[cov] < q.
    Then every segment cov..k-1 is re-fetched at q (the normal sequential pointer): n_rep = nmax - cov + 1 = k - cov.  If E[cov] >= q the switch is free (n_rep = 0).
    The third value is E[cov] whenever cov is a buffered index (also when no replacement results), else None."""
    p = playhead(k, buffer_s, target_s)
    cov = int((p + SAFE_S) // SEG_S)
    ecov = int(E[cov]) if 0 <= cov <= k - 1 and cov < len(E) else None
    if q > last and playing and not abandon_load and buffer_s >= SAFE_S and ecov is not None and ecov < q:
        return k - cov, cov, ecov
    return 0, cov, ecov


# ---------------------------------------------------------------------------------------------------------------------------
# capacity-quantile paths
# ---------------------------------------------------------------------------------------------------------------------------
class Paths:
    """Cumulative-capacity curves of R forecaster rows (R, G+1), as RCABR9._chance_ok builds one:  c(t) = delivered kbit by time t;  inverse by interpolation."""

    def __init__(self, grid: NDArray[Any], rate: NDArray[Any]) -> None:
        rate = np.atleast_2d(rate)
        self.s = np.concatenate([[0.0], grid])
        self.c = np.concatenate([np.zeros((rate.shape[0], 1)), np.maximum.accumulate(grid[None, :] * rate, axis=1)], axis=1)
        self.tail = np.maximum(rate[:, -1], 1.0)
        self.cg = self.c + np.arange(self.c.shape[1])[None, :] * 1e-6
        self.R = rate.shape[0]

    def capacity(self, t: NDArray[Any]) -> NDArray[Any]:
        return np.array([self.c[r, -1] + (t[r] - self.s[-1]) * self.tail[r] if t[r] > self.s[-1] else np.interp(t[r], self.s, self.c[r])
                         for r in range(self.R)])

    def time_at(self, c: NDArray[Any]) -> NDArray[Any]:
        return np.array([self.s[-1] + (c[r] - self.cg[r, -1]) / self.tail[r] if c[r] > self.cg[r, -1] else np.interp(c[r], self.cg[r], self.s) for r in range(self.R)])

    def run(self, t0: float, rtt: float, reqs: list[float], qc: float) -> NDArray[Any]:
        """End times (R, len(reqs)) of the sequential requests of the given sizes (kbit), the first one after a dead time qc."""
        t = np.full(self.R, t0 + qc)
        out = []
        for sz in reqs:
            t = self.time_at(self.capacity(t + rtt) + sz)
            out.append(t)
        return np.stack(out, axis=1)


class F1Mixin:
    """Mixed in front of the built planner's class by ``install``.  ``_f1`` = the per-decision context (dict) or None."""

    _f1: dict[str, Any] | None = None

    # ---- helpers --------------------------------------------------------------------------------------------------------
    def _util_h(self, h: int) -> NDArray[Any]:
        """Per-rung utility of the h-th planned segment (F3 overrides; default = the planner's bitrate utility, Mb/s)."""
        return self._q

    def _ucred(self, q: int, e: int, j: int) -> float:
        """Credit of re-fetching buffered index j (now rung e) at rung q: utility difference (F3 overrides)."""
        return self._q[q] - self._q[e]

    def _f1_paths(self, table: NDArray[Any], lvl: float) -> Paths:
        return Paths(self._grid, np.exp(table) * lvl)

    def _f1_row(self, table: NDArray[Any], lvl: float, idx: float) -> Paths:
        from abr.policy.rcabr6 import TAUS6
        lo = int(math.floor(idx))
        hi = min(lo + 1, len(TAUS6) - 1)
        fr = idx - lo
        return Paths(self._grid, (np.exp((1 - fr) * table[lo] + fr * table[hi]) * lvl)[None, :])

    def _f1_prepare(self, table: NDArray[Any], lvl: float, state: Any, sizes: NDArray[Any]) -> None:
        """Burst times of every rung: on the 15 quantile rows (extra, credit; only if a burst or qc applies), on the risk row (chance filter) and on the
        tau_cal row (backstop)."""
        from abr.config import REAL_TIME_PLAYBACK
        from abr.policy.rcabr6 import TAUS6
        ctx = self._f1
        lad = self._lad
        nr, nq = lad.n_rungs, len(TAUS6)
        rtt = state.rtt_ms / 1000.0
        cap, seg = lad.buffer_cap_s, lad.segment_duration_s
        t0 = max(0.0, state.buffer_s + seg - cap) if REAL_TIME_PLAYBACK else 0.0
        full = not ctx["trivial"]
        P = self._f1_paths(table, lvl) if full else None
        risk = self._f1_row(table, lvl, self._risk_idx) if full else None
        floor_row = None if ctx["tau_idx"] is None else self._f1_row(table, lvl, ctx["tau_idx"])
        extra = np.zeros((nr, nq))
        cred = np.zeros((nr, nq))
        dl_risk = np.zeros(nr)
        t_floor = np.zeros(nr)
        for q in range(nr):
            sk = float(sizes[0, q])
            rep = ctx["rep_kbit"][q]
            qc = ctx["qc_q"][q]
            if floor_row is not None:
                t_floor[q] = floor_row.run(t0, rtt, rep + [sk], qc)[0, -1] - t0
            if not full:
                continue
            k_only = P.run(t0, rtt, [sk], 0.0)[:, -1]
            if not rep and qc == 0.0:
                dl_risk[q] = risk.run(t0, rtt, [sk], 0.0)[0, -1] - t0
                continue
            ends = P.run(t0, rtt, rep + [sk], qc)
            extra[q] = ends[:, -1] - k_only
            if ctx["credit"] and rep:
                for i in range(len(rep)):
                    ok = (ends[:, i] - t0) <= (SEG_S * (ctx["cov"] + i) - ctx["p"]) + 1e-9
                    cred[q] += ok * self._ucred(q, ctx["E_rep"][i], ctx["cov"] + i)
            dl_risk[q] = risk.run(t0, rtt, rep + [sk], qc)[0, -1] - t0
        if ctx.get("f1_scale", 1.0) != 1.0:                       # f1_scale lever: scales the planner's burst extra and credit; NOT dl_risk (chance filter) or t_floor (backstop)
            extra *= ctx["f1_scale"]
            cred *= ctx["f1_scale"]
        if "ca" in ctx:                                           # ca lever: re-download credit asymmetry, scales the credit only (after f1_scale)
            cred *= ctx["ca"]
        self._f1_calc = {"extra": extra, "cred": cred, "dl_risk": dl_risk, "t_floor": t_floor, "t0": t0, "taus": TAUS6}

    # ---- planner overrides ------------------------------------------------------------------------------------------------
    def _chance_ok(self, table: NDArray[Any], lvl: float, state: Any, sizes: NDArray[Any]) -> NDArray[Any]:
        ctx = self._f1
        self._f1_calc = None
        if ctx is None:
            return super()._chance_ok(table, lvl, state, sizes)  # type: ignore[misc]
        if ctx["trivial"] and ctx["tau_idx"] is None:
            return super()._chance_ok(table, lvl, state, sizes)  # type: ignore[misc]
        self._f1_prepare(table, lvl, state, sizes)
        if ctx["trivial"]:
            return super()._chance_ok(table, lvl, state, sizes)  # type: ignore[misc]
        return self._chance_ok_copy(table, lvl, state, sizes, self._f1_calc["dl_risk"])

    def _chance_ok_copy(self, table: NDArray[Any], lvl: float, state: Any, sizes: NDArray[Any], dl0: NDArray[Any] | None) -> NDArray[Any]:
        """RCABR9._chance_ok verbatim, except that the h=0 download of a sequence starting with rung q is dl0[q] (the burst) when dl0 is given."""
        from abr.config import REAL_TIME_PLAYBACK
        from abr.policy.rcabr6 import TAUS6
        lo = int(math.floor(self._risk_idx))
        hi = min(lo + 1, len(TAUS6) - 1)
        frac = self._risk_idx - lo
        mean_rate = np.exp((1 - frac) * table[lo] + frac * table[hi]) * lvl
        s_grid = np.concatenate([[0.0], self._grid])
        c_grid = np.concatenate([[0.0], np.maximum.accumulate(self._grid * mean_rate)])
        tail = max(float(mean_rate[-1]), 1.0)
        cg = c_grid + np.arange(len(c_grid)) * 1e-6

        def capacity(t: NDArray[Any]) -> NDArray[Any]:
            return np.where(t > s_grid[-1], c_grid[-1] + (t - s_grid[-1]) * tail, np.interp(t, s_grid, c_grid))

        def time_at(c: NDArray[Any]) -> NDArray[Any]:
            return np.where(c > cg[-1], s_grid[-1] + (c - cg[-1]) / tail, np.interp(c, cg, s_grid))

        lad, seqs, rtt = self._lad, self._seqs, state.rtt_ms / 1000.0
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        t, buf, stall = np.zeros(len(seqs)), np.full(len(seqs), state.buffer_s), np.zeros(len(seqs))
        for h in range(seqs.shape[1]):
            size = sizes[min(h, len(sizes) - 1), seqs[:, h]]
            if REAL_TIME_PLAYBACK:
                wait = np.maximum(0.0, buf + seg - cap)
                t, buf = t + wait, buf - wait
            dl = time_at(capacity(t + rtt) + size) - t
            if h == 0 and dl0 is not None:
                dl = dl0[seqs[:, 0]]
            stall += np.maximum(0.0, dl - buf)
            buf = np.minimum(np.maximum(0.0, buf - dl) + seg, cap)
            t = t + dl
        ok = np.zeros(lad.n_rungs, dtype=bool)
        ok[np.unique(seqs[stall <= stall.min() + 1e-9, 0])] = True
        return ok

    def _plan(self, step_rates: NDArray[Any], state: Any, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        ctx, calc = self._f1, getattr(self, "_f1_calc", None)
        if ctx is None or ctx["trivial"] or calc is None:
            return super()._plan(step_rates, state, sizes, rtts)  # type: ignore[misc]
        return self._plan_copy(step_rates, state, sizes, rtts, calc)

    def _plan_copy(self, step_rates: NDArray[Any], state: Any, sizes: NDArray[Any], rtts: list[float], calc: dict[str, Any] | None) -> NDArray[Any]:
        """RCABR9._plan verbatim, except the h=0 stage: burst extra on every capacity atom, coupled extra on the TTP atoms, credit on both."""
        from abr.config import REAL_TIME_PLAYBACK
        from abr.policy.ttp_mpc import history_features, with_size
        lad, cfg = self._lad, self.cfg
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        mu = cfg.stall_weight_after if self._cautious else cfg.stall_weight
        f3c = getattr(self, "_f3", None)
        if f3c is not None and "stall_mult" in f3c:               # vs lever: stall price multiplier
            mu = mu * f3c["stall_mult"]
        bonus = None if f3c is None else f3c.get("bonus")         # la lever: additive h=0 per-rung bonus (not in the switch term)
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid
        rtt = state.rtt_ms / 1000.0
        hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                              min(rtts) if rtts else state.rtt_ms)
        switch = cfg.switch_weight * np.abs(self._q[None, :] - self._q[:, None])
        b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
        value = np.zeros((nb, nr))
        for h in range(cfg.horizon - 1, -1, -1):
            size = sizes[min(h, len(sizes) - 1)]
            net = self._ttp[min(h, len(self._ttp) - 1)]
            p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))
            expected = np.empty((nb, nr))
            qv = self._util_h(h)
            sw_h = switch if qv is self._q else cfg.switch_weight * np.abs(qv[None, :] - qv[:, None])
            for r in range(nr):
                cap_t = rtt + size[r] / step_rates[:, h]
                ttp_t = self._times
                cap_c = np.zeros(len(cap_t))
                ttp_c = np.zeros(len(ttp_t))
                if h == 0 and calc is not None:
                    taus = calc["taus"]
                    cap_t = cap_t + calc["extra"][r]
                    cap_c = calc["cred"][r]
                    u = np.cumsum(p_ttp[r]) - 0.5 * p_ttp[r]            # mid cumulative rank of every TTP bin (time ascending)
                    lev = 1.0 - u                                         # slow transfer <-> low capacity quantile
                    ttp_t = ttp_t + np.interp(lev, taus, calc["extra"][r])
                    ttp_c = np.interp(lev, taus, calc["cred"][r])
                times = np.concatenate([cap_t, ttp_t])
                cr = np.concatenate([cap_c, ttp_c])
                probs = np.concatenate([(1.0 - cfg.ttp_mix) * self._w, cfg.ttp_mix * p_ttp[r]])
                stall = np.maximum(0.0, times[None, :] - start[:, None])
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - times[None, :]) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                ur = qv[r] + bonus[r] if (h == 0 and bonus is not None) else qv[r]
                expected[:, r] = ((ur - mu * stall + value[ni, r] + cr[None, :]) * probs[None, :]).sum(axis=1)
            q_val = expected[:, None, :] - sw_h[None, :, :]
            value = q_val.max(axis=2)
            if h == 0:
                return np.asarray(q_val[b0, state.last_rung])
        raise AssertionError("horizon >= 1")

    # ---- decision with the backstop ----------------------------------------------------------------------------------------
    def scores_f1(self, state: Any) -> tuple[Any, NDArray[Any] | None]:
        """(planner scores, blocked mask over rungs or None).  Blocked = q > last and  start buffer - T_floor(q) < F + 0.15 s."""
        out = self.scores(state)
        ctx, calc = self._f1, getattr(self, "_f1_calc", None)
        if out is None or ctx is None or ctx["floor_s"] is None:
            return out, None
        if calc is None:
            return out, None
        b_start = self._start(state.buffer_s)
        blocked = np.zeros(len(out), dtype=bool)
        for q in range(len(out)):
            if q > ctx["last"] and not ctx["no_block"][q] and b_start - calc["t_floor"][q] < ctx["floor_s"] + FLOOR_MARGIN_S:
                blocked[q] = True
        return out, blocked


def install(planner: Any) -> Any:
    """Re-class a built planner instance to F1Mixin + its class (idempotent).  Returns the planner."""
    if not isinstance(planner, F1Mixin):
        planner.__class__ = type("F1" + type(planner).__name__, (F1Mixin, type(planner)), {})
        planner._f1 = None
        planner._f1_calc = None
    return planner
