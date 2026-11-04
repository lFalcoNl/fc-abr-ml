"""Same equivalence test for the dashjs14 port (as round8/gate14 run it: dashjs14.install_sim hook): sim15 OFF == sim14 for dashjs_throughput/bola."""
import os
import sys
from pathlib import Path
os.environ["SIM14_DASHJS"] = "dashjs14"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sim15  # noqa: E402
import sim14  # noqa: E402

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    sim14.init()
    import dashjs14 as D
    D.install_sim(startup_buffer_s=2.0, first_rung=None, first_dl=False)
    orig = sim14.policy_for

    def policy_for(arm, seed=0):                      # as round8/run8.py
        if arm in ("dashjs_throughput", "dashjs_bola"):
            if arm not in sim14._D["pols"]:
                sim14._D["pols"][arm] = D.build(arm)
            pol = sim14._D["pols"][arm]
            return sim14._watch(pol), pol.fetch_rule, sim14.DASH_FIRST_RUNG
        return orig(arm, seed)
    sim14.policy_for = policy_for
    import ladder14 as L
    o_off = sim15.Opts(replace=False, abandon_block=False, port="dashjs14")
    bad = tot = 0
    for i in L.pilot_positions(n):
        w = sim14._D["C"].window("rp9", i)
        for arm in ["dashjs_throughput", "dashjs_bola"]:
            a = sim14.play(arm, i, w)["m"]
            pol, rule, first = sim15.policy_for15(arm, 0, "dashjs14")
            b = sim15.play(arm, i, w, o_off)["m"]
            b = {k: v for k, v in b.items() if k != "sim15"}
            tot += 1
            if a != b:
                bad += 1
                print("DIFF", i, arm, {k: (a[k], b.get(k)) for k in a if a[k] != b.get(k)})
    print(f"sim15(OFF, dashjs14) vs sim14(dashjs14 + install_sim hook): {tot - bad}/{tot} rows identical")
    sys.exit(1 if bad else 0)
