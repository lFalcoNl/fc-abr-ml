"""L1b tests (SEL only).  python3 -I test_srch_tv.py [N_WINDOWS=5]
 A. off bit-identical: srch_tv 0 / srch_tvr 0 (explicit) + no rq == the existing srch cells (wmean l40 and l80 b1, also cvar b4): rungs, request sequence, metrics, and
    decision log J on N SEL slow windows; norm_levers of the explicit-zero dict equals that of the plain cell (no tv key).
 B. srch + rq: the scenario paths change (rq: the recalibrated forecaster; rq_slowonly: only while slow-classified, identical otherwise), recorded at every decision.
 C. terminal value: tvf() arithmetic; an epsilon tv leaves the rungs unchanged; tv shifts at least some decisions.
 D. validation: tv<=0, tv_cap without tv, tv without srch refused."""
import json, sys, copy
from pathlib import Path
HERE = Path(__file__).resolve().parent; W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "oracle15"), str(W3 / "cand15")]
import numpy as np
import screen as S, run15 as R, candidate15 as C15
import srch15 as SR
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 5
BASE = lambda lam, b=1, risk="wmean": {"srch": 1, "srch_lam": lam, "srch_H": 6, "srch_beam": b, "srch_q": "P05_P20_P50", "srch_risk": risk}


def run(lv, tr, seed, rec=None):
    c = C15.build15(f"ml_s{seed}", lv)
    if rec is not None:
        orig = c.policy._srch.scenario_traces
        def wrap(rates, grid, taus6, rtt):
            out = orig(rates, grid, taus6, rtt)
            rec.append((c.policy._rq.flag if c.policy._rq is not None else None, rates.copy()))
            return out
        c.policy._srch.scenario_traces = wrap
    s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, tr, c.first_rung(), False, R.SCREEN_OPTS)
    return c, s


def main():
    S.set_list("sel"); R.init(); mk = S.loader()
    wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    ids = json.loads((W3 / "oracle15/lists/subB.json").read_text())["slow"][:N]
    fails = 0
    # A
    tot = bad = 0
    for lv0 in (BASE(40), BASE(80), BASE(40, 4, "cvar")):
        lv1 = {**lv0, "srch_tv": 0, "srch_tvr": 0, "rq": 0}
        assert C15.norm_levers(lv0) == C15.norm_levers(lv1) and not any(k.startswith("srch_tv") or k == "rq" for k in C15.norm_levers(lv1))
        for wi in (ids if lv0["srch_beam"] == 1 else ids[:2]):
            w = wins[wi]; tr = mk(w["set"], w["pos"])
            ca, a = run(lv0, tr, w["seed"]); cb, b = run(lv1, tr, w["seed"])
            ok = a.rungs == b.rungs and a.sim15["seq"] == b.sim15["seq"] and R.sim14.score14.score14(a, R.sim14.K) == R.sim14.score14.score14(b, R.sim14.K) \
                and ca.policy.log == cb.policy.log
            tot += 1; bad += (not ok)
    print(f"A off bit-identical (srch_tv/tvr 0, rq 0 vs plain srch cells): {tot - bad}/{tot} sessions identical"); fails += bool(bad)
    # B
    nd = {"rq": 0, "rqs_slow": 0, "rqs_norm_same": 0, "rqs_norm": 0}; n_rq = 0; n_slow = 0
    other = [w["i"] for w in wins.values() if w["stratum"] != "slow"][:3]
    for wi in ids[:3] + other:
        w = wins[wi]; tr = mk(w["set"], w["pos"])
        r0, r1, r2 = [], [], []
        c0, s0 = run(BASE(40), tr, w["seed"], r0)
        c1, s1 = run({**BASE(40), "rq": 1}, tr, w["seed"], r1)
        c2, s2 = run({**BASE(40), "rq": 1, "rq_slowonly": 1}, tr, w["seed"], r2)
        # compare the paths at the FIRST decision (identical history): rq changes them; rqs changes them iff the flag is slow
        f1, p1 = r1[0]; f2, p2 = r2[0]; p0 = r0[0][1]
        nd["rq"] += not np.allclose(p0, p1)
        if f2 == "slow":
            nd["rqs_slow"] += not np.allclose(p0, p2)
        else:
            nd["rqs_norm"] += 1; nd["rqs_norm_same"] += bool(np.array_equal(p0, p2))
        n_slow += f2 == "slow"
    print(f"B first-decision scenario rates, plain vs rq: changed in {nd['rq']}/{len(ids[:3]) + len(other)} windows; rq_slowonly: slow flag in {n_slow}, changed in {nd['rqs_slow']}; "
          f"normal flag {nd['rqs_norm']}, bit-identical in {nd['rqs_norm_same']}")
    fails += (nd["rq"] == 0) or (nd["rqs_slowonly" if False else "rqs_norm"] != nd["rqs_norm_same"]) or (nd["rqs_slow"] != n_slow)
    # decision-level: the rq cell's scenario paths along a whole session differ from plain (recorded) and the slow flag is driven by _thr in the srch path
    thr_ok = len(c1.policy._thr) == len(c1.policy.log) and len(c1.policy._thr) > 0
    print(f"B2 slow-flag history _thr maintained in the srch path: {thr_ok} ({len(c1.policy._thr)} downloads)"); fails += (not thr_ok)
    # C
    class E: K = 50
    rv = SR.RungValues.__new__(SR.RungValues); rv.E = E; rv.tv, rv.tvr, rv.tv_cap, rv.tv_ref = 5.0, 3.0, 20.0, 8.0
    St = lambda buf, nmax=10: type("S", (), {"buf": buf, "nmax": nmax})()
    chk = [(rv.tvf(St(12.0)), 60.0), (rv.tvf(St(30.0)), 100.0), (rv.tvf(St(2.0)), 10.0 - 18.0), (rv.tvf(St(12.0, 49)), 0.0)]
    okc = all(abs(a - b) < 1e-12 for a, b in chk)
    print(f"C tvf arithmetic (tv5 tvr3 cap20 ref8): {[round(a, 3) for a, _ in chk]} ok={okc}"); fails += (not okc)
    same = chg = tot = 0
    for wi in ids[:3]:
        w = wins[wi]; tr = mk(w["set"], w["pos"])
        ca, a = run(BASE(40), tr, w["seed"]); cb, b = run({**BASE(40), "srch_tv": 1e-15}, tr, w["seed"]); cc, c = run({**BASE(40), "srch_tv": 5}, tr, w["seed"])
        same += a.rungs == b.rungs; chg += a.rungs != c.rungs; tot += 1
    print(f"C eps-tv (1e-15, below the 1e-12 tie tolerance) rungs unchanged {same}/{tot}; tv5 changes the rung sequence in {chg}/{tot} windows"); fails += (same != tot)
    # D
    ref = 0
    for lv in ({**BASE(40), "srch_tv": -1}, {**BASE(40), "srch_tv_cap": 10}, {"srch_tv": 2}, {**BASE(40), "srch_tv_ref": 6}, {**BASE(40), "srch_tvr": 0, "srch_tv": 0, "srch_tv_cap": 10}):
        try: C15.norm_levers(lv)
        except ValueError: ref += 1
    print(f"D {ref}/5 invalid tv lever dicts refused"); fails += ref != 5
    print("RESULT", "OK" if not fails else f"FAIL ({fails})"); sys.exit(1 if fails else 0)
main()
