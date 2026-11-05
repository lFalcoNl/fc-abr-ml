"""N5 window lists (LEDGER_X2.md N5): r150 positions (W3 progF/lc/lists/subsets_r15.json; extended train6 file) split by recording into the held-out
fold H (sha256(recording) % 5 == 0) and loop recordings; round r plays 4000 loop windows (one per recording, random.Random(15500 + r)); the held-out
regret set is 500 slow + 500 normal H windows (one per recording; amendment A-N5-1).  Stratum = W4b on the first 100 s (reporting only).  Asserts no protected recording.
  python3 -I n5_lists.py      -> lists/round{1,2,3}.json, lists/held.json"""
import hashlib
import json
import os
import random
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parents[1] / "w3"
NPZ = Path(os.environ.get("N5_TRAIN6X", "/home/user/r15data/windows6_train6x.npz"))


def main():
    pos = sorted(json.loads((W3 / "progF/lc/lists/subsets_r15.json").read_text())["subsets"]["r150"]["positions"])
    z = np.load(NPZ)
    names, cap = z["names"], z["cap"]
    prot = set(json.loads(subprocess.run(["git", "-C", str(HERE), "show", "origin/claude/r15-data:pipeline/r15/protected_recs.json"],
                                         check=True, capture_output=True).stdout)["recordings"])
    assert len(prot) == 4505
    by = {}
    for p in pos:
        nm = str(names[p]); r = nm.split("#")[0]
        assert r not in prot
        by.setdefault(r, []).append((p, nm))
    recs = sorted(by)
    held = [r for r in recs if int(hashlib.sha256(r.encode()).hexdigest(), 16) % 5 == 0]
    loop = [r for r in recs if int(hashlib.sha256(r.encode()).hexdigest(), 16) % 5 != 0]

    def win(r, rng):
        p, nm = rng.choice(by[r])
        c = np.asarray(cap[p][:100], float)
        sl = bool(np.convolve(c, np.ones(8) / 8, "valid").min() < 1500 or np.median(c) < 6000)
        return {"pos": int(p), "name": nm, "rec": r, "stratum": "slow" if sl else "normal"}
    (HERE / "lists").mkdir(exist_ok=True)
    rng = random.Random(15599)                                   # amendment A-N5-1: held-out set stratified 500 slow + 500 normal (one window per recording)
    cand = [win(r, rng) for r in sorted(held)]
    hw = [w for st in ("slow", "normal") for w in random.Random(15598).sample([x for x in cand if x["stratum"] == st], 500)]
    json.dump({"what": "N5 held-out regret set (500 slow + 500 normal H recordings)", "n_recordings_H": len(held), "windows": hw}, open(HERE / "lists" / "held.json", "w"))
    for rd in (1, 2, 3):
        rng = random.Random(15500 + rd)
        rs = rng.sample(loop, 4000)
        json.dump({"what": f"N5 round {rd} play windows", "n_recordings_loop": len(loop), "windows": [win(r, rng) for r in rs]},
                  open(HERE / "lists" / f"round{rd}.json", "w"))
    print("recordings", len(recs), "held", len(held), "loop", len(loop))
    for f in sorted((HERE / "lists").glob("*.json")):
        w = json.load(open(f))["windows"]
        print(f.name, len(w), "slow", sum(x["stratum"] == "slow" for x in w))


main()
