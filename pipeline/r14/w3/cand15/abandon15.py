"""Audit-1 E1: abandonment rules for the ML world (lever ab_rule).  Development only.

All three return a FetchRule with the signature of abr.eval.abandon.fetch_a1 (sim15 wraps it with physics v5's penalized(rule, 0.5) like any rule; dash.js's
ABANDON_LOAD lock of 10 s after an abandonment is applied by the simulator / the player, not here).

- ``fetch_none``: never abandons (diagnostic: the cost/benefit of abandonment as a whole).
- ``learned_refetch``: the ML's learned trigger (abandon11.fetch_learned11, same net, threshold and options) but the refetch rung is ``floor(rung)`` instead of 0
  (diagnostic 'floor2': max(1, rung - 2)).
- ``PlannerAbandon``: planner-owned abandonment.  At every whole second k of a new-segment download (rung > 0, playing; the same checks as the learned rule),
  if the download is behind the median scenario, the planner compares J(continue) with J(abandon now and refetch at r') for every r' < rung, using srch's own
  model (oracle15/sim_b, incl. the 10-s ABANDON_LOAD lock) on the decision's scenario paths, each SPLICED with the bytes actually delivered so far (the first
  k seconds of every scenario = the observed per-second delivery); J = the srch objective (sum VMAF of the unplayed segments - lam * stall s + terminal value)
  of the forced first step plus the usual H-step continuation; scenarios combined by srch's risk measure.  It abandons to the best r' if that beats continuing
  by more than ``margin`` (VMAF points).  Stale queue bytes on the abandon path: fill * the policy's own queue estimate (as the learned rule's usefulness test).
"""
from __future__ import annotations

import math
from typing import Any

import numpy as np

from abr.eval.abandon import MIN_ELAPSED_S, Fetch, _deliver


def fetch_none(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float, playing: bool, wrap: bool) -> Fetch:
    end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
    return Fetch(rung, end - t0, end - t0, False, 0.0, capped)


def learned_refetch(policy: Any, net: Any, threshold: float, margin_s: float, fill: float, guard_s: float, min_k: float, steady_min_k: float, persist: int,
                    floor: Any) -> Any:
    """abandon11.fetch_learned11 with the refetch rung floor(rung) (0 in the original)."""
    import abr.eval.abandon11 as A11                     # session_context / queue_estimate looked up at call time: srch15's per-decision memo applies
    from abr.eval.abandon9 import N_PROGRESS, progress_features2
    from abr.eval.abandon11 import condition11

    def rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap):
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        ctx, lvl, rtt_ms = A11.session_context(policy)
        if len(net.mu) <= N_PROGRESS + len(ctx):
            raise ValueError("learned_refetch needs a progress_features2 trigger")
        q = fill * A11.queue_estimate(policy)
        k, prev, rates, run = MIN_ELAPSED_S, 0.0, [], 0
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            rates.append(got - prev)
            x = progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung, len(sizes), ctx, lvl, rtt_ms)
            prev = got
            run = run + 1 if condition11(net, x, threshold, sizes, rung, got, rates, k, rtt_s, buffer_s, q, margin_s, guard_s, min_k, steady_min_k) else 0
            if run >= persist:
                r2 = int(min(rung - 1, max(0, floor(rung))))
                t1 = t0 + k
                end2, _, capped2 = _deliver(trace, t1, sizes[r2], rtt_s, wrap)
                return Fetch(r2, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule


def imm_decide(k: float, got: float, rung: int, sizes: Any, buffer_s: float, rtt_s: float) -> int | None:
    """Audit-2 step 2, ab_rule 'imm' (physics-only rescue abandonment), one check at second k of a new-segment download of ``rung`` (> 0, playing):
    g = in-flight rate got / max(k - rtt_s, 1e-3) (kbit/s, floored at 1); b = buffer_s - k (buffer left at the check);
    stall(continue) = max(0, (size[rung] - got) / g - b); stall(refetch r') = max(0, rtt_s + size[r'] / g - b) (same rate);
    r* = the highest r' < rung that fits (stall 0), else 0.  Returns r* if stall(continue) > stall(r*), else None.  No learned part, no forecast."""
    g = max(1.0, got / max(k - rtt_s, 1e-3))
    b = buffer_s - k
    st_c = max(0.0, (float(sizes[rung]) - got) / g - b)
    if st_c <= 0.0:
        return None
    st = [max(0.0, rtt_s + float(sizes[r]) / g - b) for r in range(rung)]
    fit = [r for r in range(rung) if st[r] <= 0.0]
    r2 = fit[-1] if fit else 0
    return r2 if st_c > st[r2] else None


def fetch_imm(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float, playing: bool, wrap: bool) -> Fetch:
    """ab_rule 'imm' as a sim fetch rule (world and srch_abm model; the browser uses ImmStepwise: same decisions by construction)."""
    end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
    if rung == 0 or not playing:
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    k = MIN_ELAPSED_S
    while t0 + k < end:
        _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
        r2 = imm_decide(k, got, rung, sizes, buffer_s, rtt_s)
        if r2 is not None:
            t1 = t0 + k
            end2, _, capped2 = _deliver(trace, t1, sizes[r2], rtt_s, wrap)
            return Fetch(r2, end2 - t0, end2 - t1, True, k, capped2)
        k += 1.0
    return Fetch(rung, end - t0, end - t0, False, 0.0, capped)


class ImmStepwise:
    """The browser decider's stepwise form of ab_rule 'imm' (Learned11/Learned13 protocol: start(...), check(k, got, rtt_s) -> bool; after True,
    ``refetch`` holds the rung, as abandon13.Learned13)."""

    def __init__(self) -> None:
        self.active, self.refetch = False, 0

    def start(self, rung: int, sizes: Any, seg_s: float, buffer_s: float, playing: bool) -> None:
        self.active = rung > 0 and playing
        self.rung, self.sizes, self.buffer_s, self.k, self.refetch = rung, list(sizes), float(buffer_s), MIN_ELAPSED_S, 0

    def check(self, k: float, got: float, rtt_s: float) -> bool:
        if not self.active:
            return False
        if abs(k - self.k) > 1e-9:
            raise ValueError(f"checks come every whole second: expected k={self.k}, got {k}")
        self.k = k + 1.0
        r2 = imm_decide(k, got, self.rung, self.sizes, self.buffer_s, rtt_s)
        if r2 is None:
            return False
        self.active, self.refetch = False, r2
        return True


class NeverStepwise:
    """The browser decider's stepwise form of ab_rule 'never' (Learned11's protocol: start(...), check(k, got, rtt_s) -> bool): never fires.  Not None:
    None means dash.js' own AbandonRequestsRule (A1) in W1's harness."""

    active = False

    def start(self, rung: int, sizes: Any, seg_s: float, buffer_s: float, playing: bool) -> None:
        self.active = False

    def check(self, k: float, got: float, rtt_s: float) -> bool:
        return False


class _Forced:
    """sim_b Env.fetch for one rollout: the first call returns the forced outcome of the option, later calls go to the model's fetch rule."""

    def __init__(self, first: Any, model: Any) -> None:
        self.first, self.model = first, model

    def __call__(self, *a: Any) -> Fetch:
        if self.first is not None:
            f, self.first = self.first, None
            return f
        return self.model(*a)


class PlannerAbandon:
    """Planner-owned abandonment (module docstring).  ``pol`` = candidate15.ReplAwarePolicy (srch); it stores the decision context in ``pol._abp_ctx``."""

    def __init__(self, pol: Any, margin: float = 0.0, fill: float = 0.5) -> None:
        self.pol, self.margin, self.fill = pol, float(margin), float(fill)
        self.n_checks = self.n_consults = self.n_fires = 0

    # -- the scenario paths of the decision, spliced with the observed delivery ---------------------------------------------------------------
    @staticmethod
    def _splice(scen: Any, obs: list[float], rtt_s: float) -> Any:
        import srch15 as SR
        bw = np.array([s.bandwidth_kbps for s in scen.samples], float)
        j = len(obs)
        if j:
            o = np.asarray(obs, float)
            o[0] = o[0] / max(1.0 - rtt_s, 1e-3) if rtt_s < 1.0 else o[0]
            bw[:j] = np.maximum(o, 1.0)
        return SR.make_trace(bw, scen.samples[0].rtt_ms, "spliced")

    def _values(self, scen: list[Any], S: Any, rung: int, sizes: Any, k: float, got: float, obs: list[float], rtt_s: float, q: float) -> np.ndarray:
        """(K scenarios, 1 + rung) objective: column 0 = continue, column 1 + r' = abandon now, refetch at r'."""
        import sim_b as B
        import srch15 as SR
        from abr.eval.physics5 import penalized
        sr0 = self.pol._srch
        lam = sr0.lam
        seg = None
        J = np.empty((len(scen), 1 + rung))
        for si, sc in enumerate(scen):
            tr = self._splice(sc, obs, rtt_s)
            model = penalized(sr0.fetch_rule, 0.5) if sr0.fetch_rule is not None else None
            for oi in range(1 + rung):
                env = SR.ScenEnv(tr, sr0.K)
                seg = env.seg
                if oi == 0:
                    end, _, capped = _deliver(tr, 0.0, sizes[rung], rtt_s, False)
                    first = Fetch(rung, end, end, False, 0.0, capped)
                else:
                    r2 = oi - 1
                    stale = min(q, max(0.0, sizes[rung] - got))
                    end, _, capped = _deliver(tr, k, stale + sizes[r2], 2.0 * rtt_s, False)
                    first = Fetch(r2, end, end - k, True, k, capped)
                env.fetch = _Forced(first, model or env.fetch)
                sr = SR.RungValues(env, sr0.H, sr0.beam)
                sr.tv, sr.tvr, sr.tv_cap, sr.tv_ref = sr0.tv, sr0.tvr, sr0.tv_cap, sr0.tv_ref
                lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
                S1, i1 = B.advance(env, S, rung)
                nodes = [(sr.vsum(S1, lo) - lam * (i1.rebuf + i1.startup_inc), S1, i1.rebuf + i1.startup_inc)]
                for _ in range(sr0.H):
                    if nodes[0][1].nmax >= env.K - 1:
                        break
                    cand, seen = [], set()
                    for _, Sx, stx in nodes:
                        for rr in dict.fromkeys((Sx.last, max(0, Sx.last - 1), min(env.n - 1, Sx.last + 1))):
                            S2, i2 = sr.adv(Sx, rr)
                            kk = S2.key()
                            if kk in seen:
                                continue
                            seen.add(kk)
                            st2 = stx + i2.rebuf + i2.startup_inc
                            cand.append((sr.vsum(S2, lo) - lam * st2, S2, st2))
                    cand.sort(key=(lambda x: -x[0]) if not (sr.tv or sr.tvr) else (lambda x: -(x[0] + sr.tvf(x[1]))))
                    nodes = cand[: sr0.beam]
                J[si, oi] = nodes[0][0] + (sr.tvf(nodes[0][1]) if (sr.tv or sr.tvr) else 0.0)
        return J

    def rule(self, trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        import srch15 as SR
        from abr.eval.abandon10 import queue_estimate
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        ctx = getattr(self.pol, "_abp_ctx", None)
        if rung == 0 or not playing or ctx is None:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        scen = ctx["traces"]
        S = SR.rebuild_state(self.pol._srch.K, ctx["k"], buffer_s, True, rung, ctx["rungs"], ctx["ab_rem"])
        q = self.fill * queue_estimate(self.pol.inner)
        med = scen[-1]                                                  # q_set ordered low -> high: the last scenario is the median
        k, prev, obs = MIN_ELAPSED_S, 0.0, []
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            obs.append(got - prev)
            prev = got
            self.n_checks += 1
            exp_med = _deliver(med, 0.0, sizes[rung], rtt_s, False, stop_at=k)[1]
            if got < exp_med:                                          # behind the median scenario: ask the planner
                self.n_consults += 1
                J = self._values(scen, S, rung, sizes, k, got, obs, rtt_s, q)
                comb = SR.combine(J, self.pol._srch.risk)
                best = int(np.argmax(comb[1:])) + 1 if rung > 0 else 0
                if comb[best] > comb[0] + self.margin:
                    self.n_fires += 1
                    r2 = best - 1
                    t1 = t0 + k
                    end2, _, capped2 = _deliver(trace, t1, sizes[r2], rtt_s, wrap)
                    return Fetch(r2, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
