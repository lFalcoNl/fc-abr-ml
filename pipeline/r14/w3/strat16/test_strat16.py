"""strat16 tests (SEL windows only, smoke; no screen).  python3 -I test_strat16.py [N_WINDOWS=4] [vf_model.npz]
 A. levers: s16_* need srch=1; explicit-off dicts normalise exactly as the plain srch cell (no s16 key); invalid values refused; every cell of cand15/variants15*.json normalises with no s16 key.
 B. all levers off = bit-identical: the plain srch cells (wmean l40 b1, cvar l80 b4) vs the same candidate with srch15.Srch replaced by strat16.Srch16 with every feature off:
    rungs, request sequence, rebuffer/startup/abandons (score14 refuses since main 53b0c107; the session fields are compared), decision-log J/comb on N SEL slow windows; plus the explicit-off lever dict.
 C. unit: bin_probs, risk_probs (alpha 1 = expectation, CVaR arithmetic, fractional atoms), tree leaves (count, probabilities, bandwidth composition), tree '3' = srch's 3 scenarios, adaptive_H.
 D. tree / alpha / adaptive H sessions run, deterministic (twice identical), change at least some decisions vs the anchor; H used varies with the buffer.
 E. value function: leaf features of the ROOT sim_b state reproduce the real imit15 feature vector's state columns (size/vmaf tables, buffer, last rung, k) at every decision of a session;
    w = 1e-16 leaves the rungs identical to the plain search (plumbing); w = 1 with a (random-weight) model changes some decisions; refuses lambda mismatch.
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "search15"), str(W3 / "oracle15"), str(W3 / "cand15"), str(W3 / "imit15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import candidate15 as C15  # noqa: E402
import srch15 as SR  # noqa: E402
import srch16 as S16  # noqa: E402
import vf as VF  # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 4
MODEL = next((a for a in sys.argv[1:] if a.endswith(".npz")), None)
BASE = lambda lam, b=1, risk="wmean": {"srch": 1, "srch_lam": lam, "srch_H": 6, "srch_beam": b, "srch_q": "P05_P20_P50", "srch_risk": risk}
fails = 0


def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name, info, flush=True)
    fails += (not ok)


def run(lv, tr, seed, force16=None, hook=None):
    c = C15.build15(f"ml_s{seed}", lv)
    if force16 is not None:
        p = c.policy
        p._srch = S16.Srch16(**force16)
        p._s16 = True
    if hook:
        hook(c)
    s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, tr, c.first_rung(), False, R.SCREEN_OPTS)
    return c, s


def same(ca, a, cb, b):
    return a.rungs == b.rungs and a.sim15["seq"] == b.sim15["seq"] and a.rebuffer_s == b.rebuffer_s and a.startup_s == b.startup_s and a.abandons == b.abandons and ca.policy.log == cb.policy.log


def srch_kw(lv):
    return dict(lam=lv["srch_lam"], H=lv["srch_H"], beam=lv["srch_beam"], q_name=lv["srch_q"], risk=lv["srch_risk"])


def random_model(path, lam, seed=0):
    r = np.random.default_rng(seed)
    d = len(VF.USE_IDX)
    z = {"mean": np.zeros(d, np.float32), "std": np.ones(d, np.float32), "D_in": np.int32(d), "lam": np.float64(lam), "gamma": np.float64(VF.GAMMA)}
    z["W0"], z["b0"] = (r.normal(0, 0.3, (d, 16)).astype(np.float32), np.zeros(16, np.float32))
    z["W1"], z["b1"] = (r.normal(0, 0.3, (16, 1)).astype(np.float32), np.array([5.0], np.float32))
    np.savez(path, **z)


def main():
    S.set_list("sel"); R.init(); mk = S.loader()
    wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    ids = json.loads((W3 / "oracle15/lists/subB.json").read_text())["slow"][:N]
    # ---- A
    plain = C15.norm_levers(BASE(40))
    for lv in ({**BASE(40), "s16_tree": 0, "s16_alpha": 0, "s16_ah": 0, "s16_vf": None}, {**BASE(40), "s16_dt": 0}):
        check("A explicit-off s16 dict == plain", C15.norm_levers(lv) == plain)
    bad = [{"s16_tree": "3-2"}, {**BASE(40), "s16_tree": "4"}, {**BASE(40), "s16_tree": "3-x"}, {**BASE(40), "s16_dt": 2}, {**BASE(40), "s16_alpha": 1.5},
           {**BASE(40), "s16_ah_lo": 5}, {**BASE(40), "s16_ah": 1, "s16_ah_lo": 9, "s16_ah_hi": 5}, {**BASE(40), "s16_vf_w": 2}, {**BASE(40), "s16_tree": "3", "s16_dt": 0.5}]
    nb = 0
    for lv in bad:
        try:
            C15.norm_levers(lv)
        except ValueError:
            nb += 1
    check("A invalid / orphan s16 dicts refused", nb == len(bad), f"{nb}/{len(bad)}")
    nv = nk = 0
    for f in sorted((W3 / "cand15").glob("variants15*.json")):
        for v in json.loads(f.read_text())["variants"]:
            try:
                n = C15.norm_levers(v["levers"])
            except ValueError:
                continue
            nv += 1; nk += any(k.startswith("s16") for k in n)
    check("A existing cells normalise without s16 keys", nk == 0 and nv > 100, f"{nv} cells")
    # ---- B
    tot = bad_ = 0
    for lv in (BASE(40), BASE(80, 4, "cvar")):
        for wi in (ids if lv["srch_beam"] == 1 else ids[:2]):
            w = wins[wi]; tr = mk(w["set"], w["pos"])
            ca, a = run(lv, tr, w["seed"])
            cb, b = run(lv, tr, w["seed"], force16=srch_kw(C15.norm_levers(lv)))
            cc, c_ = run({**lv, "s16_tree": 0, "s16_vf": 0}, tr, w["seed"])
            tot += 1; bad_ += not (same(ca, a, cb, b) and same(ca, a, cc, c_))
    check("B all levers off == srch anchor (plain, Srch16 forced, explicit-off dict)", bad_ == 0, f"{tot - bad_}/{tot} sessions identical")
    # ---- C
    p = S16.bin_probs((0.05, 0.2, 0.5))
    check("C bin_probs", np.allclose(p, [0.125, 0.225, 0.65]) and abs(p.sum() - 1) < 1e-12, str(p))
    J = np.array([[10.0, 5.0], [20.0, 6.0], [30.0, 7.0], [40.0, 8.0]]); pr = np.array([0.1, 0.2, 0.3, 0.4])
    c1 = S16.risk_probs(J, pr, 1.0)
    c5 = S16.risk_probs(J, pr, 0.5)         # worst 0.5 mass: 0.1 @10, 0.2 @20, 0.2 @30 -> (1 + 4 + 6)/0.5 = 22
    c15 = S16.risk_probs(J, pr, 0.15)       # 0.1 @10 + 0.05 @20 -> (1 + 1)/0.15
    check("C risk_probs", np.allclose(c1, pr @ J) and np.isclose(c5[0], 22.0) and np.isclose(c15[0], 2 / 0.15) and np.isclose(S16.risk_probs(J, pr, 1e-9)[0], 10.0, atol=1e-3), f"{c1} {c5} {c15}")
    check("C adaptive_H", [S16.adaptive_H(b, 0, 4, 10, 0) for b in (0, 4, 8, 20, 40)] == [4, 4, 6, 10, 10] and S16.adaptive_H(8, 2.0, 4, 10, 1.0) == 4,
          str([S16.adaptive_H(b, 0, 4, 10, 0) for b in (0, 4, 8, 20, 40)]))
    sr3 = S16.Srch16(40, 6, 1, "P05_P20_P50", "wmean", tree="3-2", tree_dt=4)
    from abr.policy.rcabr6 import TAUS6
    grid = np.array([1, 2, 4, 8, 16, 32, 48], float)
    rates = np.exp(np.random.default_rng(1).normal(7, 0.3, (len(TAUS6), len(grid)))); rates = np.sort(rates, axis=0)
    tr6 = sr3.scenario_traces(rates, grid, np.asarray(TAUS6), 40.0)
    ok = len(tr6) == 6 and abs(sr3.probs.sum() - 1) < 1e-12
    rows = sr3.row_index(np.asarray(TAUS6))
    bw = [SR.scenario_bw(grid, rates[i], S16.N_TICKS16) for i in rows]
    bw_leaf = np.array([s.bandwidth_kbps for s in tr6[0].samples]), np.array([s.bandwidth_kbps for s in tr6[5].samples])
    ok &= np.array_equal(bw_leaf[0][:4], bw[0][:4]) and np.array_equal(bw_leaf[0][4:], bw[0][4:])         # leaf 0 = (P05, P05)
    ok &= np.array_equal(bw_leaf[1][:4], bw[2][:4]) and np.array_equal(bw_leaf[1][4:], bw[2][4:])         # leaf 5 = (P50, P50)
    mid = np.array([s.bandwidth_kbps for s in tr6[1].samples])                                              # (P05, P50)
    ok &= np.array_equal(mid[:4], bw[0][:4]) and np.array_equal(mid[4:], bw[2][4:])
    check("C tree 3-2: 6 leaves, probs sum 1, bandwidth composition", bool(ok), f"probs {np.round(sr3.probs, 4).tolist()}")
    s3 = S16.Srch16(40, 6, 1, "P05_P20_P50", "wmean", tree="3", tree_dt=4)
    t3 = s3.scenario_traces(rates, grid, np.asarray(TAUS6), 40.0)
    s0 = SR.Srch(40, 6, 1, "P05_P20_P50", "wmean")
    t0 = s0.scenario_traces(rates, grid, np.asarray(TAUS6), 40.0)
    check("C tree '3' = srch's 3 scenarios", len(t3) == 3 and all(np.array_equal([x.bandwidth_kbps for x in a.samples][:128], [x.bandwidth_kbps for x in b.samples]) for a, b in zip(t3, t0)))
    # ---- D
    base_rungs, res = {}, {}
    cells = {"tree3-2": {**BASE(40), "s16_tree": "3-2"}, "tree3-2_a0.5": {**BASE(40), "s16_tree": "3-2", "s16_alpha": 0.5}, "alpha0.5": {**BASE(40), "s16_alpha": 0.5},
             "ah": {**BASE(40), "s16_ah": 1}, "ah_sp": {**BASE(40), "s16_ah": 1, "s16_ah_sp": 1.0}}
    Hs = []
    for wi in ids:
        w = wins[wi]; tr = mk(w["set"], w["pos"])
        ca, a = run(BASE(40), tr, w["seed"]); base_rungs[wi] = a.rungs
        for nm, lv in cells.items():
            rec = []
            def hook(c, rec=rec):
                o = c.policy._srch.choose
                def ch(tr_, S_, o=o):
                    r = o(tr_, S_); rec.append(c.policy._srch.last["H"]); return r
                c.policy._srch.choose = ch
            cb, b = run(lv, tr, w["seed"], hook=hook)
            res.setdefault(nm, []).append(sum(x != y for x, y in zip(a.rungs, b.rungs)))
            if nm == "ah":
                Hs += rec
            if wi == ids[0]:
                cc, c2 = run(lv, tr, w["seed"])
                check(f"D {nm} deterministic", b.rungs == c2.rungs and cb.policy.log == cc.policy.log)
    check("D levers change decisions vs anchor", all(sum(v) > 0 for v in res.values()), str({k: sum(v) for k, v in res.items()}) + " rung diffs over the windows")
    check("D adaptive H varies", len(set(Hs)) >= 3 and min(Hs) >= 4 and max(Hs) <= 10, f"H values {sorted(set(Hs))}")
    # ---- E
    with tempfile.TemporaryDirectory() as td:
        mp = Path(MODEL) if MODEL else Path(td) / "rand.npz"
        if not MODEL:
            random_model(mp, 40.0)
        rel = lambda p: str(Path(p).resolve().relative_to(W3)) if Path(p).resolve().is_relative_to(W3) else None
        tab = VF.Tables()
        errs, nchk = [], 0
        w = wins[ids[0]]; tr = mk(w["set"], w["pos"])

        def hook(c):
            sr = c.policy._srch
            o = sr.choose
            def ch(trs, S_, o=o):
                nonlocal nchk
                x = sr._x_root
                ab = max(0.0, S_.abandon_until - S_.t)
                M = VF.leaf_matrix(x, np.array([S_.buf]), np.array([S_.playing]), np.array([S_.last]), np.array([S_.nmax + 1]), np.array([ab]), tab)
                d = np.abs(M[0] - x[VF.USE_IDX]) ; d[3] = 0     # in_ab flag: the two mirrors may differ in the last digit of ab_rem
                errs.append(float(d.max())); nchk += 1
                return o(trs, S_)
            sr.choose = ch
        lvv = {**BASE(40, 1, "cvar"), "s16_vf": str(mp), "s16_vf_w": 1e-16}
        # candidate15 resolves s16_vf relative to W3: pass an absolute path (W3 / abs = abs)
        ca, a = run(BASE(40, 1, "cvar"), tr, w["seed"])
        cb, b = run(lvv, tr, w["seed"], hook=hook)
        check("E root leaf features == real feature vector (state columns)", nchk >= 40 and max(errs) < 2e-3, f"{nchk} decisions, max |diff| {max(errs):.2e}")
        check("E w=1e-16 plumbing: rungs identical to the plain search", a.rungs == b.rungs)
        cd, d = run({**BASE(40, 1, "cvar"), "s16_vf": str(mp), "s16_vf_w": 1.0}, tr, w["seed"])
        nd = sum(x != y for x, y in zip(a.rungs, d.rungs))
        check("E w=1 (random model) changes decisions, V finite", nd > 0 and np.isfinite(cd.policy._srch.last_vf).all(), f"{nd} rungs differ")
        try:
            run({**BASE(80, 1, "cvar"), "s16_vf": str(mp)}, tr, w["seed"]); ok = False
        except ValueError:
            ok = True
        check("E lambda mismatch refused", ok)
    print("RESULT", "OK" if not fails else f"FAIL ({fails})"); sys.exit(1 if fails else 0)


main()
