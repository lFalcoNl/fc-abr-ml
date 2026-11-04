"""Calibration window pool of the L2 recalibration: train6 positions 0..7999 and 10000..29999 ONLY, restricted to recordings that are
  (a) in the SEL half of the recording split of cand15/lists/build_selconf.py (re-derived here, seed 15090; never a CONF recording), and
  (b) not the recording of any SEL window (cand15/lists/sel.json), and not a reserve_fresh recording.
So no calibration window shares a recording with an evaluation window.  Slow = W4b on the first 100 s of the window.
  python3 -I calpool.py N_SLOW N_NORMAL OUT.json [seed]     (normal: one window per recording; slow: up to 8 per slow recording; seeded picks)"""
import json
import random
import sys
from pathlib import Path

import numpy as np

W3 = Path("/home/user/fc-abr-ml/pipeline/r14/w3")
CACHE = Path("/home/user/fc-abr/datasets/puffer")
PER_SLOW = 8


def w4b(cap100):
    c = np.asarray(cap100[:100], float)
    return bool(np.convolve(c, np.ones(8) / 8, "valid").min() < 1500 or np.median(c) < 6000)


def build(n_slow, n_norm, seed=15200):
    import hashlib
    f6 = CACHE / "windows6_train6.npz"
    assert hashlib.sha256(f6.read_bytes()).hexdigest().startswith("491a57ff")
    z6 = dict(np.load(f6))
    names = {s: [str(x) for x in dict(np.load(CACHE / f"windows6_{s}.npz"))["names"]] for s in ("rp9", "rp13")}
    names["train6"] = [str(x) for x in z6["names"]]
    pos = {"rp9": range(3000), "rp13": range(6000), "train6": list(range(8000)) + list(range(10000, 30000))}
    res = json.loads((W3 / "browser14/lists/reserve_fresh.json").read_text())
    res_rec = {x[2].split("#")[0] for k in ("slow", "normal") for x in res["windows"][k]}
    recs = set()
    for s in ("rp9", "rp13", "train6"):
        for p in pos[s]:
            r = names[s][p].split("#")[0]
            if r not in res_rec:
                recs.add(r)
    recs = sorted(recs)
    random.Random(15090).shuffle(recs)
    sel_split = set(recs[:round(len(recs) * 2 / 3)])
    sel = json.loads((W3 / "cand15/lists/sel.json").read_text())["windows"]
    sel_rec = {w["name"].split("#")[0] for w in sel}
    assert sel_rec <= sel_split, "re-derived split does not reproduce sel.json"
    by = {}
    for p in pos["train6"]:
        r = names["train6"][p].split("#")[0]
        if r in sel_split and r not in sel_rec and r not in res_rec:
            by.setdefault(r, []).append((p, w4b(z6["cap"][p])))
    rng = random.Random(seed)
    slow_recs = sorted(r for r, v in by.items() if any(s for _, s in v))
    rng.shuffle(slow_recs)
    slow = []                                   # up to PER_SLOW slow windows of each slow recording (only 419 slow recordings are free of SEL/CONF)
    for r in slow_recs:
        ps = sorted(p for p, s in by[r] if s)
        rng.shuffle(ps)
        slow += [(r, p) for p in ps[:PER_SLOW]]
    rng.shuffle(slow)
    slow = slow[:n_slow]
    used = {r for r in slow_recs}
    norm_recs = sorted(r for r, v in by.items() if r not in used and any(not s for _, s in v))
    rng.shuffle(norm_recs)
    norm = [(r, rng.choice([p for p, s in by[r] if not s])) for r in norm_recs[:n_norm]]
    info = {"recordings_available": len(by), "slow_recordings_available": len(slow_recs), "normal_recordings_available": len(norm_recs),
            "sel_split_recordings": len(sel_split), "sel_window_recordings_excluded": len(sel_rec)}
    wins = [dict(pos=p, name=names["train6"][p], stratum="slow", rec=r) for r, p in sorted(slow, key=lambda x: x[1])] + \
           [dict(pos=p, name=names["train6"][p], stratum="normal", rec=r) for r, p in sorted(norm, key=lambda x: x[1])]
    for i, w in enumerate(wins):
        w["i"], w["seed"], w["set"] = i, w["pos"] % 5, "train6"
    return {"purpose": "L2 recalibration calibration windows (train6 positions 0-7999, 10000-29999 only; no SEL/CONF/reserve recording)", "seed": seed, **info,
            "n_slow": len(slow), "n_normal": len(norm), "windows": wins}


if __name__ == "__main__":
    doc = build(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[4]) if len(sys.argv) > 4 else 15200)
    Path(sys.argv[3]).write_text(json.dumps(doc, indent=1))
    print({k: v for k, v in doc.items() if k != "windows"})
