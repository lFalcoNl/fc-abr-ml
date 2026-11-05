"""Forecaster data learning curve (owner task, coordinator 13:00Z): subsets, held-out evaluation list, calibration lists.  Development only.

Training pool = the g8c forecaster's own bank positions of train6 (0..7999 and 10000..29999; 8000..9999 never in any bank) MINUS every position whose
recording is in a protected list (cand15 conf.json / sel.json, browser14 reserve_fresh.json, devweek14 confirm14b / holdout14b / stageB14): the
standing rule forbids opening SEL/CONF/... data for training (g8c itself was trained on them; it is reported as the reference point only).
Subsets are drawn BY RECORDING (recording = name.split('#')[0]) from the recordings of the training pool, nested within a draw: draw d (seed 15300 + d)
shuffles the sorted recording list once; 25% = the first quarter of the recordings, 50% = the first half; every position of a chosen recording is in.
Draws a, b (d = 1, 2).  f100 = the whole clean pool (retrained with the same recipe).
Held-out evaluation E: train6 TRAIN-select positions 8000..9999 whose recording occurs in NO training-pool position (so held out for every fraction)
and in none of the protected lists (cand15 conf.json / sel.json, browser14 reserve_fresh.json, devweek14 confirm14b / holdout14b / stageB14: asserted).
These recordings are outside the pool the SEL/CONF recording split was drawn from, so they are on neither side of it.  Stratum: calpool's W4b flag.
Calibration list per subset: recal15/lists/cal_train6.json windows whose recording is in the subset (the rq bins map is re-fit on those only).
  python3 -I lc_lists.py      -> lists/{subsets.json, eval_E.json, cal_<frac><draw>.json}"""
import json
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parents[1]
sys.path.insert(0, str(W3 / "recal15"))
import calpool as CP  # noqa: E402

POOL0 = list(range(8000)) + list(range(10000, 30000))
PROTECTED = ("cand15/lists/conf.json", "cand15/lists/sel.json", "browser14/lists/reserve_fresh.json", "devweek14/lists/confirm14b.json",
             "devweek14/lists/holdout14b.json", "devweek14/lists/stageB14.json")


def protected_recs():
    import re
    out = set()
    for f in PROTECTED:
        out |= {m.split("#")[0] for m in re.findall(r"puffer/[A-Za-z0-9+/=_-]+#", (W3 / f).read_text())}
    return out


def main():
    out = HERE / "lists"
    out.mkdir(exist_ok=True)
    z6 = dict(np.load(CP.CACHE / "windows6_train6.npz"))
    names = [str(x) for x in z6["names"]]
    rec_of = [n.split("#")[0] for n in names]
    prot = protected_recs()
    POOL = [p for p in POOL0 if rec_of[p] not in prot]
    pool_recs = sorted({rec_of[p] for p in POOL})
    subsets = {"pool_positions": len(POOL), "pool_recordings": len(pool_recs), "excluded_protected_positions": len(POOL0) - len(POOL),
               "subsets": {"f100": {"recordings": len(pool_recs), "positions": POOL}}}
    for d, tag in ((1, "a"), (2, "b")):
        r = list(pool_recs)
        random.Random(15300 + d).shuffle(r)
        for frac in (25, 50):
            chosen = set(r[:round(len(r) * frac / 100)])
            pos = [p for p in POOL if rec_of[p] in chosen]
            subsets["subsets"][f"f{frac}{tag}"] = {"recordings": len(chosen), "positions": pos}
    for t in ("a", "b"):
        assert set(subsets["subsets"][f"f25{t}"]["positions"]) <= set(subsets["subsets"][f"f50{t}"]["positions"])
    (out / "subsets.json").write_text(json.dumps(subsets))
    pool0_recs = {rec_of[q] for q in POOL0}
    E = []
    for p in range(8000, 10000):
        r = rec_of[p]
        if r in pool0_recs or r in prot:                              # held out from EVERY training position (also the excluded protected ones)
            continue
        E.append({"pos": p, "name": names[p], "stratum": "slow" if CP.w4b(z6["cap"][p]) else "normal", "rec": r, "i": len(E), "seed": p % 5,
                  "set": "train6"})
    (out / "eval_E.json").write_text(json.dumps({"windows": E, "rule": __doc__.split("Held-out evaluation E: ")[1].split("\n  python3")[0]}))
    cal = json.loads((W3 / "recal15/lists/cal_train6.json").read_text())["windows"]
    for k, v in subsets["subsets"].items():
        chosen = {rec_of[p] for p in v["positions"]}
        ws = [w for w in cal if w["rec"] in chosen]
        (out / f"cal_{k[1:]}.json").write_text(json.dumps({"windows": ws}))
        print(k, "recordings", v["recordings"], "positions", len(v["positions"]), "cal windows", len(ws),
              "cal slow", sum(w["stratum"] == "slow" for w in ws))
    print("E windows", len(E), "slow", sum(w["stratum"] == "slow" for w in E), "recordings", len({w["rec"] for w in E}))


if __name__ == "__main__":
    main()
