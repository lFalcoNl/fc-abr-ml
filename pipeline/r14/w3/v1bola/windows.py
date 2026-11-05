"""Burned browser windows (W1 pilot, parity40, precheck): browser logs paired with their (set, pos).  Development only.
  python3 -I windows.py W1RO OUT.json      W1RO = a checkout of origin/claude/r14-w1 holding realdash14/results"""
import glob, json, re, sys
from pathlib import Path
import numpy as np
sys.path[:0] = ["/home/user/fc-abr/pipeline"]
from puffer4 import CACHE


def main(w1, out):
    names = {}
    for s in ("rp13", "rp9"):
        for p, n in enumerate(np.load(CACHE / f"windows6_{s}.npz")["names"]):
            names.setdefault(str(n), []).append((s, p))
    z = {s: np.load(CACHE / f"windows6_{s}.npz") for s in ("rp13", "rp9")}
    rows = {}
    for kind in ("pilot", "parity40", "precheck"):
        for f in sorted(glob.glob(f"{w1}/realdash14/results/{kind}/*.scored.jsonl")):
            if not re.fullmatch(rf"{kind}(_rp\d+)?_\d+\.scored\.jsonl", Path(f).name):     # shard files only (not the all/pooled/slow/normal merges)
                continue
            run = Path(f).name.replace(".scored.jsonl", "")
            for l in open(f):
                r = json.loads(l)
                c = names[r["name"]]
                assert len(c) == 1, (r["name"], c)
                s, p = c[0]
                cap = np.asarray(z[s]["cap"][p][:100], float)
                slow = bool(np.convolve(cap, np.ones(8) / 8, "valid").min() < 1500 or np.median(cap) < 6000)   # W4b rule, first 100 s
                key = (s, p)
                if key in rows:
                    rows[key]["dups"].append(run)
                    continue
                rows[key] = dict(set=s, pos=p, i=r["i"], name=r["name"], run=run, kind=kind, slow=slow, dups=[],
                                 rec=r["name"].split("#")[0], browser={a: v for a, v in r["arms"].items() if a.startswith("dashjs")})
    L = sorted(rows.values(), key=lambda x: (x["set"], x["pos"]))
    Path(out).write_text(json.dumps(L))
    print(len(L), "windows;", sum(x["slow"] for x in L), "slow;", {k: sum(x["kind"] == k for x in L) for k in ("pilot", "parity40", "precheck")}, "dups", sum(len(x["dups"]) for x in L))


main(*sys.argv[1:3])
