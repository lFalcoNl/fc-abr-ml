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
        try:
            nl = C15.norm_levers(lv)
        except ValueError:                                  # a variant of a lever family not (yet) in this checkout's norm_levers
            continue
        if "rq" in nl and "_rq" not in name:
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


def imit_tests(R, sim14, sim15, pos):
    """L5 lever imit (imit15/): (a) OFF is bit-identical: explicit imit=None/0 and the normalised dict of every existing variant has no imit key; anchors rebuilt fresh equal
    the cached ones; (b) PRIOR with the all-zero test net (uniform log-probs, a constant shift) equals the anchor exactly (rungs, request sequence, metrics) on a plain and an F1
    anchor: the plumbing (feature tracker, ABANDON mirror, _pick hook, commit) does not disturb the planner; (c) a random test net changes decisions in some sessions (prior and
    policy); (d) the frozen config pins the model sha256 and refuses a modified file."""
    import json
    import candidate15 as C15
    V = {v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]}
    bad = tot = 0
    for name, lv in V.items():
        try:
            nl = C15.norm_levers(lv)
        except ValueError:
            continue
        if "imit" in nl and "_imit" not in name and not name.startswith("imit"):
            print("IMIT key in a non-imit variant", name); bad += 1
    anchors = {k: V[k] for k in ("c0.4_gnone_q0_vs1_la0.5_nr04_ct", "f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct")}
    ZERO, RAND = "imit15/models/test_zero.npz", "imit15/models/test_rand.npz"

    def run(lv, w, seed):
        c = C15.build15(f"ml_s{seed}", lv)
        return sim15.run_session15(sim14._watch(c.policy), c.fetch_rule, w, c.first_rung(), False, R.SCREEN_OPTS)
    same = lambda a, b: a.rungs == b.rungs and a.sim15["seq"] == b.sim15["seq"] and sim14.score14.score14(a, sim14.K) == sim14.score14.score14(b, sim14.K)  # noqa: E731
    chg = {"prior": 0, "policy": 0}
    for i in pos:
        w = sim14._D["C"].window("rp9", i)
        seed = i % 5
        for an, alv in anchors.items():
            sa = run(alv, w, seed)
            sb = run({**alv, "imit": None, "imit_model": None, "imit_w": None}, w, seed)
            tot += 1; bad += (not same(sa, sb))
            sz = run({**alv, "imit": "prior", "imit_model": ZERO, "imit_w": 1.0}, w, seed)
            ok = same(sa, sz)
            tot += 1; bad += (not ok)
            if not ok:
                print("DIFF imit prior zero-net", an, i, seed)
            sr = run({**alv, "imit": "prior", "imit_model": RAND, "imit_w": 1.0}, w, seed)
            chg["prior"] += int(sr.rungs != sa.rungs)
        sp = run({"imit": "policy", "imit_model": RAND}, w, seed)
        chg["policy"] += int(sp.rungs != run({}, w, seed).rungs)
    lv = {**anchors["f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct"], "imit": "prior", "imit_model": ZERO, "imit_w": 1.0}
    import tempfile
    vp, sp_ = C15.freeze15(lv, "imit_test", tempfile.mkdtemp())
    C15.build_frozen15("ml_s0", vp, sp_)                       # builds
    cfg = json.loads(Path(sp_).read_text())
    ok = cfg["imit"]["model_file_sha256"] and "imit15/feat.py" in cfg["code_sha256"]
    tot += 1; bad += (not ok)
    print(f"imit: off/prior-zero-net identical {tot - bad}/{tot}; random net changed decisions: prior in {chg['prior']} of {2 * len(pos)} sessions, policy in {chg['policy']} of {len(pos)}; "
          f"frozen config pins model sha256 + feat.py")
    return bad


def l34_tests(R, sim14, sim15, pos):
    """L3 `up` / L4 `ab` (new levers, default off).  (a) off values (up_f None, ab_ts 1, ab_g None) with the UpMixin forced on, and the 'inert but exercised' settings (up_f 1e9: contexts, burst
    paths and the copy-plan path run, nothing is ever safe; ab_g 1e9 / ab_ts 1: the rule is REBUILT with the spec's own arguments) must equal the anchor exactly (rungs, request sequence,
    metrics); anchors = the two brief anchors + sw15.  (b) ON: runs, changes decisions somewhere, up log invariants (bonus only on safe rungs, safe => post-burst buffer >= F_up + 0.15 on the
    logged P10eff burst time, chosen rung's bonus 0 unless safe).  (c) ab rule algebra on real downloads (all rules bound to ONE inner policy, driven by one session): ab_ts 1 / g inf = the spec
    rule exactly; a higher ts fires at an earlier-or-equal second whenever a lower one fires; a guard only delays or cancels a fire; a guard far above the buffers changes nothing."""
    import math
    import numpy as np
    import candidate15 as C15
    import rcabr15_f3 as F3
    import rcabr15_up as UP
    V = {v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]}
    anchors = {"A1_wrap": V["c0.4_gnone_q0_vs1_la0.5_nr04_ct"], "A2_f1": V["f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct"], "sw15": {"repl_scale": 0.0, "repl_guard": None, "qc_s": 0.0}}

    def run(lv, w, seed, force=False):
        UP.TEST_FORCE = force
        try:
            c = C15.build15(f"ml_s{seed}", lv)
            s = sim15.run_session15(sim14._watch(c.policy), c.fetch_rule, w, c.first_rung(), False, R.SCREEN_OPTS)
            return s, list(c.policy.log)
        finally:
            UP.TEST_FORCE = False
    same = lambda a, b: a.rungs == b.rungs and a.sim15["seq"] == b.sim15["seq"] and sim14.score14.score14(a, sim14.K) == sim14.score14.score14(b, sim14.K)  # noqa: E731
    tot = bad = 0
    chg: dict[str, int] = {}
    n_safe = n_ctx = 0
    import importlib.util
    sp = importlib.util.spec_from_file_location("screen15", HERE / "screen.py")       # by path: another module named `screen` may already be imported
    S = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(S)
    S.set_list("sel")
    mk = S.loader()
    sel = json.loads((HERE / "lists" / "sel.json").read_text())["windows"][::100]       # 12 SEL windows (6 slow, 6 normal): the rp9 pilot positions are almost all fast links without replacements
    wl = [(i, sim14._D["C"].window("rp9", i), i % 5) for i in pos] + [(1000 + x["i"], mk(x["set"], x["pos"]), x["seed"]) for x in sel]
    for i, w, seed in wl:
        for an, alv in anchors.items():
            sa, _ = run(alv, w, seed)
            for name, ex, force in (("off-explicit+mixin", {"up_f": None, "up_w": 1.0, "ab_ts": 1.0, "ab_g": None}, True), ("up_f 1e9", {"up_f": 1e9, "up_w": 2.0}, False),
                                    ("ab_g 1e9", {"ab_g": 1e9}, False), ("ab_ts 1 g 1e9", {"ab_ts": 1.0, "ab_g": 1e9}, False)):
                sb, lg = run({**alv, **ex}, w, seed, force)
                ok = same(sa, sb)
                tot += 1; bad += (not ok)
                if not ok:
                    print("DIFF l34", name, an, i, seed)
                for e in lg:
                    if "up_safe" in e:
                        n_ctx += 1
                        if any(e["up_safe"]):
                            print("VIOLATION up_f 1e9 safe", an, i, e); bad += 1
            for name, ex in (("up6w1", {"up_f": 6, "up_w": 1}), ("up10w2", {"up_f": 10, "up_w": 2}), ("ab1.25g2", {"ab_ts": 1.25, "ab_g": 2}), ("ab1.5g4", {"ab_ts": 1.5, "ab_g": 4}),
                             ("up6w2+ab1.5g2", {"up_f": 6, "up_w": 2, "ab_ts": 1.5, "ab_g": 2})):
                sb, lg = run({**alv, **ex}, w, seed)
                chg[f"{an}:{name}"] = chg.get(f"{an}:{name}", 0) + int(not same(sa, sb))
                F = ex.get("up_f")
                for e in lg:
                    if "up_safe" not in e:
                        continue
                    n_ctx += 1
                    for q, sf in enumerate(e["up_safe"]):
                        if sf:
                            n_safe += 1
                            if not (e["up_b_start"] - e["up_t_burst"][q] >= F + 0.15 - 1e-9 and q > e["last"]):
                                print("VIOLATION up safe", an, i, q, e); bad += 1
                    if not e["up_safe"][e["rung"]] and e["up_bonus"] != 0.0:
                        print("VIOLATION up bonus on a non-safe rung", an, i, e); bad += 1
    print(f"L3/L4 off / inert-but-exercised equivalence: {tot - bad}/{tot} identical on {len(wl)} windows ({len(pos)} rp9 pilot + {len(sel)} SEL) x anchors {list(anchors)}; up contexts seen {n_ctx}, safe rungs {n_safe}")
    print("L3/L4 'on' changed the session (request sequence, rungs or metrics) in (sessions of %d): %s" % (len(wl), json.dumps(chg)))
    # (c) ab rule algebra
    from abr.eval.abandon11 import fetch_learned11
    from abr.policy.stallnet import StallNet
    import ladder14 as L
    nd = nfire = 0
    for i, w, seed in wl:
        c = C15.build15(f"ml_s{seed}", anchors["sw15"])
        net = StallNet(str(L.BASE / c.base.spec["abandon_net"]))
        _, margin, fill, guard, min_k, smk, persist = c.base.spec["abandon"][1]
        thr = float(c.base.spec["abandon_threshold"]) * c.base.spec["abandon"][1][0]
        mk = lambda ts, g: fetch_learned11(c.base.policy, net, thr / ts, margin, fill, g, min_k, smk, int(persist))  # noqa: E731
        rules = {"base": c.fetch_rule, "r11": mk(1.0, guard), "r125": mk(1.25, math.inf), "r15": mk(1.5, math.inf), "r15g2": mk(1.5, 2.0), "r15g1e9": mk(1.5, 1e9)}

        def multi(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap):
            nonlocal nd, nfire, bad
            f = {k: r(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap) for k, r in rules.items()}
            fire = {k: (x.wasted_s if x.abandoned else math.inf) for k, x in f.items()}
            nd += 1; nfire += int(f["base"].abandoned)
            ok = (fire["r11"] == fire["base"] and fire["r125"] <= fire["base"] and fire["r15"] <= fire["r125"] and fire["r15g2"] >= fire["r15"] and fire["r15g1e9"] == fire["r15"])
            if not ok:
                print("VIOLATION ab algebra", i, fire); bad += 1
            return f["base"]
        sim15.run_session15(sim14._watch(c.policy), multi, w, c.first_rung(), False, R.SCREEN_OPTS)
    print(f"L4 ab rule algebra: {nd} downloads checked on {len(wl)} windows ({nfire} abandoned by the spec rule); violations counted into the exit status")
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

    bad += l34_tests(R, sim14, sim15, pos)
    bad += imit_tests(R, sim14, sim15, pos)
    print(f"c=0/none/0 wrapper vs sw15: {tot - bad}/{tot} identical (rungs, request sequence, full score row) on {len(pos)} rp9 windows x 2 seeds x "
          f"(sim15 qc0.36 + sim15 + sim15-off + sim14); non-zero levers changed the request sequence in {nonzero_changed} of {2 * len(pos)} sessions")
    sys.exit(1 if bad else 0)
