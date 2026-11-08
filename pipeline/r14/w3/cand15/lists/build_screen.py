"""Screening set for the replacement-aware ML (LEDGER 1feb6508): burned dev data only.
Pool: RP13 week (6000 positions) + rp9 (3000), minus every window whose recording (name before '#') is in browser14/lists/reserve_fresh.json.
Slow rule = W4b / build_reserve.py (first 100 s: min 8-s moving mean < 1500 kb/s or median < 6000 kb/s).  All slow windows, up to 500 (random
subset, seed 15082, if more), and the same number of normal windows (random, seed 15082).  ML seed of a window = position % 5.
  python3 -I build_screen.py OUT.json
"""
import hashlib
import json
import random
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = ["/home/user/fc-abr/abr_v2/src", "/home/user/fc-abr/pipeline"]
W3 = Path("/home/user/fc-abr-ml/pipeline/r14/w3")


def main():
    from puffer4 import CACHE
    z = {s: dict(np.load(CACHE / f"windows6_{s}.npz")) for s in ("rp13", "rp9")}
    names = {s: [str(x) for x in z[s]["names"]] for s in z}
    n = {"rp13": 6000, "rp9": 3000}
    assert len(names["rp13"]) >= 6000 and len(names["rp9"]) >= 3000
    res = json.loads((W3 / "browser14/lists/reserve_fresh.json").read_text())
    res_rec = {x[2].split("#")[0] for k in ("slow", "normal") for x in res["windows"][k]}
    slow, normal, excl = [], [], 0
    for s in ("rp13", "rp9"):
        for p in range(n[s]):
            nm = names[s][p]
            if nm.split("#")[0] in res_rec:
                excl += 1
                continue
            c = np.asarray(z[s]["cap"][p][:100], float)
            sl = bool(np.convolve(c, np.ones(8) / 8, "valid").min() < 1500 or np.median(c) < 6000)
            (slow if sl else normal).append([s, p, nm])
    rng = random.Random(15082)
    n_slow_pool, n_norm_pool = len(slow), len(normal)
    rng.shuffle(slow)
    slow = slow[:500]
    m = len(slow)
    rng.shuffle(normal)
    normal = sorted(normal[:m], key=lambda x: (x[0], x[1]))
    slow = sorted(slow, key=lambda x: (x[0], x[1]))
    wins = [dict(set=s, pos=p, name=nm, stratum="slow") for s, p, nm in slow] + [dict(set=s, pos=p, name=nm, stratum="normal") for s, p, nm in normal]
    for i, w in enumerate(wins):
        w["i"] = i
        w["seed"] = w["pos"] % 5
    doc = {"purpose": "replacement-aware ML screening set (burned dev data; includes browser-played pre-check slow windows)", "rule": __doc__.strip().splitlines()[:6],
           "reserve_recordings_excluded": len(res_rec), "windows_excluded_by_recording": excl, "pool_slow": n_slow_pool, "pool_normal": n_norm_pool,
           "n_slow": len(slow), "n_normal": len(normal), "n_recordings": len({w["name"].split("#")[0] for w in wins}), "windows": wins}
    b = json.dumps(doc, indent=1).encode()
    Path(sys.argv[1]).write_bytes(b)
    print({k: v for k, v in doc.items() if k not in ("windows", "rule")}, hashlib.sha256(b).hexdigest())


main()
