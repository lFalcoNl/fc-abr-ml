"""srch15: L1 = a NON-clairvoyant version of the search oracle B.  Development only.

Oracle B (oracle15/search_b.py, sim_b.py) searches on the TRUE trace.  srch does the same search (the same immutable sim_b model, the same
{hold,-1,+1} continuation with beam, the same objective  J = sum VMAF[final rung] of unplayed segments - lam * (stall s + startup s)) but on K capacity
SCENARIO paths that come from the ML's own forecaster (the table ``RCABR9.scores`` builds: log relative capacity quantiles, rates = exp(table) * level,
cumulative capacity c(t) = grid * rate, one curve per quantile row, the very curve ``RCABR9._chance_ok`` / rcabr15.Paths roll out).  A scenario path becomes a
synthetic 1-s-tick ``Trace`` (bw[i] = c(i+1) - c(i), floored at 1 kbit/s, tail rate beyond the 48-s grid, constant RTT = the last observed one) that starts at the
decision time, so sim_b's physics (fastSwitch replacement, quality-change dead time, ABANDON_LOAD, A1 abandonment wrapped by physics v5, svc: one consultation
per NEW segment) apply to it unchanged.

Per decision:  J_s[r] for every first rung r and scenario s;  combined by a risk measure:
  'wmean'  sum_s w_s J_s   with w = (0.5, 0.3, 0.2) in order of the q_set (lowest quantile first)
  'cvar'   mean of the m = ceil(2K/3) lowest J_s (K = 3: the mean of the two worst scenarios; equal weights)
the first rung with the maximal combined J is played (ties -> lower, as oracle B).

The state of the model is rebuilt from what a decider observes (``rebuild_state``): buffer, playing, last rung, k, its own record E[] of the rung of the
latest request of every index (= sim ``last_dl``; ``final`` is taken equal to it: a replacement that lands too late for playback is not tracked), and the
ABANDON_LOAD mirror of candidate15 (remaining refusal time).  Nothing of the trace is used; time is rebased so that the decision is at t = 0.

Debug (tests only): ``DebugWorld`` gives the true trace and a shadow of the exact sim_b state; mode 'true_state' uses the shadow state, 'true_trace' the
rebuilt state with the true absolute clock; both with the TRUE trace as the single scenario.  They reproduce oracle B (test_srch.py).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "oracle15"), str(W3 / "cand15"), str(W3 / "sim15"), str(W3 / "sim14")]
import sim_b as B  # noqa: E402
import search_b as SB  # noqa: E402
from abr.eval import abandon as _abandon  # noqa: E402

# The model's fetch rule is the PLAYER rule A1 (+ physics v5 cost), bound HERE at import: sim15's run_session15 swaps ``abandon.fetch_a1`` for the ML's own
# learned rule while a session runs, and an Env built inside the session would silently pick that up (the learned rule re-evaluates a network every second of
# every simulated download: ~20x slower, and its session context is the one of the real decision, not of the rollout).
FETCH_A1 = _abandon.fetch_a1
assert FETCH_A1.__module__ == "abr.eval.abandon" and FETCH_A1.__name__ == "fetch_a1", "srch15 imported while the fetch rule is patched"

N_TICKS = 128            # length of a scenario trace (s); beyond it the trace would wrap (sim physics): a rollout of H = 6 never gets there
WEIGHTS = (0.5, 0.3, 0.2)
RISKS = ("cvar", "wmean", "pmass")
TRAJ_H = np.asarray([2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 16.0])   # N1' pool horizons (progF/n1_copula.HS)
Q_SETS = {"P05_P20_P50": (0.05, 0.2, 0.5), "P10_P30_P50": (0.1, 0.3, 0.5),
          "P10_P50_P90": (0.1, 0.5, 0.9), "P10_P30_P50_P70_P90": (0.1, 0.3, 0.5, 0.7, 0.9),       # audit-1 E3: symmetric sets (with risk 'pmass')
          "P05_P30_P50_P70_P95": (0.05, 0.3, 0.5, 0.7, 0.95), "P05_P20_P50_P80_P95": (0.05, 0.2, 0.5, 0.8, 0.95)}   # triage-5: P05-anchored (TAUS6 grid points; no P25/P75 on it)


def q_levels(name: str) -> tuple[float, ...]:
    if name not in Q_SETS:
        raise ValueError(f"srch_q {name!r}, expected one of {sorted(Q_SETS)}")
    return Q_SETS[name]


def pmass_weights(taus: tuple[float, ...]) -> np.ndarray:
    """audit-1 E3: probability mass of each quantile scenario = the length of its interval between the midpoints to its neighbours in [0, 1]."""
    t = np.asarray(taus, float)
    edges = np.concatenate([[0.0], (t[1:] + t[:-1]) / 2.0, [1.0]])
    return np.diff(edges)


def combine(J: np.ndarray, risk: str, taus: tuple[float, ...] | None = None) -> np.ndarray:
    """J: (K scenarios, n rungs) -> (n rungs,) risk-adjusted objective."""
    K = J.shape[0]
    if risk == "pmass":
        return pmass_weights(taus) @ J
    if risk == "wmean":
        w = np.asarray(WEIGHTS[:K] if K <= len(WEIGHTS) else [1.0] * K, float)
        return (w / w.sum()) @ J
    if risk == "cvar":
        m = max(1, math.ceil(2 * K / 3))
        return np.sort(J, axis=0)[:m].mean(axis=0)
    raise ValueError(risk)


def pick(values: np.ndarray) -> int:
    """First rung with the maximal value, ties (1e-12) -> lower: oracle B's rule."""
    best_r, best_j = 0, -1e300
    for r, j in enumerate(values):
        if j > best_j + 1e-12:
            best_j, best_r = float(j), r
    return best_r


# ------------------------------------------------------------------------------------------------------------------------------
# scenario traces from forecaster rows
# ------------------------------------------------------------------------------------------------------------------------------
def scenario_bw(grid: np.ndarray, rate: np.ndarray, n: int = N_TICKS) -> np.ndarray:
    """Per-second bandwidth (kbit/s) of the cumulative-capacity curve c(t) = grid * rate (running max), t = 0..n; beyond the grid the tail rate."""
    s = np.concatenate([[0.0], grid])
    c = np.concatenate([[0.0], np.maximum.accumulate(grid * rate)])
    tail = max(float(rate[-1]), 1.0)
    t = np.arange(n + 1, dtype=np.float64)
    ct = np.where(t > s[-1], c[-1] + (t - s[-1]) * tail, np.interp(t, s, c))
    return np.maximum(np.diff(ct), 1.0)


def make_trace(bw: np.ndarray, rtt_ms: float, name: str = "scenario") -> Any:
    from abr.data.traces import Trace, TraceSample
    r = float(rtt_ms)
    return Trace(name=name, seed=0, samples=tuple(TraceSample(float(b), r, 0.0, 0.0, 0.0, 0.0) for b in bw))


class ScenEnv(B.Env):
    """sim_b.Env with the window-independent tables cached across instances (a fresh Env per scenario and decision); trace = a synthetic scenario trace."""

    _static: dict[int, dict[str, Any]] = {}

    def __init__(self, trace: Any, K: int = 50) -> None:           # noqa: super().__init__ deliberately not called (it rebuilds the tables)
        from abr.eval.physics5 import penalized
        st = ScenEnv._static.get(K)
        if st is None:
            super().__init__(trace, K)
            st = ScenEnv._static[K] = {a: getattr(self, a) for a in ("ladder", "L", "seg", "n", "startup_buf", "rt", "sizes", "vmaf")}
        self.trace, self.K = trace, K
        self.__dict__.update(st)
        self.fetch = penalized(FETCH_A1, 0.5)                      # own queue-size cache (keyed by id(trace))


class RungValues(SB.Searcher):
    """oracle B's Searcher, plus ``values``: the objective J of every first rung (decide() of oracle B is argmax of exactly these numbers)."""

    # terminal value (lever srch_tv / srch_tvr; all 0 = off = oracle B's objective bit for bit):  J += tv * min(B_end, cap) - tvr * max(0, ref - B_end),
    # B_end = buffer (s) at the end of the rollout.  Units: J is in VMAF points (sum of VMAF of the unplayed segments, each a 2-s segment) and lam is VMAF
    # points per second of stall; tv / tvr are VMAF points per second of buffer.  A rollout that reaches the end of the video gets no terminal value.
    tv = tvr = 0.0
    tv_cap, tv_ref = 20.0, 8.0
    jump = 1
    tbk = 0.0                           # R15 N3c-B2: price (J units per kbit) of ALL downloaded kbit along the rollout; 0 = off
    rdk = 0.0                           # R15 N3c-B: price (J units per kbit) of replacement re-download kbit along the rollout; 0 = off
    first_fs = True                     # R15 N3: False = the FIRST step is requested with fastSwitch off (no replacement chain); continuations unchanged

    def tvf(self, S: B.St) -> float:
        if self.tv == 0.0 and self.tvr == 0.0:
            return 0.0
        if S.nmax >= self.E.K - 1:
            return 0.0
        return self.tv * min(max(S.buf, 0.0), self.tv_cap) - self.tvr * max(0.0, self.tv_ref - S.buf)

    swr = 0.0                           # R15 N7a (X2): kappa charged on every CONTINUATION switch too (0 = off = unchanged); sst = the ssim_db table (rungs x index)
    sst = None

    def _values_swr(self, S: B.St, lam: float) -> list[float]:
        """values() with kappa * |ssim_db[r][i] - ssim_db[last][i-1]| charged on every continuation switch (r != last, i = the requested index), so a
        switch deferred into the rollout is not free; the first step's own switch cost stays with Srch._choose (N3c)."""
        E, T, kap = self.E, self.sst, self.swr
        n_idx = T.shape[1]
        seg = E.seg
        lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
        out = []
        for r in range(E.n):
            S1, i1 = self.adv(S, r) if self.first_fs else B.advance(E, S, r, fs=False)
            rk, tk = self.rdk, self.tbk                                   # N8 (X2): N3c-B / N3c-B2 byte prices combined with the consistent kappa; 0 = off
            rd1, tb1 = i1.redo_kbit, i1.total_kbit
            nodes = [(self.vsum(S1, lo) - lam * (i1.rebuf + i1.startup_inc) - (rk * rd1 if rk else 0.0) - (tk * tb1 if tk else 0.0), S1,
                      i1.rebuf + i1.startup_inc, 0.0, rd1, tb1)]
            for _ in range(self.H):
                if nodes[0][1].nmax >= E.K - 1:
                    break
                cand = []
                seen = set()
                for _, Sx, stx, px, rdx, tbx in nodes:
                    kids = (Sx.last, max(0, Sx.last - 1), min(E.n - 1, Sx.last + 1)) if self.jump == 1 else \
                        tuple([Sx.last] + [min(E.n - 1, max(0, Sx.last + d)) for a in range(1, self.jump + 1) for d in (-a, a)])
                    for rr in dict.fromkeys(kids):
                        S2, i2 = self.adv(Sx, rr)
                        kk = S2.key()
                        if kk in seen:
                            continue
                        seen.add(kk)
                        st2 = stx + i2.rebuf + i2.startup_inc
                        i = int(Sx.ptr)
                        p2 = px + (kap * abs(T[rr, i % n_idx] - T[int(Sx.last), (i - 1) % n_idx]) if rr != Sx.last else 0.0)
                        rd2, tb2 = rdx + i2.redo_kbit, tbx + i2.total_kbit
                        cand.append((self.vsum(S2, lo) - lam * st2 - p2 - (rk * rd2 if rk else 0.0) - (tk * tb2 if tk else 0.0), S2, st2, p2, rd2, tb2))
                cand.sort(key=(lambda x: -x[0]) if not (self.tv or self.tvr) else (lambda x: -(x[0] + self.tvf(x[1]))))
                nodes = cand[: self.beam]
            out.append(nodes[0][0] + (self.tvf(nodes[0][1]) if (self.tv or self.tvr) else 0.0))
        return out

    def values(self, S: B.St, lam: float) -> list[float]:
        if self.swr:
            return self._values_swr(S, lam)
        E = self.E
        seg = E.seg
        lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
        out = []
        for r in range(E.n):
            S1, i1 = self.adv(S, r) if self.first_fs else B.advance(E, S, r, fs=False)
            rk, tk = self.rdk, self.tbk                                   # N3c-B / N3c-B2: prices per re-downloaded / per total kbit along the path; 0 = off (identical)
            rd1, tb1 = i1.redo_kbit, i1.total_kbit
            nodes = [(self.vsum(S1, lo) - lam * (i1.rebuf + i1.startup_inc) - (rk * rd1 if rk else 0.0) - (tk * tb1 if tk else 0.0), S1,
                      i1.rebuf + i1.startup_inc, rd1, tb1)]
            for _ in range(self.H):
                if nodes[0][1].nmax >= E.K - 1:
                    break
                cand = []
                seen = set()
                for _, Sx, stx, rdx, tbx in nodes:
                    kids = (Sx.last, max(0, Sx.last - 1), min(E.n - 1, Sx.last + 1)) if self.jump == 1 else \
                        tuple([Sx.last] + [min(E.n - 1, max(0, Sx.last + d)) for a in range(1, self.jump + 1) for d in (-a, a)])
                    for rr in dict.fromkeys(kids):
                        S2, i2 = self.adv(Sx, rr)
                        kk = S2.key()
                        if kk in seen:
                            continue
                        seen.add(kk)
                        st2 = stx + i2.rebuf + i2.startup_inc
                        rd2, tb2 = rdx + i2.redo_kbit, tbx + i2.total_kbit
                        cand.append((self.vsum(S2, lo) - lam * st2 - (rk * rd2 if rk else 0.0) - (tk * tb2 if tk else 0.0), S2, st2, rd2, tb2))
                cand.sort(key=(lambda x: -x[0]) if not (self.tv or self.tvr) else (lambda x: -(x[0] + self.tvf(x[1]))))
                nodes = cand[: self.beam]
            out.append(nodes[0][0] + (self.tvf(nodes[0][1]) if (self.tv or self.tvr) else 0.0))
        return out


# ------------------------------------------------------------------------------------------------------------------------------
# state of the model from a decider's own observations
# ------------------------------------------------------------------------------------------------------------------------------
def rebuild_state(K: int, k: int, buffer_s: float, playing: bool, last: int, E: list[int], ab_remaining_s: float, t: float = 0.0) -> B.St:
    """sim_b state at the decision for new segment k.  E[i] = rung of the latest request of index i (0..k-1).  ab_remaining_s > 0: dash.js refuses an
    increase for that much longer (ABANDON_LOAD).  t = 0 for scenario paths (time rebased to the decision)."""
    fin = tuple(int(E[i]) if i < k else -1 for i in range(K))
    return B.St(t=t, buf=float(buffer_s), playing=bool(playing), last=int(last), nmax=k - 1, ptr=k,
                abandon_until=(t + ab_remaining_s) if ab_remaining_s > 1e-9 else -1e18, t_last_new=t, final=fin, last_dl=fin)


class Srch:
    """The search.  ``decide`` = scenarios from the forecaster rows -> J per rung per scenario -> risk -> rung."""

    def __init__(self, lam: float, H: int, beam: int, q_name: str, risk: str, n_segments: int = 50, tv: float = 0.0, tvr: float = 0.0,
                 tv_cap: float = 20.0, tv_ref: float = 8.0) -> None:
        if risk not in RISKS:
            raise ValueError(risk)
        self.tv, self.tvr, self.tv_cap, self.tv_ref = float(tv), float(tvr), float(tv_cap), float(tv_ref)
        self.lam, self.H, self.beam, self.risk, self.K = float(lam), int(H), int(beam), risk, int(n_segments)
        self.q_name, self.taus = q_name, q_levels(q_name)
        self.last: dict[str, Any] = {}
        self.fetch_rule: Any = None              # lever srch_abm: the ML's own abandonment rule in the rollout model (None = rule A1, as oracle B)
        self.fade_w = 0.0                        # audit-1 E2 lever srch_fade: weight of the train6 fade scenario (fade_e2.json); 0 = off
        self.jump = 1                            # audit-1 E2 lever srch_jump: continuation children last + d, |d| <= jump (1 = hold/-1/+1 = off)
        self.fade_log_rel: Any = None
        self.shared = False                      # audit-1 E3 lever srch_shared: one continuation for all scenarios (chosen on the combined objective)
        self.rw = False                          # audit-2 step 1 lever srch_rw: exclude infeasible first-step up-switches (rw_rate set by the policy)
        self.rw_rate = 0.0
        self.rw_alpha, self.rw_bmax = 0.0, float("inf")   # rw-soft (coordinator 13:34Z): overrun must exceed alpha * buffer; check only below rw_bmax s
        self.hys = 0.0                           # X2 fix 4 (switch hysteresis) as a lever, srch_hys = mu: rung = argmax(comb - mu * [r != last]); 0 = off
        self.fs_action = False                   # R15 N3 (LEDGER 18:45Z): search (rung, fastSwitch on/off) pairs; False = fs on only = unchanged
        self.tvl: Any = None                     # R15 N2' (LEDGER N2'): learned terminal value V (progF/n2 VNet) replacing tv at the rollout end; None = off
        self.tbk = 0.0                           # R15 N3c-B2: total-kbit price, passed to every RungValues; 0 = off
        self.rdk = 0.0                           # R15 N3c-B: re-download price (VMAF points per kbit), passed to every RungValues; 0 = off
        self.swk = 0.0                           # R15 N3c (coordinator 19:57Z): per-switch cost kappa (VMAF points per dB): comb[r] -= kappa * |ssim_db[r][i] - ssim_db[last][i-1]|, r != last
        self._ssim: Any = None
        self.swr = False                         # R15 N7a (X2): kappa also on the continuation switches (needs swk)
        self.swk0 = 0                            # R15 N7b (X2): kappa waived while S.ptr <= swk0 (startup decisions)
        self.traj_pool: Any = None               # R15 N1' (LEDGER 19:40Z): (M, 7) empirical PIT trajectories at TRAJ_H s; None = off
        self.traj_n = 16
        self.tv_spread = 0.0                     # audit-1 E5 lever srch_tvs = s_ref: tv scaled by min(2, spread / s_ref), spread = log(P50 / lowest) mean rate over 8 s

    def row_index(self, taus6: np.ndarray) -> list[int]:
        return [int(np.flatnonzero(np.isclose(taus6, q))[0]) for q in self.taus]

    def scenario_traces(self, rates: np.ndarray, grid: np.ndarray, taus6: np.ndarray, rtt_ms: float, lvl: float | None = None) -> list[Any]:
        if self.traj_pool is not None:                               # N1': traj_n capacity paths, each a joint rank vector from the empirical pool
            import hashlib
            seed = int.from_bytes(hashlib.sha256(np.ascontiguousarray(rates, dtype=np.float64).tobytes()).digest()[:8], "little")
            pick = np.random.default_rng(seed).integers(0, len(self.traj_pool), self.traj_n)
            g = np.asarray(grid, float)
            srt = np.sort(np.asarray(rates, float), axis=0)
            out = []
            for p in pick:
                ug = np.interp(g, TRAJ_H, self.traj_pool[p])             # rank at every grid horizon (held beyond 2..16 s)
                row = np.array([np.interp(ug[j], taus6, srt[:, j]) for j in range(len(g))])
                out.append(make_trace(scenario_bw(g, row), rtt_ms, "traj"))
            return out
        out = [make_trace(scenario_bw(grid, rates[i]), rtt_ms, f"scen{q}") for i, q in zip(self.row_index(taus6), self.taus)]
        if self.fade_w:                                              # E2: the fade scenario (mean capacity over [0, g] = lvl * exp(profile(g))), appended last
            if self.fade_log_rel is None:
                d = json.loads((HERE / "fade_e2.json").read_text())
                self.fade_log_rel = (np.asarray(d["grid_s"], float), np.asarray(d["log_rel"], float))
            g, lr = self.fade_log_rel
            out.append(make_trace(scenario_bw(grid, float(lvl) * np.exp(np.interp(grid, g, lr))), rtt_ms, "fade"))
        return out

    def values_on(self, traces: list[Any], S: B.St) -> np.ndarray:
        """(K scenarios, 8) objective of every first rung on the given traces from state S (S.t on the traces' clock)."""
        if self.fetch_rule is None:
            return self._values_on(traces, S)
        # srch_abm: the learned rule reads the policy's session context and queue estimate at every download; the policy does not change during a
        # decision, so both are computed once per decision (memo by policy id; values identical, ~4x faster).  Restored afterwards.
        import abr.eval.abandon11 as A11
        sc, qe = A11.session_context, A11.queue_estimate
        memo: dict[Any, Any] = {}
        A11.session_context = lambda pol: memo[("c", id(pol))] if ("c", id(pol)) in memo else memo.setdefault(("c", id(pol)), sc(pol))
        A11.queue_estimate = lambda pol: memo[("q", id(pol))] if ("q", id(pol)) in memo else memo.setdefault(("q", id(pol)), qe(pol))
        try:
            return self._values_on(traces, S)
        finally:
            A11.session_context, A11.queue_estimate = sc, qe

    def _values_on(self, traces: list[Any], S: B.St) -> np.ndarray:
        J = []
        for tr in traces:
            env = ScenEnv(tr, self.K)
            if self.fetch_rule is not None:                          # srch_abm: same rule object and wrapper as sim15's world (run_session15)
                from abr.eval.physics5 import penalized
                env.fetch = penalized(self.fetch_rule, 0.5)
            sr = RungValues(env, self.H, self.beam)
            sr.tv, sr.tvr, sr.tv_cap, sr.tv_ref = self.tv, self.tvr, self.tv_cap, self.tv_ref
            sr.jump = self.jump
            sr.first_fs = getattr(self, "_first_fs", True)
            if getattr(self, "swr", False) and self.swk:                 # N7a: kappa on the continuation switches too
                if self._ssim is None:
                    self.switch_db(S)
                sr.swr, sr.sst = self.swk, self._ssim
            sr.rdk = self.rdk
            sr.tbk = self.tbk
            if self.tvl is not None:                                 # N2': V(buffer, last rung, c, rem) on this scenario's trace (same features as the pre-filter)
                sr.tv = 1.0
                sr.tvf = self._tvl_fn(env, tr)
            J.append(sr.values(S, self.lam))
        return np.asarray(J, float)

    def _rw_mask(self, comb: np.ndarray, traces: list[Any], S: B.St) -> np.ndarray:
        """srch_rw: -inf for every infeasible first-step up-switch (rw_infeasible at rw_rate); hold and down-switches are never masked."""
        rtt_ms = traces[0].samples[0].rtt_ms
        out = np.array(comb, float)
        for r in range(S.last + 1, len(out)):
            if rw_infeasible(S, r, self.rw_rate, rtt_ms, self.K, self.rw_alpha):
                out[r] = -np.inf
        return out

    def _tvl_fn(self, env: Any, tr: Any) -> Any:
        """N2': terminal value V on scenario trace tr (progF/n2/n2_tv.feats; c from the trace's mean rate over the next 16 s at the end state's time)."""
        N2 = self._n2
        bw = np.array([x.bandwidth_kbps for x in tr.samples], float)
        n, tick = len(bw), float(tr.tick_s)
        V = self.tvl

        def f(Sx: B.St) -> float:
            if Sx.nmax >= env.K - 1:
                return 0.0
            r16 = float(np.mean(bw[((Sx.t + np.arange(16) * tick) / tick).astype(int) % n]))
            return float(V([N2.feats(env, Sx, rate16=r16)])[0])
        return f

    def switch_db(self, S: B.St) -> np.ndarray:
        """N3c: per first rung r, |ssim_db[r][i] - ssim_db[last][i-1]| (dB) for r != last, 0 for r == last; i = S.ptr (the requested index); media table
        sim15/metrics_main/ssim_table.json (the gate's own ssim_db, index mod its length as ladder14's VMAF)."""
        if self._ssim is None:
            d = json.loads((HERE.parent / "sim15" / "metrics_main" / "ssim_table.json").read_text())["ssim_db"]
            self._ssim = np.array([d[str(r)] for r in range(len(d))], float)
        T = self._ssim
        i, n = int(S.ptr), T.shape[1]
        out = np.abs(T[:, i % n] - T[int(S.last), (i - 1) % n])
        out[int(S.last)] = 0.0
        return out

    def _comb(self, J: np.ndarray) -> np.ndarray:
        if self.traj_pool is not None:                               # N1': equal-weight mean over the sampled paths
            return J.mean(axis=0)
        return combine(J, self.risk, self.taus) if not self.fade_w else (1.0 - self.fade_w) * combine(J[:-1], self.risk, self.taus) + self.fade_w * J[-1]

    def _shared_values(self, traces: list[Any], S: B.St) -> np.ndarray:
        """audit-1 E3: for every first rung, one continuation (hold / +-jump) applied to ALL scenarios, chosen step by step on the combined objective
        (beam 1); returns J (K scenarios, n) of that common plan.  The non-shared search plans each scenario's continuation knowing its future."""
        srs = []
        for tr in traces:
            env = ScenEnv(tr, self.K)
            if self.fetch_rule is not None:
                from abr.eval.physics5 import penalized
                env.fetch = penalized(self.fetch_rule, 0.5)
            sr = RungValues(env, self.H, self.beam)
            sr.tv, sr.tvr, sr.tv_cap, sr.tv_ref, sr.jump = self.tv, self.tvr, self.tv_cap, self.tv_ref, self.jump
            srs.append(sr)
        E = srs[0].E
        seg = E.seg
        lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
        tvon = self.tv or self.tvr
        out = np.empty((len(srs), E.n))
        for r in range(E.n):
            nodes = []
            for sr in srs:
                S1, i1 = sr.adv(S, r)
                st = i1.rebuf + i1.startup_inc
                nodes.append((sr.vsum(S1, lo) - self.lam * st, S1, st))
            for _ in range(self.H):
                if nodes[0][1].nmax >= E.K - 1:
                    break
                last = nodes[0][1].last
                kids = (last, max(0, last - 1), min(E.n - 1, last + 1)) if self.jump == 1 else \
                    tuple([last] + [min(E.n - 1, max(0, last + d)) for a in range(1, self.jump + 1) for d in (-a, a)])
                best, best_v = None, -1e300
                for rr in dict.fromkeys(kids):
                    cand = []
                    for sr, (_, Sx, stx) in zip(srs, nodes):
                        S2, i2 = sr.adv(Sx, rr)
                        st2 = stx + i2.rebuf + i2.startup_inc
                        cand.append((sr.vsum(S2, lo) - self.lam * st2, S2, st2))
                    v = self._comb(np.array([[c[0] + (sr.tvf(c[1]) if tvon else 0.0)] for c, sr in zip(cand, srs)]))[0]
                    if v > best_v + 1e-12:
                        best, best_v = cand, v
                nodes = best
            for si, (sr, (v, Sx, _)) in enumerate(zip(srs, nodes)):
                out[si, r] = v + (sr.tvf(Sx) if tvon else 0.0)
        return out

    def choose(self, traces: list[Any], S: B.St) -> int:
        if self.tv_spread:                                           # audit-1 E5: spread-aware terminal value (restored after the decision)
            def m8(tr):
                return float(np.mean([s.bandwidth_kbps for s in tr.samples[:8]]))
            spread = float(np.log(max(m8(traces[len(self.taus) - 1]), 1.0) / max(m8(traces[0]), 1.0)))
            tv0 = self.tv
            self.tv = tv0 * min(2.0, spread / self.tv_spread)
            try:
                return self._choose(traces, S)
            finally:
                self.tv = tv0
        return self._choose(traces, S)

    def _choose(self, traces: list[Any], S: B.St) -> int:
        J = self._shared_values(traces, S) if self.shared else self.values_on(traces, S)
        comb = self._comb(J)
        if self.rw and S.playing and 3.0 <= S.buf < self.rw_bmax and not (S.abandon_until > S.t):
            comb = self._rw_mask(comb, traces, S)
        fs = True
        if self.fs_action and S.playing and not self.shared:         # N3: same search with the first step's fastSwitch off; per rung the better of the two (ties: on)
            self._first_fs = False
            try:
                c_off = self._comb(self.values_on(traces, S))
            finally:
                self._first_fs = True
            if self.rw and 3.0 <= S.buf < self.rw_bmax and not (S.abandon_until > S.t):
                c_off = self._rw_mask(c_off, traces, S)
            off_better = c_off > comb + 1e-12
            comb = np.where(off_better, c_off, comb)
        if self.swk and S.ptr > 0 and S.ptr > getattr(self, "swk0", 0):   # N3c (N7b: waived for the first swk0 decisions, S.ptr <= swk0): the candidate switch's expected switch-part |dSSIM| (dB) at the requested index, x kappa
            comb = comb - self.swk * self.switch_db(S)
        if self.hys:                                                 # srch_hys (X2 hys_screen.py: comb - mu * 1[r != last], first-max)
            comb = comb - self.hys * (np.arange(len(comb)) != int(S.last))
        r = pick(comb)
        if self.fs_action and S.playing and not self.shared:
            fs = not bool(off_better[r])
        self.last = {"J": J.tolist(), "comb": comb.tolist(), "rung": r, "fs": fs}
        return r


def rw_infeasible(S: B.St, r: int, rate_kbps: float, rtt_ms: float, K: int, alpha: float = 0.0) -> bool:
    """audit-2 step 1 (srch_rw, variant b): an up-switch to r (> S.last) at buffer >= 3 s is infeasible if the replacement chain dash.js starts plus the
    new segment, delivered at the constant rate ``rate_kbps`` with sim_b's own QC dead time per request and no abandonment, would stall
    (round-2 follow-up rw-soft: by more than alpha * buffer; alpha 0 = any stall)."""
    import abandon15 as A15
    env = ScenEnv(make_trace(np.full(N_TICKS, max(rate_kbps, 1.0)), rtt_ms, "rw"), K)
    env.fetch = A15.fetch_none
    _, inf = B.advance(env, S, r)
    return inf.rebuf + inf.startup_inc > 1e-9 + alpha * S.buf


class DebugWorld:
    """Tests only: the true trace and a shadow of the exact sim_b state (advanced with the policy's own choices; exact while the world executes the A1
    abandonment rule, as oracle B's world does)."""

    def __init__(self, trace: Any, mode: str, K: int = 50) -> None:
        if mode not in ("true_state", "true_trace"):
            raise ValueError(mode)
        self.trace, self.mode, self.K = trace, mode, K
        self.E = ScenEnv(trace, K)
        self.first: int | None = None
        self.reset()

    def reset(self) -> None:
        self.S = self.E.init_state()
        self.diffs: list[dict[str, Any]] = []

    def advance(self, rung: int) -> None:
        self.S, _ = B.advance(self.E, self.S, int(rung))
