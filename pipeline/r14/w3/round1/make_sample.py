"""Fix the dev-train sample in devtrain_sample.json (EVEN positions only, never odd).

stratum 'all'  : the first 150 even rp9 positions in hash order (positions ascending), r10b_obs/r11c_pilot indices excluded.
stratum 'hard' : all even rp9 positions (36, only 4.2% of rp9 windows are <6 Mb/s) + the first 114 even RP13 positions whose window median capacity < 6000 kb/s, in hash order, rp9 ones not in
                 stratum 'all' (150 in total). (rp9: scanned over all 3000 windows; RP13: over all 6000.)
Window median capacity = median of the per-second capacity series (Trace.samples[].bandwidth_kbps).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r1common as C  # noqa: E402

C.init()
ex = C.L.exclusion_indices()
caps = {}
for split, n in (("rp9", 3000), ("rp13", 6000)):
    z = np.load(C._W["p6"].CACHE / f"windows6_{split}.npz")
    caps[split] = np.median(z["cap"], axis=1)
    print(split, z["cap"].shape, "median of medians", float(np.median(caps[split])), "share<6000", float((caps[split] < 6000).mean()))
even9 = [i for i in range(0, 3000, 2) if i not in ex]
allp = even9[:150]
hard9 = [i for i in even9 if caps["rp9"][i] < 6000 and i not in set(allp)]
hard13 = [i for i in range(0, 6000, 2) if caps["rp13"][i] < 6000][:150 - len(hard9)]
out = {"all": [["rp9", i] for i in allp], "hard": [["rp9", i] for i in hard9] + [["rp13", i] for i in hard13],
       "median_cap_kbps": {"rp9": {str(i): float(caps["rp9"][i]) for i in allp + hard9},
                           "rp13": {str(i): float(caps["rp13"][i]) for i in hard13}},
       "note": "even positions only; see make_sample.py"}
assert all(i % 2 == 0 for _, i in out["all"] + out["hard"])
C.SAMPLE.write_text(json.dumps(out, indent=1))
print(len(allp), len(hard9), len(hard13), "max all pos", allp[-1], "max hard9", hard9[-1] if hard9 else None, "max hard13", hard13[-1])
print("median cap of 'all' stratum:", float(np.median([caps['rp9'][i] for i in allp])))
