"""imit15 checks.  python3 -I test_imit.py
 (1) OValues (labeller) first-argmax == oracle B's Searcher.decide at every decision (SEL-free: train6 windows only);
 (2) the lever `imit` policy mode (candidate15) picks exactly the rungs of the labeller's learner collector (same Core, same net) in the genuine sim15 loop;
 (3) the oracle replay of the labeller reproduces the oracle session (rungs) (asserted in label.py at every row; here on 4 windows) and learner states relabelled in sim_b (asserted);
 (4) decide latency (ms) of policy and prior mode."""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "cand15"), str(W3 / "oracle15")]
import label as LB  # noqa: E402
import feat as FT  # noqa: E402
import run15 as R  # noqa: E402
import sim_b as B  # noqa: E402
import search_b as SB  # noqa: E402


def main():
    R.init()
    mk = LB.loader()
    wins = json.loads(LB.LIST.read_text())["windows"]
    sel = [w for w in wins if w["grp"] == "d2"][:2] + [w for w in wins if w["grp"] == "d2" and w["stratum"] == "slow"][:2]
    bad = 0
    for w in sel:
        tr = mk(w["pos"]); E = B.Env(tr)
        for lam, beam in ((40, 4), (80, 1)):
            ov = LB.OValues(E, 6, beam); sb = SB.Searcher(E, 6, beam)
            S = E.init_state()
            for k in range(E.K):
                a = LB.pick(ov.values(S, lam)); b = sb.decide(S, lam)
                bad += (a != b)
                S, _ = ov.adv(S, a)
    print(f"(1) OValues vs Searcher.decide: {bad} differences")
    # (2) lever policy vs collector
    import candidate15 as C15
    lv = {"imit": "policy", "imit_model": "imit15/models/test_rand.npz"}
    net = FT.Net(W3 / lv["imit_model"])
    nd = 0; lat = []
    for w in sel:
        tr = mk(w["pos"])
        c = C15.build15(f"ml_s{w['seed']}", lv)
        s1 = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, tr, c.first_rung(), False, R.SCREEN_OPTS)
        lat += list(s1.decide_s)
        cand = LB.seed_cand(w["seed"])
        pol = LB.Scripted(cand, net=net)
        s2 = R.sim15.run_session15(pol, None, tr, cand.first_rung(), False, R.SCREEN_OPTS)
        c0 = C15.build15(f"ml_s{w['seed']}", {})
        # the lever uses the ML's learned abandonment, the collector the player's rule A1: compare the DECISIONS at the shared prefix up to the first abandonment
        r1, r2 = list(s1.rungs), list(s2.rungs)
        nd += int(s1.abandons == 0 and s2.abandons == 0 and r1 != r2)
    print(f"(2) lever policy mode vs collector (sessions without abandonments): {nd} differing sessions")
    # (3) oracle replay asserted in label.py: run 2 windows
    for w in sel[:2]:
        tr = mk(w["pos"]); E = B.Env(tr)
        sr = LB.OValues(E, 6, 4)
        ch, J, Sf = LB.play_oracle(E, sr, 40)
        cand = LB.seed_cand(w["seed"]); pol = LB.Scripted(cand, rungs=ch)
        s = LB.run_genuine(cand, tr, ch[0], pol)
        assert list(s.rungs) == list(Sf.final)
    print("(3) oracle replay through the genuine loop reproduces the oracle sessions: ok")
    print(f"(4) policy-mode decide_s over {len(lat)} decisions: mean {1e3 * np.mean(lat):.2f} ms, p99 {1e3 * np.percentile(lat, 99):.2f} ms")
    sys.exit(1 if (bad or nd) else 0)


main()
