"""SEL / CONF selection pools for the replacement-aware ML (PANEL_ML_WIN_PLAN 'Choosing the winner without overfitting'): burned/training dev data only.
Pool: rp9 (all 3000) + RP13 week (6000; puffer6.FIRST_DAY["rp13"]=2023-12-01, KEEP6 6000) + train6 positions 0..7999 and 10000..29999
(train6 = Puffer 2022-01-01..14, windows6_train6.npz sha256 491a57ff...; 8000..9999 = TRAIN-select is NOT used).
Excluded: every window whose recording (name before '#') is in browser14/lists/reserve_fresh.json.
Slow rule W4b (first 100 s: min 8-s moving mean < 1500 kb/s or median < 6000 kb/s), as build_reserve.py / build_screen.py.
Split BY RECORDING (not window): recordings sorted, shuffled with random.Random(15090); first 2/3 -> SEL, the rest -> CONF.
Within each split: slow windows first (one random window per slow recording; if fewer slow recordings than the target, extra slow windows of the same
recordings are added), then the same number of normal windows (one per recording, recordings not used by a slow pick, random).  Target SEL 600+600, CONF 300+300.
ML seed of a window = position % 5.   python3 -I build_selconf.py OUTDIR
"""
import hashlib
import json
import random
import sys
from pathlib import Path

import numpy as np

W3 = Path("/home/user/fc-abr-ml/pipeline/r14/w3")
CACHE = Path("/home/user/fc-abr/datasets/puffer")
TARGET = {"sel": 600, "conf": 300}


def main():
    z = {s: dict(np.load(CACHE / f"windows6_{s}.npz")) for s in ("rp13", "rp9", "train6")}
    pos = {"rp9": list(range(3000)), "rp13": list(range(6000)), "train6": list(range(8000)) + list(range(10000, 30000))}
    for s, n in (("rp9", 3000), ("rp13", 6000), ("train6", 30000)):
        assert len(z[s]["names"]) >= n, s
    res = json.loads((W3 / "browser14/lists/reserve_fresh.json").read_text())
    res_rec = {x[2].split("#")[0] for k in ("slow", "normal") for x in res["windows"][k]}
    by_rec, excl = {}, {}
    for s in ("rp9", "rp13", "train6"):
        excl[s] = 0
        for p in pos[s]:
            nm = str(z[s]["names"][p])
            r = nm.split("#")[0]
            if r in res_rec:
                excl[s] += 1
                continue
            c = np.asarray(z[s]["cap"][p][:100], float)
            sl = bool(np.convolve(c, np.ones(8) / 8, "valid").min() < 1500 or np.median(c) < 6000)
            by_rec.setdefault(r, []).append((s, p, nm, sl))
    recs = sorted(by_rec)
    random.Random(15090).shuffle(recs)
    k = round(len(recs) * 2 / 3)
    split = {"sel": recs[:k], "conf": recs[k:]}
    assert not set(split["sel"]) & set(split["conf"])
    out = Path(sys.argv[1])
    info = {}
    for name in ("sel", "conf"):
        rng = random.Random({"sel": 15091, "conf": 15092}[name])
        rs = sorted(split[name])
        slow_recs = [r for r in rs if any(w[3] for w in by_rec[r])]
        rng.shuffle(slow_recs)
        tgt = TARGET[name]
        slow = []
        for r in slow_recs[:tgt]:
            slow.append(rng.choice([w for w in by_rec[r] if w[3]]))
        extra = 0
        if len(slow) < tgt:                                     # second pass: more slow windows from the same recordings
            have = {(w[0], w[1]) for w in slow}
            pool = [w for r in slow_recs for w in by_rec[r] if w[3] and (w[0], w[1]) not in have]
            rng.shuffle(pool)
            add = pool[:tgt - len(slow)]
            extra = len(add)
            slow += add
        used = {w[2].split("#")[0] for w in slow}
        norm_recs = [r for r in rs if r not in used and any(not w[3] for w in by_rec[r])]
        rng.shuffle(norm_recs)
        m = min(len(slow), tgt, len(norm_recs))
        slow = slow[:m]
        normal = [rng.choice([w for w in by_rec[r] if not w[3]]) for r in norm_recs[:m]]
        srt = lambda L: sorted(L, key=lambda w: (w[0], w[1]))  # noqa: E731
        wins = [dict(set=w[0], pos=w[1], name=w[2], stratum="slow") for w in srt(slow)] + [dict(set=w[0], pos=w[1], name=w[2], stratum="normal") for w in srt(normal)]
        for i, w in enumerate(wins):
            w["i"] = i
            w["seed"] = w["pos"] % 5
        cnt = lambda st: {s: sum(1 for w in wins if w["stratum"] == st and w["set"] == s) for s in ("rp9", "rp13", "train6")}  # noqa: E731
        info[name] = {"recordings_in_split": len(rs), "slow_recordings_available": len(slow_recs), "normal_recordings_available": len(norm_recs),
                      "extra_slow_windows_same_recording": extra, "n_slow": len(slow), "n_normal": len(normal),
                      "n_recordings": len({w["name"].split("#")[0] for w in wins}), "slow_by_set": cnt("slow"), "normal_by_set": cnt("normal")}
        doc = {"purpose": f"{name.upper()} pool for r15 cell selection (burned/training dev data)", "rule": __doc__.strip().splitlines()[:9],
               "reserve_recordings_excluded": len(res_rec), "windows_excluded_by_recording": excl, **info[name], "windows": wins}
        b = json.dumps(doc, indent=1).encode()
        (out / f"{name}.json").write_bytes(b)
        print(name, {k_: v for k_, v in info[name].items()}, hashlib.sha256(b).hexdigest())
    print("recordings", len(recs), "excluded windows", excl)


main()
