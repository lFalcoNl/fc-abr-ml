"""c=0, guard none, qc=0 must reproduce sw15 EXACTLY (rung sequences and full score rows), in sim15 (replacement ON, qc 0.36 and plain) and sim14.
  python3 -I test_equiv15.py [N_WINDOWS]       (rp9 pilot positions + a few rp13)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run15 as R  # noqa: E402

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
    print(f"c=0/none/0 wrapper vs sw15: {tot - bad}/{tot} identical (rungs, request sequence, full score row) on {len(pos)} rp9 windows x 2 seeds x "
          f"(sim15 qc0.36 + sim15 + sim15-off + sim14); non-zero levers changed the request sequence in {nonzero_changed} of {2 * len(pos)} sessions")
    sys.exit(1 if bad else 0)
