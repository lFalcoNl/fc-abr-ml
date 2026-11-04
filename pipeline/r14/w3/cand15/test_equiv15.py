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
    print(f"c=0/none/0 wrapper vs sw15: {tot - bad}/{tot} identical (rungs, request sequence, full score row) on {len(pos)} rp9 windows x 2 seeds x "
          f"(sim15 qc0.36 + sim15 + sim15-off + sim14); non-zero levers changed the request sequence in {nonzero_changed} of {2 * len(pos)} sessions")
    sys.exit(1 if bad else 0)
