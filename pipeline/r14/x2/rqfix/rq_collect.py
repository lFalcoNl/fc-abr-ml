"""Fixes 2/3 (MISTAKES.md section 4): ON-POLICY calibration data for the rq level map.  The pick (current forecaster; R15_FC_DIR for f100) on the clean-pool
calibration windows (progF/lc/lists/cal_100.json: 1942 train6 windows, all recordings in the f100 clean pool), instance = the list's seed field (as recal15/collect.py).
At every decision: the RAW forecaster table (15 taus x 12 horizons, before rq, sorted), the forecaster's level lvl, k, the decision clock t, and the realised mean
capacity over [t, t + GRID[j]] (sim15 trace physics with wrap; t = the decision time, where srch's scenario paths start), z = log(R / lvl).
  python3 -I rq_collect.py K/N OUT_DIR"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
X2 = HERE.parent
W3 = X2.parent / "w3"
sys.path[:0] = [str(X2), str(W3 / "recal15")]
import harness as H  # noqa: E402

LIST = W3 / "progF" / "lc" / "lists" / "cal_100.json"


def main():
    k, n = map(int, sys.argv[1].split("/"))
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    H.init()
    import importlib.util as ilu
    sp = ilu.spec_from_file_location("recal15_collect_fn", W3 / "recal15" / "collect.py")
    src = (W3 / "recal15" / "collect.py").read_text()
    ns: dict = {"np": np}
    exec(compile(src[src.index("def cum_fn"):src.index("    return C") + len("    return C")], "recal15/collect.py:cum_fn", "exec"), ns)   # recal15's own cum_fn, verbatim
    RC = type("RC", (), {"cum_fn": staticmethod(ns["cum_fn"])})
    import rq
    mk = H.train6_loader()
    wins = json.loads(LIST.read_text())["windows"]
    cols = {c: [] for c in ("raw", "lvl", "k", "t", "z", "win", "stratum", "rec", "seed")}
    t0 = time.perf_counter()
    for w in wins:
        if w["i"] % n != k:
            continue
        assert w["set"] == "train6"
        tr = mk(w["pos"])
        assert tr.name == w["name"]
        c, pr = H.probe_for(int(w["seed"]))
        rqf = pr.pol._rq
        recs, s = H.run(tr, int(w["seed"]), "pick", label=False)
        C = RC.cum_fn(tr)
        for r in recs:
            if "f6" not in r or "t" not in r:
                continue
            raw = np.sort(np.asarray(rqf.fc(r["f6"]), float), axis=0)
            lvl = float(r["lvl"])
            R = (C(r["t"] + rq.GRID) - C(r["t"])) / rq.GRID
            cols["raw"].append(raw.astype(np.float32)); cols["lvl"].append(lvl); cols["k"].append(r["k"]); cols["t"].append(r["t"])
            cols["z"].append(np.log(np.maximum(R, 1e-3) / lvl).astype(np.float32)); cols["win"].append(w["i"])
            cols["stratum"].append(1 if w["stratum"] == "slow" else 0); cols["rec"].append(w["rec"]); cols["seed"].append(int(w["seed"]))
    np.savez_compressed(out / f"s{k}of{n}.npz", **{c: np.asarray(v) for c, v in cols.items()})
    print("DONE", k, n, len(cols["k"]), f"{time.perf_counter() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
