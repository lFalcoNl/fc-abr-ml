"""Outage hazard (audit R2 section 4 step 6), gate-1 data: the pick (roll-in = the pick, unchanged decisions) on the X2 train6 list (2240 clean-pool windows),
at every new-segment decision: forecaster features6 (causal observations), buffer, last rung, the pick's three scenario paths (P05/P20/P50 after rq, 24 one-second
ticks from the decision), and the LABEL from the true trace: y = 1 iff the true capacity of any tick floor(t)+2 .. floor(t)+7 (the next 2-8 s) is below the
rung-1 nominal rate 360.5 kb/s.  Also y0 = any tick floor(t)-2 .. floor(t)-1 below it (the recent past, for the onset subset; observed only through goodputs).
  python3 -I hz_collect.py K/N          -> $X2_DATA/hz/s<K>of<N>.npz"""
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harness as H  # noqa: E402
from collect import DATA, windows  # noqa: E402

R1 = 360.5


def main():
    k, n = map(int, sys.argv[1].split("/"))
    H.init()
    mk = H.train6_loader()
    out = DATA / "hz"; out.mkdir(parents=True, exist_ok=True)
    rows = {key: [] for key in ("f6", "scen", "buf", "last", "k", "y", "y0", "slow", "fold", "rec", "win")}
    import hashlib
    t0 = time.perf_counter()
    for w in (x for x in windows() if x["i"] % n == k):
        tr = mk(w["pos"])
        tb = np.array([s.bandwidth_kbps for s in tr.samples], float)
        recs, _ = H.run(tr, w["pos"] % 5, "pick", label=False)
        for r in recs:
            if "f6" not in r or "t" not in r:
                continue
            j = int(np.floor(r["t"]))
            fut = tb[np.mod(np.arange(j + 2, j + 8), len(tb))]
            past = tb[np.mod(np.arange(j - 2, j), len(tb))] if j >= 2 else np.array([R1 + 1])
            rows["f6"].append(r["f6"]); rows["scen"].append(r["scen"]); rows["buf"].append(r["buf"]); rows["last"].append(r["last"]); rows["k"].append(r["k"])
            rows["y"].append(bool(fut.min() < R1)); rows["y0"].append(bool(past.min() < R1)); rows["slow"].append(w["stratum"] == "slow")
            rows["fold"].append(w["fold"]); rows["rec"].append(int(hashlib.sha256(w["rec"].encode()).hexdigest()[:12], 16)); rows["win"].append(w["i"])
    np.savez_compressed(out / f"s{k}of{n}.npz", **{key: np.asarray(v) for key, v in rows.items()})
    print("DONE", k, n, len(rows["y"]), f"{time.perf_counter() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
