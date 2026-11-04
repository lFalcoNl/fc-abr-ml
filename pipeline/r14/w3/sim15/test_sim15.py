"""sim15 with replacement OFF reproduces sim14 rows exactly (every arm, 10 rp9 windows).  python3 -I test_sim15.py [N]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sim15  # noqa: E402
import sim14  # noqa: E402

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    sim14.configure(sim14.HERE / "frozen" / "sw15_variant.json", sim14.HERE / "frozen" / "r14_shared_sw15.json")
    sim14.init()
    import ladder14 as L
    pos = L.pilot_positions(n)
    bad = tot = 0
    for i in pos:
        w = sim14._D["C"].window("rp9", i)
        for arm in ["ml", "dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]:
            a = sim14.play(arm, i, w)
            b = sim15.play(arm, i, w, sim15.OFF)
            ma, mb = a["m"], {k: v for k, v in b["m"].items() if k != "sim15"}
            tot += 1
            if ma != mb:
                bad += 1
                print("DIFF", i, arm, {k: (ma[k], mb.get(k)) for k in ma if ma[k] != mb.get(k)})
            assert b["m"]["sim15"]["redo_requests"] == 0
    print(f"sim15(OFF) vs sim14: {tot - bad}/{tot} rows identical on {len(pos)} rp9 windows x 5 arms")
    sys.exit(1 if bad else 0)
