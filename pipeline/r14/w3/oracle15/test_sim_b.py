"""Equivalence of sim_b.advance with sim15._simulate15 (svc family, SCREEN_OPTS): scripted rung sequences (random walks with jumps) on SEL windows.
Compares the Session fields bit for bit.  python3 -I test_sim_b.py [n_windows]"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cand15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import sim_b as B  # noqa: E402


class Scripted:
    def __init__(self, rungs): self.r, self.k = rungs, 0
    name = "scripted"
    def reset(self): self.k = 0
    def decide(self, state):
        self.k += 1
        return int(self.r[self.k])


def fields(s):
    return dict(rungs=tuple(s.rungs), rebuffer_s=tuple(s.rebuffer_s), startup_s=s.startup_s, buffer_before_s=tuple(s.buffer_before_s),
                download_s=tuple(s.download_s), wrapped_s=s.wrapped_s, capped_downloads=s.capped_downloads, abandons=s.abandons)


def session_b(E, rungs):
    S = E.init_state()
    buffers, downloads, rebuf = [], [], []
    for k in range(E.K):
        S, inf = B.advance(E, S, rungs[k])
        buffers.append(inf.pre_buffer); downloads.append(inf.dl_s); rebuf.append(inf.rebuf)
    return dict(rungs=tuple(S.final), rebuffer_s=tuple(rebuf), startup_s=S.startup, buffer_before_s=tuple(buffers), download_s=tuple(downloads),
                wrapped_s=max(0.0, S.t_last_new - E.trace.duration_s), capped_downloads=S.capped, abandons=S.abandons)


def main():
    nw = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    S.set_list("sel"); R.init(); mk = S.loader()
    wins = json.loads(S.LIST.read_text())["windows"]
    rng = np.random.default_rng(1)
    ok = 0; tot = 0; reqs = 0; abn = 0; nrep = 0
    idxs = list(range(0, 600, 600 // (nw // 2))) [: nw // 2] + list(range(600, 1200, 600 // (nw - nw // 2)))[: nw - nw // 2]
    for wi in idxs:
        w = wins[wi]; tr = mk(w["set"], w["pos"])
        E = B.Env(tr)
        for rep in range(3):
            r = [int(rng.integers(0, 8))]
            for _ in range(49):
                step = rng.choice([0, 0, 1, -1, 2, -2, 3, -3, 5])
                r.append(int(min(7, max(0, r[-1] + step))))
            pol = Scripted(r)
            s = R.sim15.run_session15(pol, None, tr, r[0], False, R.SCREEN_OPTS)
            a, b = fields(s), session_b(E, r)
            tot += 1
            same = all(a[k] == b[k] for k in a)
            if not same:
                print("MISMATCH", wi, rep, [k for k in a if a[k] != b[k]])
            ok += same
            reqs += s.sim15["requests"]; abn += s.abandons; nrep += s.sim15["redo_requests"]
    print(f"{ok}/{tot} identical; requests {reqs}, replacement requests {nrep}, abandons {abn}")
    sys.exit(0 if ok == tot else 1)


if __name__ == "__main__":
    main()
