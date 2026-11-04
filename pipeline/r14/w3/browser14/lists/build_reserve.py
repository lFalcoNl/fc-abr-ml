"""Reserve of never-browser-played burned windows for the fresh browser re-check (LEDGER 1feb6508), built BEFORE any
replacement-aware screening.  Same W4b slow rule as precheck240 (first 100 s: min 8-s mean < 1500 kb/s or median < 6000 kb/s).
Excluded: W1 pilot (rp9 range(0,3000,25), rp13 range(0,6000,50)), parity40 (rp13 25+50j, j<40), precheck240, W3 round-1
dev-train sample, rp9 odd positions.  Reserve = every remaining slow window + as many normal ones (position order, rp13 first).
  cd /home/user/fc-abr/abr_v2 && python3 -I build_reserve.py OUT.json
"""
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = ["/home/user/fc-abr/abr_v2/src", "/home/user/fc-abr/pipeline"]
W3 = Path("/home/user/fc-abr-ml/pipeline/r14/w3")


def slow(cap):
    c = np.asarray(cap[:100], float)
    m8 = np.convolve(c, np.ones(8) / 8, "valid").min()
    return bool(m8 < 1500 or np.median(c) < 6000)


def main():
    import puffer6
    import r9
    import r11  # noqa: F401
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    pre = json.loads((W3 / "sim14/notes14/precheck240.json").read_text())["windows"]
    excl = {("rp13", p) for p in range(0, 6000, 50)} | {("rp9", p) for p in range(0, 3000, 25)}
    excl |= {("rp13", 25 + 50 * j) for j in range(40)}
    excl |= {tuple(x) for k in ("slow", "normal") for x in pre[k]}
    excl |= {tuple(x) for x in json.loads((W3 / "round1/devtrain_sample.json").read_text())["all"]}
    cand = [("rp13", p) for p in range(6000)] + [("rp9", p) for p in range(0, 3000, 2)]
    cand = [c for c in cand if c not in excl]
    flags = {}
    for split in ("rp13", "rp9"):
        pos = [p for s, p in cand if s == split]
        ws = puffer6.load("rp13", pos) if split == "rp13" else r9.windows("rp9", pos)
        for p, w in zip(pos, ws):
            flags[(split, p)] = slow([s.bandwidth_kbps for s in w.samples])
    s = [list(c) for c in cand if flags[c]]
    n = [list(c) for c in cand if not flags[c]][:len(s)]
    out = {"purpose": "reserve of never-browser-played burned windows for the fresh browser re-check (LEDGER 1feb6508)",
           "rule": __doc__.strip().splitlines()[1:4], "eligible": {"slow": len(s), "normal": sum(1 for c in cand if not flags[c])},
           "windows": {"slow": s, "normal": n}}
    b = json.dumps(out, indent=1).encode()
    Path(sys.argv[1]).write_bytes(b)
    print(len(s), len(n), hashlib.sha256(b).hexdigest())


main()
