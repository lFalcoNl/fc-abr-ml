"""strat16: scenario-tree / robust search, adaptive horizon, learned terminal value.  Development only.  Subclasses search15.srch15.Srch (which is pinned by freeze
configs and is NOT edited); instantiated by candidate15 only when an ``s16_*`` lever is on (every s16 lever off = srch15.Srch itself = bit-identical).

1. TREE (s16_tree "3-2", s16_dt 4):  the scenario set of srch is K parallel quantile curves (regime a for the whole horizon).  The tree is a stylised branching of the
   regime in time: level j (j = 1..L, n_j branches) is active from t = (j-1) * dt seconds after the decision, the LAST level persists ("then fixed").  Level j draws one of
   n_j quantile rows of the q_set (n = 3: all, n = 2: lowest + highest (= median), n = 1: the median row); leaf (a_1..a_L) has bandwidth bw[t] = per-second bandwidth of the
   cumulative-capacity curve of row a_j  for t in level j, and probability = prod_j p_j(a_j), p_j = quantile-bin masses (edges at the midpoints of the taus, 0 and 1;
   P05/P20/P50 -> 0.125/0.225/0.65).  Every leaf is a synthetic 1-s-tick Trace searched by sim_b exactly as srch's scenarios (same ScenEnv, same state rebuild).
   NOTE (honest): the continuation inside a leaf is optimised with the leaf's own future known (as in srch: each scenario is searched separately), i.e. not
   non-anticipative beyond the first rung; the tree only widens/diversifies the futures over which the FIRST rung is averaged.
2. RISK (s16_alpha):  combined objective over the leaves with their probabilities: alpha = 1 expectation, alpha < 1 CVaR_alpha (mean of the worst alpha probability mass,
   fractional atoms).  With a tree and no alpha: expectation.  Without a tree, alpha applies to the 3 srch scenarios (same bin probabilities).  No alpha: srch_risk as before.
3. ADAPTIVE HORIZON (s16_ah 1, s16_ah_lo 4, s16_ah_hi 10, s16_ah_sp 0):  H = clip(round(buf/2) + 2 - round(sp * spread), lo, hi), buf = the decision's buffer (s), spread = mean over
   grid seconds 2..64 of log(rate_P50 / rate_P05) of the forecaster (0 = ignore).
4. VALUE FUNCTION (s16_vf path, s16_vf_w 1):  the final beam nodes of every rollout are re-ranked by J + w * y_hat * rem_eff(k_end) (strat16/vf.py); y_hat from the numpy MLP on the
   leaf features (root context + leaf state), batched over all leaves of the decision in one matrix product.  The model's lambda must equal srch_lam.
5. Per-segment VMAF lookahead: J already is the sum of the REAL per-segment VMAF (ladder14.VMAF[final rung][segment]) of all unplayed segments incl. the rollout ones (RungValues.vsum).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "search15"), str(HERE)]
import srch15 as SR  # noqa: E402
import sim_b as B  # noqa: E402

N_TICKS16 = 256


def bin_probs(taus) -> np.ndarray:
    t = np.asarray(taus, float)
    edges = np.concatenate([[0.0], (t[:-1] + t[1:]) / 2.0, [1.0]])
    return np.diff(edges)


def parse_tree(spec: str) -> list[int]:
    try:
        ns = [int(x) for x in str(spec).split("-")]
    except ValueError:
        raise ValueError(f"s16_tree {spec!r}, expected e.g. '3-2'")
    if not ns or any(n < 1 or n > 3 for n in ns):
        raise ValueError(f"s16_tree {spec!r}: branch counts must be 1..3 (rows of the q_set)")
    return ns


def level_rows(n: int, K: int) -> list[int]:
    return [K - 1] if n == 1 else [int(round(x)) for x in np.linspace(0, K - 1, n)]


def adaptive_H(buf: float, spread: float, lo: int, hi: int, sp: float) -> int:
    return int(min(hi, max(lo, round(buf / 2.0) + 2 - round(sp * spread))))


def risk_probs(J: np.ndarray, p: np.ndarray, alpha: float) -> np.ndarray:
    """J (L leaves, n rungs), p (L,) -> (n,): CVaR_alpha (mean of the worst alpha probability mass); alpha >= 1: the expectation."""
    p = np.asarray(p, float) / np.sum(p)
    if alpha >= 1.0:
        return p @ J
    order = np.argsort(J, axis=0, kind="stable")
    out = np.empty(J.shape[1])
    for r in range(J.shape[1]):
        o = order[:, r]
        cp = np.cumsum(p[o])
        w = np.clip(alpha - (cp - p[o]), 0.0, p[o])           # mass of each atom inside the worst alpha
        out[r] = (w * J[o, r]).sum() / alpha
    return out


class RungValues16(SR.RungValues):
    """srch15.RungValues with ``finals``: the final beam of every first rung (J, terminal value, end state), the loop being a copy of RungValues.values."""

    def finals(self, S: B.St, lam: float) -> list[list[tuple[float, float, B.St]]]:
        E = self.E
        seg = E.seg
        use_tv = bool(self.tv or self.tvr)
        lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
        out = []
        for r in range(E.n):
            S1, i1 = self.adv(S, r)
            nodes = [(self.vsum(S1, lo) - lam * (i1.rebuf + i1.startup_inc), S1, i1.rebuf + i1.startup_inc)]
            for _ in range(self.H):
                if nodes[0][1].nmax >= E.K - 1:
                    break
                cand = []
                seen = set()
                for _, Sx, stx in nodes:
                    for rr in dict.fromkeys((Sx.last, max(0, Sx.last - 1), min(E.n - 1, Sx.last + 1))):
                        S2, i2 = self.adv(Sx, rr)
                        kk = S2.key()
                        if kk in seen:
                            continue
                        seen.add(kk)
                        st2 = stx + i2.rebuf + i2.startup_inc
                        cand.append((self.vsum(S2, lo) - lam * st2, S2, st2))
                cand.sort(key=(lambda x: -x[0]) if not use_tv else (lambda x: -(x[0] + self.tvf(x[1]))))
                nodes = cand[: self.beam]
            out.append([(n[0], self.tvf(n[1]) if use_tv else 0.0, n[1]) for n in nodes])
        return out


class Srch16(SR.Srch):
    def __init__(self, lam: float, H: int, beam: int, q_name: str, risk: str, n_segments: int = 50, tv: float = 0.0, tvr: float = 0.0, tv_cap: float = 20.0,
                 tv_ref: float = 8.0, tree: str | None = None, tree_dt: float = 4.0, alpha: float | None = None, ah: bool = False, ah_lo: int = 4, ah_hi: int = 10,
                 ah_sp: float = 0.0, vf: str | Path | None = None, vf_w: float = 1.0) -> None:
        super().__init__(lam, H, beam, q_name, risk, n_segments, tv, tvr, tv_cap, tv_ref)
        self.tree = parse_tree(tree) if tree else None
        self.dt = int(round(tree_dt))
        if self.tree and self.dt < 1:
            raise ValueError("s16_dt >= 1")
        if alpha is not None and not (0.0 < alpha <= 1.0):
            raise ValueError(f"s16_alpha {alpha}")
        self.alpha = alpha
        self.ah, self.ah_lo, self.ah_hi, self.ah_sp = bool(ah), int(ah_lo), int(ah_hi), float(ah_sp)
        if self.ah and not (1 <= self.ah_lo <= self.ah_hi):
            raise ValueError("s16_ah_lo <= s16_ah_hi")
        self.vf_w = float(vf_w)
        self.vf = None
        self.n_ticks = N_TICKS16 if (self.tree or self.ah) else SR.N_TICKS
        self.probs: np.ndarray | None = None
        self.spread = 0.0
        self._x_root: np.ndarray | None = None
        if vf:
            import vf as VF
            self._VF = VF
            self.vf = VF.VFNet(vf)
            if abs(self.vf.lam - self.lam) > 1e-9:
                raise ValueError(f"vf model trained for lambda {self.vf.lam}, srch_lam {self.lam}")
            self.tab = VF.Tables()
            self.core = None

    # ---- scenario set -------------------------------------------------------------------------------------------------------------------
    def scenario_traces(self, rates: np.ndarray, grid: np.ndarray, taus6: np.ndarray, rtt_ms: float) -> list[Any]:
        rows = self.row_index(taus6)
        K = len(rows)
        lo, hi = rows[0], rows[-1]
        self.spread = float(np.mean(np.log(np.maximum(rates[hi], 1.0) / np.maximum(rates[lo], 1.0))[1:]))
        if self.tree is None:
            self.probs = bin_probs(self.taus)
            return [SR.make_trace(SR.scenario_bw(grid, rates[i], self.n_ticks), rtt_ms, f"scen{q}") for i, q in zip(rows, self.taus)]
        bws = [SR.scenario_bw(grid, rates[i], self.n_ticks) for i in rows]
        sel = [level_rows(n, K) for n in self.tree]
        pl = [bin_probs([self.taus[j] for j in s]) for s in sel]
        traces, probs = [], []

        def rec(level: int, choice: list[int], p: float) -> None:
            if level == len(self.tree):
                bw = np.empty(self.n_ticks)
                for t in range(self.n_ticks):
                    bw[t] = bws[choice[min(t // self.dt, len(choice) - 1)]][t]
                traces.append(SR.make_trace(bw, rtt_ms, "leaf" + "".join(map(str, choice))))
                probs.append(p)
                return
            for j, a in enumerate(sel[level]):
                rec(level + 1, choice + [a], p * pl[level][j])
        rec(0, [], 1.0)
        self.probs = np.asarray(probs) / np.sum(probs)
        return traces

    # ---- value-function context (root decision) ------------------------------------------------------------------------------------------
    def begin(self, inner: Any, state: Any, k: int, table: np.ndarray, lvl: float, abandoned: bool | None, first_rung: int) -> None:
        """Called by candidate15 after the forecast table of the decision exists (before choose): the root feature vector of imit15/feat.py."""
        if self.vf is None:
            return
        import feat as FT
        if self.core is None:
            self.core = FT.Core(first_rung)
        if k == 1:
            self.core.reset()
        last = int(state.last_rung)
        self.core.obs.begin(state, k, self.core.L.target_s(last, self.core.n), abandoned)
        self._x_root = FT.build(self.core.obs, state, k, table, lvl, self.core.vmaf, self.core.taus6)

    def commit(self, rung: int) -> None:
        if self.vf is not None and self.core is not None:
            self.core.commit(int(rung))

    # ---- objective ----------------------------------------------------------------------------------------------------------------------
    def H_for(self, S: B.St) -> int:
        return adaptive_H(S.buf, self.spread, self.ah_lo, self.ah_hi, self.ah_sp) if self.ah else self.H

    def values_on(self, traces: list[Any], S: B.St) -> np.ndarray:
        H = self.H_for(S)
        self.H_used = H
        fin = []
        for tr in traces:
            sr = RungValues16(SR.ScenEnv(tr, self.K), H, self.beam)
            sr.tv, sr.tvr, sr.tv_cap, sr.tv_ref = self.tv, self.tvr, self.tv_cap, self.tv_ref
            fin.append(sr.finals(S, self.lam))
        if self.vf is None:
            return np.asarray([[f[0][0] + f[0][1] for f in per] for per in fin], float)
        flat = [(a, r, i, nd) for a, per in enumerate(fin) for r, nodes in enumerate(per) for i, nd in enumerate(nodes)]
        sts = [nd[2] for *_, nd in flat]
        buf = np.array([s.buf for s in sts]); pl = np.array([s.playing for s in sts]); la = np.array([s.last for s in sts])
        ke = np.array([s.nmax + 1 for s in sts]); ab = np.array([max(0.0, s.abandon_until - s.t) for s in sts])
        M = self._VF.leaf_matrix(self._x_root, buf, pl, la, ke, ab, self.tab)
        V = self.vf(M) * self._VF.rem_eff(ke, self.K) * (ke < self.K)
        J = np.full((len(fin), len(fin[0])), -1e300)
        for (a, r, i, nd), v in zip(flat, V):
            J[a, r] = max(J[a, r], nd[0] + nd[1] + self.vf_w * float(v))
        self.last_vf = V
        return J

    def choose(self, traces: list[Any], S: B.St) -> int:
        J = self.values_on(traces, S)
        if self.alpha is not None or self.tree is not None:
            comb = risk_probs(J, self.probs, 1.0 if self.alpha is None else self.alpha)
        else:
            comb = SR.combine(J, self.risk)
        r = SR.pick(comb)
        self.last = {"J": J.tolist(), "comb": comb.tolist(), "rung": r, "H": self.H_used, "leaves": len(traces)}
        return r
