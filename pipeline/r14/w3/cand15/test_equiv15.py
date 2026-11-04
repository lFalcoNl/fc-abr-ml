"""c=0, guard none, qc=0 must reproduce sw15 EXACTLY (rung sequences and full score rows), in sim15 (replacement ON, qc 0.36 and plain) and sim14.
  python3 -I test_equiv15.py [N_WINDOWS]       (rp9 pilot positions + a few rp13)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run15 as R  # noqa: E402
import rcabr15 as F1  # noqa: E402

def f3_tests(R, sim14, sim15, pos):
    """F3 levers (vu nr0 mu md dd fu ct) and f1_scale: (a) all OFF but with the F3 mixin / copy paths forced on (w=0 utility through _plan_copy, cap swap to the same cap) and explicit
    f1_scale=1 must equal the anchor exactly (rungs, request sequence, metrics); anchors = an F1 cell, c0.5 wrapper, sw15; (b) each lever alone ON: runs, changes decisions, log invariants hold."""
    import numpy as np
    import candidate15 as C15
    import rcabr15_f3 as F3
    import json
    V = {v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]}
    anchors = {"f1": V["f1_c1_F2_t10_sw0.75"], "wrap": V["c0.5_gnone_q0"], "sw15": {"repl_scale": 0.0, "repl_guard": None, "qc_s": 0.0}}

    def run(lv, w, seed, force=False):
        F3.TEST_FORCE = force
        try:
            c = C15.build15(f"ml_s{seed}", lv)
            s = sim15.run_session15(sim14._watch(c.policy), c.fetch_rule, w, c.first_rung(), False, R.SCREEN_OPTS)
            return s, list(c.policy.log)
        finally:
            F3.TEST_FORCE = False
    tot = bad = 0
    chg: dict[str, int] = {}
    nses = 0
    for i in pos:
        w = sim14._D["C"].window("rp9", i)
        seed = i % 5
        for an, alv in anchors.items():
            sa, la = run(alv, w, seed)
            sb, lb = run({**alv, "f1_scale": 1.0, "vu": 0, "nr0": None, "mu": 0, "md": 0, "dd": 0, "fu": None, "ct": 0, "vs": None, "la": None, "ca": 1.0}, w, seed, force=True)
            ok = sa.rungs == sb.rungs and sa.sim15["seq"] == sb.sim15["seq"] and sim14.score14.score14(sa, sim14.K) == sim14.score14.score14(sb, sim14.K)
            tot += 1; bad += (not ok)
            if not ok:
                print("DIFF f3 off", an, i, seed)
            if an == "f1":
                F1.TEST_MODE = "full_noburst"
                try:
                    sc_, _ = run({**alv, "credit": 1, "qc_s": 0.0, "floor_s": None, "tau": None}, w, seed)
                    sd, _ = run({**alv, "credit": 1, "qc_s": 0.0, "floor_s": None, "tau": None}, w, seed, force=True)
                finally:
                    F1.TEST_MODE = None
                tot += 1; bad += (sc_.rungs != sd.rungs or sc_.sim15["seq"] != sd.sim15["seq"])
        nses += 1
        for an in ("f1", "wrap"):
            alv = anchors[an]
            sa, _ = run(alv, w, seed)
            for name, ex in (("vu1", {"vu": 1}), ("vu.5", {"vu": 0.5}), ("nr0_4", {"nr0": 4}), ("nr0_8", {"nr0": 8}), ("mu2", {"mu": 2}), ("md3", {"md": 3}), ("dd4", {"dd": 4}),
                             ("fu14", {"fu": 14}), ("fu20", {"fu": 20}), ("ct", {"ct": 1}), ("fs.5", {"f1_scale": 0.5} if an == "f1" else {}),
                             ("vs1.5", {"vs": 1.5}), ("la.5", {"la": 0.5}), ("la1", {"la": 1.0}), ("vs1.5la.5", {"vs": 1.5, "la": 0.5}),
                             ("ca.5", {"ca": 0.5} if an == "f1" else {}), ("ca1.5", {"ca": 1.5} if an == "f1" else {}),
                             ("combo", {"vu": 0.5, "nr0": 4, "mu": 2, "md": 3, "dd": 4, "ct": 1})):
                if not ex:
                    continue
                sb, lg = run({**alv, **ex}, w, seed)
                if name == "vs1.5":      # vs=1 is the vu=1 lever (a_scale already matches the utility range): must be bit-identical
                    s1, _ = run({**alv, "vs": 1.0}, w, seed); s2, _ = run({**alv, "vu": 1}, w, seed)
                    tot += 1; bad += (s1.rungs != s2.rungs or s1.sim15["seq"] != s2.sim15["seq"])
                chg[f"{an}:{name}"] = chg.get(f"{an}:{name}", 0) + int(sb.rungs != sa.rungs)
                for e in lg:     # log invariants (k, last, rung, buffer_s)
                    if "nr0" in ex and e["buffer_s"] >= ex["nr0"] and e["rung"] == 0:
                        print("VIOLATION nr0", an, i, e); bad += 1
                    if "mu" in ex and e["rung"] > e["last"] + 2 and ex.get("fu") is None:
                        print("VIOLATION mu", an, i, e); bad += 1
                    if "md" in ex and e["rung"] < e["last"] - 3 and not (e["rung"] == 0 and False):
                        print("VIOLATION md", an, i, e); bad += 1
    print(f"F3 off-equivalence (mixin/copy paths forced on, all levers explicit-off, f1_scale 1): {tot - bad}/{tot} sessions identical on {nses} windows x anchors {list(anchors)}")
    print("F3 'on' changed the rung sequence in (sessions of %d): %s" % (nses, json.dumps(chg)))
    return bad


def rq_tests(R, sim14, sim15, pos):
    """L2 lever rq / rq_slowonly (recal15/rq.py): (a) OFF is bit-identical: freshly built candidates (cache bypassed) with explicit rq=0 / rq_slowonly=0 equal the anchor, and the
    normalised lever dict of every existing variant has no rq key; (b) ON with the IDENTITY level map (h = TAUS) equals the anchor exactly (rungs, request sequence, metrics) in
    both modes (cond / slowonly); (c) ON with the pinned map runs, the online flag follows the W4b rule, and changes decisions in some sessions."""
    import json
    import tempfile
    import numpy as np
    import candidate15 as C15
    V = {v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]}
    bad = tot = 0
    for name, lv in V.items():
        if "rq" in C15.norm_levers(lv) and "_rq" not in name:
            print("RQ key in a non-rq variant", name); bad += 1
    anchors = {k: V[k] for k in ("c0.4_gnone_q0", "c0.4_gnone_q0_vs1_la0.5_nr04_ct", "f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct", "f1_c1_Fnone_sw0.75")}
    rqm = C15.load_rq_module()
    ident = {"what": "identity level map (test)", "taus": rqm.TAUS.tolist(), "grid_s": rqm.GRID.tolist(), "h": {k: np.repeat(rqm.TAUS[:, None], len(rqm.GRID), 1).tolist() for k in ("all", "slow", "normal")}}
    tmp = Path(tempfile.mkdtemp()) / "rq_identity.json"
    tmp.write_text(json.dumps(ident))
    real_map = C15.RQ_MAP

    def run(lv, w, seed, rqmap=None):
        C15.RQ_MAP = rqmap or real_map
        try:
            c = C15.build15(f"ml_s{seed}", lv)
            s = sim15.run_session15(sim14._watch(c.policy), c.fetch_rule, w, c.first_rung(), False, R.SCREEN_OPTS)
            return s, c
        finally:
            C15.RQ_MAP = real_map
    same = lambda a, b: a.rungs == b.rungs and a.sim15["seq"] == b.sim15["seq"] and sim14.score14.score14(a, sim14.K) == sim14.score14.score14(b, sim14.K)  # noqa: E731
    chg: dict[str, int] = {}
    flags = {"slow": 0, "normal": 0}
    nses = 0
    for i in pos:
        w = sim14._D["C"].window("rp9", i)
        seed = i % 5
        for an, alv in anchors.items():
            sa, _ = run(alv, w, seed)
            sb, _ = run({**alv, "rq": 0, "rq_slowonly": 0}, w, seed)
            tot += 1; bad += (not same(sa, sb))
            for mode, ex in (("cond", {"rq": 1}), ("slowonly", {"rq_slowonly": 1})):
                sc, c = run({**alv, **ex}, w, seed, tmp)
                ok = same(sa, sc)
                tot += 1; bad += (not ok)
                if not ok:
                    print("DIFF rq identity map", an, mode, i, seed)
                sd, c = run({**alv, **ex}, w, seed)
                chg[f"{an}:{mode}"] = chg.get(f"{an}:{mode}", 0) + int(sd.rungs != sa.rungs)
                if mode == "cond":
                    rq_ = c.policy._rq
                    flags[rq_.flag] += 1
        nses += 1
    # flag rule: _slow_of == slow_classified on the same list
    pol = c.policy
    rng = np.random.default_rng(1)
    for _ in range(200):
        t = list(rng.lognormal(8, 1.5, rng.integers(1, 12)))
        pol._thr = t
        tot += 1; bad += (pol._slow_of(t) != pol.slow_classified())
    print(f"rq off / identity-map equivalence: {tot - bad}/{tot} identical on {nses} windows x 4 anchors x (off + 2 modes with identity map) + 200 flag-rule checks; "
          f"real map changed the rung sequence (sessions of {nses}): {json.dumps(chg)}")
    return bad


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    R.init()
    sim14, sim15 = R.sim14, R.sim15
    import ladder14 as L
    pos = L.pilot_positions(n)
    ZERO = {"repl_scale": 0.0, "repl_guard": None, "qc_s": 0.0}
    OPTS = {"sim15_qc": R.SCREEN_OPTS, "sim15": sim15.Opts(port="dashjs14"), "sim15_off": sim15.OFF}
    bad = tot = 0
    nonzero_changed = 0
    for i in pos:
        w = sim14._D["C"].window("rp9", i)
        for seed in (i % 5, (i + 2) % 5):
            for on, o in OPTS.items():
                pol, rule, first = sim14.policy_for("ml", seed)
                sa = sim15.run_session15(pol, rule, w, first, False, o)
                sb = R.ml_session(w, seed, ZERO, o)
                ma, mb = sim14.score14.score14(sa, sim14.K), sim14.score14.score14(sb, sim14.K)
                ok = sa.rungs == sb.rungs and ma == mb and sa.sim15["seq"] == sb.sim15["seq"]
                tot += 1; bad += (not ok)
                if not ok:
                    print("DIFF", on, i, seed)
            sa = sim14.session("ml", w, seed)
            sb = R.ml_session14(w, seed, ZERO)
            ok = sa.rungs == sb.rungs and sim14.score14.score14(sa, sim14.K) == sim14.score14.score14(sb, sim14.K)
            tot += 1; bad += (not ok)
            if not ok:
                print("DIFF sim14", i, seed)
            # sanity: a non-zero lever changes something somewhere
            sc = R.ml_session(w, seed, {"repl_scale": 1.0, "repl_guard": 8, "qc_s": 0.36})
            nonzero_changed += int(sc.sim15["seq"] != R.ml_session(w, seed, ZERO).sim15["seq"])
    # F1 (rcabr15): (a) f1=1 without pricing (E[] / ABANDON mirror bookkeeping only) = sw15; (b) the copied _plan/_chance_ok paths with ZERO extras = the planner's own
    # (checked output by output inside a real session AND as session equality); (c) f1 pricing changes the request sequence somewhere.
    import numpy as np
    import rcabr15 as F1
    cnt = {"plan": 0, "chance": 0}
    orig_plan, orig_chance = F1.F1Mixin._plan, F1.F1Mixin._chance_ok

    def chk_plan(self, step_rates, state, sizes, rtts):
        if self._f1 is not None and F1.TEST_MODE == "full_noburst":
            a = super(F1.F1Mixin, self)._plan(step_rates, state, sizes, rtts)
            b = self._plan_copy(step_rates, state, sizes, rtts, self._f1_calc)
            assert np.array_equal(a, b), (a, b)
            cnt["plan"] += 1
        return orig_plan(self, step_rates, state, sizes, rtts)

    def chk_chance(self, table, lvl, state, sizes):
        out = orig_chance(self, table, lvl, state, sizes)
        if self._f1 is not None and F1.TEST_MODE == "full_noburst":
            assert np.array_equal(out, super(F1.F1Mixin, self)._chance_ok(table, lvl, state, sizes))
            cnt["chance"] += 1
        return out
    F1.F1Mixin._plan, F1.F1Mixin._chance_ok = chk_plan, chk_chance
    tot_f1 = bad_f1 = chg_f1 = 0
    for i in pos:
        w = sim14._D["C"].window("rp9", i)
        for seed in (i % 5,):
            sa = R.ml_session(w, seed, ZERO)
            for name, lv, mode in (("f1 bookkeeping only", {"f1": 1, "f1_price": 0}, None), ("f1 copy paths, zero extras", {"f1": 1, "qc_s": 0.0, "credit": 1}, "full_noburst")):
                F1.TEST_MODE = mode
                sb = R.ml_session(w, seed, lv)
                ok = sa.rungs == sb.rungs and sa.sim15["seq"] == sb.sim15["seq"] and sim14.score14.score14(sa, sim14.K) == sim14.score14.score14(sb, sim14.K)
                tot_f1 += 1; bad_f1 += (not ok)
                if not ok:
                    print("DIFF", name, i, seed)
            F1.TEST_MODE = None
            sc = R.ml_session(w, seed, {"f1": 1, "credit": 1, "floor_s": 2.0, "tau": "P10eff", "qc_s": 0.36, "switch_weight": 0.75})
            chg_f1 += int(sc.sim15["seq"] != sa.sim15["seq"])
    F1.F1Mixin._plan, F1.F1Mixin._chance_ok = orig_plan, orig_chance
    print(f"F1 off-equivalence: {tot_f1 - bad_f1}/{tot_f1} identical (f1 bookkeeping only; copied _plan/_chance_ok with zero extras: {cnt['plan']} _plan and {cnt['chance']} "
          f"_chance_ok outputs bit-identical to the planner's own); F1 pricing changed the request sequence in {chg_f1} of {len(pos)} sessions")
    bad += bad_f1
    bad += f3_tests(R, sim14, sim15, pos)
    if (HERE.parent / "recal15" / "rq_map.json").exists():
        bad += rq_tests(R, sim14, sim15, pos)
    print(f"c=0/none/0 wrapper vs sw15: {tot - bad}/{tot} identical (rungs, request sequence, full score row) on {len(pos)} rp9 windows x 2 seeds x "
          f"(sim15 qc0.36 + sim15 + sim15-off + sim14); non-zero levers changed the request sequence in {nonzero_changed} of {2 * len(pos)} sessions")
    sys.exit(1 if bad else 0)
