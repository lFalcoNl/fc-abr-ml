"""imit15 training window list: train6 positions 0..7999 and 10000..29999, minus every recording in cand15/lists/{sel,conf}.json and
browser14/lists/reserve_fresh.json.  Slow rule W4b (first 100 s: min 8-s moving mean < 1500 kb/s or median < 6000 kb/s), as build_selconf.py.
Sample N windows (50/50 slow/normal), at most MAXPER windows per recording (default 2), seed 15200 -> lists/train_windows.json.
  python3 -I make_windows.py [N=6000]"""
import json
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
Z = Path("/home/user/fc-abr/datasets/puffer/windows6_train6.npz")


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
    maxper = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    import hashlib
    assert hashlib.sha256(Z.read_bytes()).hexdigest().startswith("491a57ff")
    z = np.load(Z)
    names, cap = z["names"], z["cap"]
    excl = set()
    for f in ("cand15/lists/sel.json", "cand15/lists/conf.json"):
        excl |= {w["name"].split("#")[0] for w in json.loads((W3 / f).read_text())["windows"]}
    res = json.loads((W3 / "browser14/lists/reserve_fresh.json").read_text())
    excl |= {x[2].split("#")[0] for k in ("slow", "normal") for x in res["windows"][k]}
    by = {"slow": {}, "normal": {}}
    nex = 0
    for p in list(range(8000)) + list(range(10000, 30000)):
        nm = str(names[p]); r = nm.split("#")[0]
        if r in excl:
            nex += 1
            continue
        c = np.asarray(cap[p][:100], float)
        sl = bool(np.convolve(c, np.ones(8) / 8, "valid").min() < 1500 or np.median(c) < 6000)
        by["slow" if sl else "normal"].setdefault(r, []).append((p, nm))
    rng = random.Random(15200)
    out = []
    tgt = n // 2
    for st in ("slow", "normal"):
        recs = sorted(by[st]); rng.shuffle(recs)
        pick = []
        for r in recs:                       # round 1: one per recording; later rounds add more windows of the same recordings up to maxper
            pick.append((r, rng.choice(by[st][r])))
        rng.shuffle(pick)
        sel = pick[:tgt]
        if len(sel) < tgt:
            extra = [(r, w) for r in recs for w in by[st][r] if (r, w) not in set(pick)]
            rng.shuffle(extra)
            cnt = {}
            for r, w in sel: cnt[r] = cnt.get(r, 0) + 1
            for r, w in extra:
                if len(sel) >= tgt: break
                if cnt.get(r, 0) < maxper:
                    sel.append((r, w)); cnt[r] = cnt.get(r, 0) + 1
        print(st, "recordings available", len(recs), "windows available", sum(len(v) for v in by[st].values()), "picked", len(sel))
        tgt = min(tgt, len(sel))                # 50/50: slow recordings limit the size
        out += [dict(set="train6", pos=int(w[0]), name=w[1], stratum=st, rec=r) for r, w in sel]
    rng.shuffle(out)
    for i, w in enumerate(out):
        w["i"] = i; w["seed"] = w["pos"] % 5
    recs = sorted({w["rec"] for w in out})
    assert not set(recs) & excl
    json.dump({"purpose": "imit15 training windows (train6 only, disjoint by recording from SEL/CONF/reserve_fresh)", "seed": 15200, "excluded_recordings": len(excl),
               "n": len(out), "n_recordings": len(recs), "windows": out}, open(HERE / "lists" / "train_windows.json", "w"))
    print("excluded recordings", len(excl), "windows skipped", nex, "total", len(out), "recordings", len(recs))


main()
