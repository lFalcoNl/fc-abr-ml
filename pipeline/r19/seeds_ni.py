"""NI bar and primary z of chosen variants at several bootstrap seeds (14050 = registered; the others are sensitivity only). -> SEEDS_NI.json/.md"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "pipeline" / "r14" / "w3" / "gate14"), str(HERE.parents[1] / "pipeline" / "r14" / "w3" / "r18")]
import r19_sim as S  # noqa: E402
import score_gate14 as SG  # noqa: E402
import score_r19 as SC  # noqa: E402

SEEDS = (14050, 14051, 14052, 14053, 14054, 14055)
variants = sys.argv[1:]
A, _ = SG.load_analysis("origin/main", Path(tempfile.mkdtemp()))
comps = {a: S.load_rows(S.R18ROWS, a) for a in S.COMPS}
out = {}
for v in variants:
    ml = S.load_rows(S.R18ROWS, S.R15) if v == "R15" else S.load_rows(S.C / "runs" / "m" / f"conf_r19_{v}", v)
    ids = sorted(ml)
    spec = A.default_tests()
    out[v] = {}
    for sd in SEEDS:
        boot = A.Boot([A.recording_of(ml[i]) for i in ids], 10000, sd)
        ni = SC.ni_bar(A, ml, comps, ids, boot)
        diffs, names = [], []
        for t in spec:
            key = {"robustmpc": "released_robustmpc", "fugu": "released_fugu"}.get(t["comparator"], t["comparator"])
            diffs.append(A.advantage(SC.vec(A, ml, ids, t["metric"]), SC.vec(A, comps[key], ids, t["metric"]), t["metric"]))
            names.append(f"{t['comparator']}:{t['metric']}")
        bms = boot.means_many(diffs)
        z = {n: float(d.mean() / np.std(bm, ddof=1)) for n, d, bm in zip(names, diffs, bms)}
        pv = [(1 + int(np.sum(bm <= 0.0))) / (len(bm) + 1) for bm in bms]
        _, rej = A.holm(pv, 0.05)
        tight = min(ni["cells"], key=lambda o: o["headroom"])
        out[v][sd] = {"ni_bar_met_holm": ni["all_noninferior_holm"], "ni_all_95": ni["all_noninferior_95"], "min_headroom": tight["headroom"], "tightest": f"{tight['comparator']}:{tight['metric']}",
                      "max_holm_p": max(o["p_holm"] for o in ni["cells"]), "primary_min_z": min(z.values()), "primary_all_holm_rejected": bool(all(rej))}
        print(v, sd, json.dumps(out[v][sd]), flush=True)
(HERE / "SEEDS_NI.json").write_text(json.dumps(out, indent=1) + "\n")
L = ["# NI bar and primary z at six bootstrap seeds (14050 registered; 14051-14055 sensitivity only)", "", "| variant | seed | NI bar (Holm) | min headroom | tightest cell | max Holm p | primary min z | 10 primaries Holm-rejected |", "|---|---|---|---|---|---|---|---|"]
for v, d in out.items():
    for sd, r in d.items():
        L.append(f"| {v} | {sd} | {'MET' if r['ni_bar_met_holm'] else 'NOT MET'} | {r['min_headroom']:.3f} | {r['tightest']} | {r['max_holm_p']:.4f} | {r['primary_min_z']:.2f} | {r['primary_all_holm_rejected']} |")
(HERE / "SEEDS_NI.md").write_text("\n".join(L) + "\n")
