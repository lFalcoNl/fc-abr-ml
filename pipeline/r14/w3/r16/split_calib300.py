"""R16 browser-fidelity: fit / validate halves of calib300 by recording (LEDGER 'R16 browser-fidelity sim').  Recordings sorted, shuffled with
random.Random(16100), first half -> A (fit), rest -> B (validate).  Window ids as W1's calib_report (rp9 + 100000).  -> r16/calib300_split.json"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
L = HERE.parent / "cand15" / "lists"
OFF = {"rp13": 0, "rp9": 100000}
win = {}
for wk, off in OFF.items():
    for w in json.loads((L / f"calib300_{wk}.json").read_text())["windows"]:
        win[w["i"] + off] = {"rec": w["name"].split("#")[0], "stratum": w["stratum"]}
recs = sorted({v["rec"] for v in win.values()})
random.Random(16100).shuffle(recs)
A = set(recs[: len(recs) // 2])
out = {"rule": "recordings sorted, random.Random(16100).shuffle, first half = A (fit)", "n_recordings": len(recs),
       "A": sorted(i for i, v in win.items() if v["rec"] in A), "B": sorted(i for i, v in win.items() if v["rec"] not in A),
       "stratum": {str(i): v["stratum"] for i, v in sorted(win.items())}}
(HERE / "calib300_split.json").write_text(json.dumps(out) + "\n")
for h in ("A", "B"):
    print(h, len(out[h]), sum(win[i]["stratum"] == "slow" for i in out[h]))
