"""Fresh browser re-check reserve (LEDGER 1feb6508; coordinator 08:10Z): burned windows never played in the browser, disjoint BY
RECORDING (window name before '#') from every browser-played window, built BEFORE replacement-aware screening.
Pool: RP13 week (6000) + rp9 (all 3000 positions, odd ones included per the coordinator).  Browser-played (excluded with their
recordings): W1 pilot (rp9 range(0,3000,25), rp13 range(0,6000,50)), parity40 (rp13 25+50j, j<40), precheck240.
Slow rule = W4b (first 100 s: min 8-s mean < 1500 kb/s or median < 6000 kb/s).  Selection: shuffle the eligible recordings with
seed 15081 and take one window per recording (first in position order), up to 150 slow + 150 normal.
  python3 -I build_reserve.py OUT.json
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
    assert len(names["rp13"]) >= 6000 and len(names["rp9"]) >= 3000, {s: len(v) for s, v in names.items()}
    pre = json.loads((W3 / "sim14/notes14/precheck240.json").read_text())["windows"]
    played = {("rp13", p) for p in range(0, 6000, 50)} | {("rp9", p) for p in range(0, 3000, 25)}
    played |= {("rp13", 25 + 50 * j) for j in range(40)} | {tuple(x) for k in ("slow", "normal") for x in pre[k]}
    rec = lambda s, p: names[s][p].split("#")[0]  # noqa: E731
    bad = {rec(s, p) for s, p in played}
    by_rec: dict = {}
    for s, n in (("rp13", 6000), ("rp9", 3000)):
        for p in range(n):
            r = rec(s, p)
            if r in bad:
                continue
            c = np.asarray(z[s]["cap"][p][:100], float)
            sl = bool(np.convolve(c, np.ones(8) / 8, "valid").min() < 1500 or np.median(c) < 6000)
            by_rec.setdefault(r, []).append((s, p, sl))
    rs = sorted(by_rec)
    random.Random(15081).shuffle(rs)
    out = {"slow": [], "normal": []}
    for r in rs:
        s, p, sl = by_rec[r][0]
        k = "slow" if sl else "normal"
        if len(out[k]) < 150:
            out[k].append([s, p, names[s][p]])
    elig = {"recordings": len(rs), "slow_recordings": sum(by_rec[r][0][2] for r in rs)}
    doc = {"purpose": "fresh browser re-check reserve (never browser-played, recording-disjoint); LEDGER 1feb6508",
           "rule": __doc__.strip().splitlines()[:6], "eligible": elig, "excluded_recordings": len(bad), "windows": out}
    b = json.dumps(doc, indent=1).encode()
    Path(sys.argv[1]).write_bytes(b)
    print(len(out["slow"]), len(out["normal"]), elig, hashlib.sha256(b).hexdigest())


main()
