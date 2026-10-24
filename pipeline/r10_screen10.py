"""Threshold screen of the v5 trigger on TRAIN-select under v5 (training data; no dev data is read).

    cd abr_v2 && python screen10.py SPEC NAME th1,th2,...
For each threshold: candidate SPEC's five seeds with trigger abandon10 at that threshold on TRAIN-select 0..999 under
v5, against the comparators' v5 rows; prints means and the Part B target's mean-unit misses.
"""
import json
import sys

import numpy as np

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import ml8  # noqa: E402
import r9  # noqa: E402
import r10  # noqa: E402

spec_file, name, ths = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(",")]
comps = r10.comps_rows("trainsel", 0.5)
for th in ths:
    spec = json.loads(open(spec_file).read())
    for sd in spec["seeds"]:
        sd["abandon_threshold"] = th
    ml = r10.ml_specs(spec, f"learned10:{th},0,0.5", "10")
    rows = r10.play("trainsel", list(range(r10.CAL_N)), ml, r10.RUNS / f"{name}_t{th:g}" / f"trainsel_0_{r10.CAL_N}.jsonl", 0.5)
    merged = [{"name": b["name"], "m": {**b["m"], **c["m"]}} for b, c in zip(comps, rows, strict=True)]
    t = ml8.target(merged)
    passed, of = r9.count(t)
    misses = [f"{c} {m}" for c, cc in t["units"]["mean"]["comparators"].items() for m, v in cc["tests"].items() if not v["pass"]]
    m = {x: np.mean([[r["m"][f"ml_s{k}"][x] for k in range(5)] for r in merged]) for x in ("qoe_lin", "stalled", "rebuffer_s", "abandons")}
    cm = {c: (np.mean([r["m"][c]["qoe_lin"] for r in merged]), np.mean([r["m"][c]["stalled"] for r in merged])) for c in ("ttp_mpc", "robustmpc", "bola")}
    print(f"[screen10 {name} th {th}] {passed}/{of}; ML " + " ".join(f"{k} {v:.4f}" for k, v in m.items()) +
          " | " + " ".join(f"{c} qoe {q:.4f} stalled {s:.4f}" for c, (q, s) in cm.items()) + f" | mean-unit misses: {misses}", flush=True)
