#!/usr/bin/env python3
"""R16 C3, DESCRIPTIVE only (after registration, not a kill-rule input): how often the registered startup cap would bind
on the frozen R15 ML's logged browser decisions k = 1..3 (burned calib300), per calib300 half and stratum.
rho_min / buffer / chosen rung are the logged ones, so this is the cap on R15's own trajectory, not a counterfactual run.
    python pipeline/r16/c3/cap_binding.py --logs DIR --slow slow_ids.json --split calib300_split.json --media media.json --out pipeline/r16/c3/results"""
import argparse, collections, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import startup_diag as D  # noqa: E402

ap = argparse.ArgumentParser()
for x in ("--logs", "--slow", "--split", "--media", "--out"):
    ap.add_argument(x, required=True)
a = ap.parse_args()
md = json.loads(Path(a.media).read_text())
size = lambda k: [int(md["sizes_bytes"][str(r)][k % 76]) * 8 / 1000 for r in range(len(md["ladder_kbps"]))]
A, slow = set(json.loads(Path(a.split).read_text())["A"]), set(json.loads(Path(a.slow).read_text()))
res = collections.defaultdict(collections.Counter)
for f in sorted(Path(a.logs).glob("*.logs.jsonl.gz")):
    tag = next(t for t in D.OFF if t in f.name)
    for win in D.iter_windows(f):
        i, L = win["i"] + D.OFF[tag], win["logs"].get("ml")
        if not L:
            continue
        key = ("A" if i in A else "B", "slow" if i in slow else "normal")
        firsts = {}
        for r in sorted((r for r in L["extra"]["requests"] if r.get("end")), key=lambda r: r["end"]):
            firsts.setdefault(r["index"], r)
        dec = {d["k"]: d for d in L["extra"]["decisions"]}
        ss = sum(x["dur"] for x in D.one(L)["startup_stalls"])
        for beta in (1.0, 0.8):
            c, bound = res[key + (beta,)], False
            c["windows"] += 1; c["startup_stall_s"] += ss
            for k in (1, 2, 3):
                h = [firsts[j] for j in range(k) if j in firsts]
                if k not in dec or len(h) < k:
                    continue
                rho = min(r["bytes"] * 8 / 1000 / ((r["end"] - r["start"]) / 1000) for r in h)
                fit = [r for r, s in enumerate(size(k)) if s <= beta * rho * dec[k]["buffer_s"]]
                cap = max(fit) if fit else 0
                c["decisions"] += 1
                if dec[k]["rung"] > cap:
                    c["binds"] += 1; c["rungs_cut"] += dec[k]["rung"] - cap; bound = True
            if bound:
                c["windows_bound"] += 1; c["startup_stall_s_in_bound_windows"] += ss
out = {f"{h}_{s}_beta{b}": {k: round(v, 2) for k, v in c.items()} for (h, s, b), c in sorted(res.items())}
Path(a.out).mkdir(parents=True, exist_ok=True)
(Path(a.out) / "cap_binding.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
