"""Real vs simulated (v4, v5 at several fills) per policy on the pilot's windows: which physics predicts the real player?

    cd abr_v2 && python v5check.py ../realplayer9/runs/pilot_dev6_100.jsonl [fills...]
"""
import json
import sys

import numpy as np

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent / "realplayer9"))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))

from abr.config import Config  # noqa: E402
from abr.eval import abandon  # noqa: E402
from abr.eval.abandon9 import use  # noqa: E402
from abr.eval.physics5 import penalized  # noqa: E402
from abr.eval.simulator import simulate  # noqa: E402
from control import make_policy  # noqa: E402
from p4 import metrics4, sim_config  # noqa: E402

M = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "bitrate_mbps", "abandons")


def main():
    import puffer6
    rows = [json.loads(x) for x in open(sys.argv[1]) if x.strip()]
    fills = [float(x) for x in sys.argv[2:]] or [0.25, 0.5, 1.0]
    pos = json.load(open("/home/user/fc-abr/realplayer9/runs/pilot_positions.json"))
    lad, sc = Config().ladder, sim_config(True)
    out = {}
    for r in rows:
        w = puffer6.load("dev6", [pos[r["i"]]])[0]
        assert w.name == r["name"]
        for slot, pol_name in r["order"]:
            rec = out.setdefault(slot, {"real": [], "v4": [], **{f"v5_{f}": [] for f in fills}})
            rec["real"].append(r["real"][slot])
            rec["v4"].append(r["sim"][slot])
            for f in fills:
                pol = make_policy(pol_name)
                with use(penalized(pol.fetch_rule or abandon.fetch_a1, f)):
                    s = simulate(pol, w, lad, sc)
                rec[f"v5_{f}"].append(metrics4(s))
    srcs = ["real", "v4"] + [f"v5_{f}" for f in fills]
    for m in M:
        print(f"\n{m}: " + " ".join(f"{s:>9s}" for s in srcs))
        for slot, rec in out.items():
            print(f"  {slot:16s}" + " ".join(f"{np.mean([x[m] for x in rec[s]]):9.4f}" for s in srcs))
    print("\npaired ML - comparator, rebuffer_s and qoe_lin:")
    for slot in out:
        if slot == "ml":
            continue
        for m in ("rebuffer_s", "qoe_lin", "stalled"):
            print(f"  {slot:16s} {m:11s}" + " ".join(
                f"{np.mean([a[m] - b[m] for a, b in zip(out['ml'][s], out[slot][s])]):+9.4f}" for s in srcs))
    json.dump({k: v for k, v in out.items()}, open(sys.argv[1] + ".v5check.json", "w"))


if __name__ == "__main__":
    main()
