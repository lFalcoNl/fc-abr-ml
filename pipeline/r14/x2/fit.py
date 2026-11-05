"""Train the round-r students: model r{r}_f{f} on fold f's decisions of rounds 0..r ($X2_DATA/r*/s*.npz).  python3 -I fit.py ROUND"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import student as ST  # noqa: E402
from collect import DATA  # noqa: E402


def load(rounds):
    parts = []
    for r in rounds:
        for f in sorted((DATA / f"r{r}").glob("s*of*.npz")):
            if ".tmp" in f.name:
                continue
            z = dict(np.load(f)); z["round"] = np.full(len(z["win"]), r, np.int8); parts.append(z)
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}


def main():
    rnd = int(sys.argv[1])
    d = load(range(rnd + 1))
    info = {}
    for fo in (0, 1):
        m = d["fold"] == fo
        info[fo] = ST.train(d["X"][m].astype(np.float64), d["Jt"][m].astype(np.float64), d["r_pick"][m].astype(int), d["slow"][m],
                            HERE / "models" / f"r{rnd}_f{fo}.npz", seed=rnd * 10 + fo)
    print(json.dumps({"round": rnd, "n": int(len(d["win"])), "folds": info}))


if __name__ == "__main__":
    main()
