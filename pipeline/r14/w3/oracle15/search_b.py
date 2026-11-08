"""Oracle B: receding-horizon search oracle on the true trace, with sim15 physics (sim_b) as the model.

At each new-segment decision (including segment 0) every rung r is tried as the first rung: advance the exact state (replacement requests, quality-change dead
time, abandonment) to deliver the segment, then roll out H further segments, each continuation segment picking among {hold, -1, +1} relative to the last delivered
rung by the cumulative objective (beam width ``beam``; beam 1 = greedy by the objective, ties -> hold):

    J = sum over unplayed segments (index >= playhead segment at the decision) of VMAF[final rung] - lam * (stall seconds + startup delay) over the rollout

final rungs include replacements that land before playback (sim15 rule).  The first rung with the best J is played for real (ties -> lower rung).  A lower bound
of the true clairvoyant optimum (greedy continuation, finite horizon, no terminal value), not the optimum.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import sim_b as B  # noqa: E402


class Searcher:
    def __init__(self, E: B.Env, H: int = 6, beam: int = 1) -> None:
        self.E, self.H, self.beam = E, H, beam
        self.memo: dict[tuple, tuple] = {}
        self.calls = 0
        self.hits = 0

    def adv(self, S: B.St, r: int) -> tuple[B.St, B.Info]:
        k = (S.key(), r)
        v = self.memo.get(k)
        self.calls += 1
        if v is None:
            v = self.memo[k] = B.advance(self.E, S, r)
        else:
            self.hits += 1
        return v

    def vsum(self, S: B.St, lo: int) -> float:
        V, f = self.E.vmaf, S.final
        return sum(V[i][f[i]] for i in range(lo, S.nmax + 1))

    def decide(self, S: B.St, lam: float) -> int:
        E = self.E
        seg = E.seg
        lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
        best_r, best_j = 0, -1e300
        for r in range(E.n):
            S1, i1 = self.adv(S, r)
            nodes = [(self.vsum(S1, lo) - lam * (i1.rebuf + i1.startup_inc), S1, i1.rebuf + i1.startup_inc)]
            for _ in range(self.H):
                if nodes[0][1].nmax >= E.K - 1:
                    break
                cand = []
                seen = set()
                for _, Sx, stx in nodes:
                    for rr in dict.fromkeys((Sx.last, max(0, Sx.last - 1), min(E.n - 1, Sx.last + 1))):     # hold first
                        S2, i2 = self.adv(Sx, rr)
                        kk = S2.key()
                        if kk in seen:
                            continue
                        seen.add(kk)
                        st2 = stx + i2.rebuf + i2.startup_inc
                        cand.append((self.vsum(S2, lo) - lam * st2, S2, st2))
                cand.sort(key=lambda x: -x[0])
                nodes = cand[: self.beam]
            j = nodes[0][0]
            if j > best_j + 1e-12:
                best_j, best_r = j, r
        return best_r


def run_session(E: B.Env, srch: Searcher, lam: float) -> dict[str, Any]:
    S = E.init_state()
    rung_choice, buffers, downloads, rebuf = [], [], [], []
    nreq = redo_req = 0
    redo_kbit = tot_kbit = 0.0
    for k in range(E.K):
        r = srch.decide(S, lam)
        rung_choice.append(r)
        S, inf = srch.adv(S, r)
        buffers.append(inf.pre_buffer)
        downloads.append(inf.dl_s)
        rebuf.append(inf.rebuf)
        nreq += inf.n_requests
        redo_req += inf.n_requests - 1
        redo_kbit += inf.redo_kbit
        tot_kbit += inf.total_kbit
    return dict(choice=rung_choice, final=tuple(S.final), rebuf=tuple(rebuf), buffers=tuple(buffers), downloads=tuple(downloads), startup=S.startup,
                wrapped=max(0.0, S.t_last_new - E.trace.duration_s), capped=S.capped, abandons=S.abandons, requests=nreq, redo_requests=redo_req,
                redo_kbit=redo_kbit, total_kbit=tot_kbit)


def to_session(E: B.Env, o: dict[str, Any]) -> Any:
    from abr.eval.metrics import Session
    s = Session(rungs=tuple(int(x) for x in o["final"]), rebuffer_s=tuple(o["rebuf"]), ladder=E.ladder, scenario=E.trace.name, seed=E.trace.seed,
                startup_s=o["startup"], buffer_before_s=tuple(o["buffers"]), download_s=tuple(o["downloads"]), decide_s=(), wrapped_s=o["wrapped"],
                capped_downloads=o["capped"], abandons=o["abandons"])
    st = dict(requests=o["requests"], redo_requests=o["redo_requests"], redo_bytes=o["redo_kbit"] * 1000 / 8, total_bytes=o["total_kbit"] * 1000 / 8)
    object.__setattr__(s, "sim15", st)
    return s
