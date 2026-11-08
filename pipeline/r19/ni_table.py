"""Confirmatory non-inferiority bar (DECISIONS 10:20/10:40) for R15 and the variants that pass the minimum criterion, on the full dev 4000. -> NI_BAR.md/.json"""
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "pipeline" / "r14" / "w3" / "gate14"), str(HERE.parents[1] / "pipeline" / "r14" / "w3" / "r18")]
import r19_sim as S  # noqa: E402
import score_gate14 as SG  # noqa: E402
import score_r19 as SC  # noqa: E402

variants = sys.argv[1:] or ["R15", "r19a", "r19b", "r19c", "r19e_s2", "r19d_f15", "r19h", "r19l"]
A, _ = SG.load_analysis("origin/main", Path(tempfile.mkdtemp()))
comps = {a: S.load_rows(S.R18ROWS, a) for a in S.COMPS}
res = {}
for v in variants:
    ml = S.load_rows(S.R18ROWS, S.R15) if v == "R15" else S.load_rows(S.C / "runs" / "m" / f"conf_r19_{v}", v)
    ids = sorted(ml)
    boot = A.Boot([A.recording_of(ml[i]) for i in ids], 10000, 14050)
    res[v] = SC.ni_bar(A, ml, comps, ids, boot)
    bad = [(o["comparator"], o["metric"]) for o in res[v]["cells"] if not o["noninferior_holm"]]
    print(v, "NI bar", "MET" if res[v]["all_noninferior_holm"] else "NOT MET", bad, flush=True)
(HERE / "NI_BAR.json").write_text(json.dumps(res, indent=1) + "\n")
L = ["# Confirmatory non-inferiority bar on the full dev 4000 (12 cells: startup <= 0.25 s, stall_count <= 0.05, vmaf_p5 <= 1.0 worse, vs each comparator, pooled; one-sided 95% bootstrap lower bound; Holm over 12)", "",
     "Each cell: ML advantage lower bound (margin); non-inferior = bound above -margin. Holm verdict in the last row.", ""]
cols = [(c, m) for c, _ in SC.NI_COMPS for m in SC.NI_MARGINS]
L += ["| variant | " + " | ".join(f"{c[:6]} {m[:8]}" for c, m in cols) + " | NI bar (Holm) |", "|---" * (len(cols) + 2) + "|"]
for v, r in res.items():
    cell = {(o["comparator"], o["metric"]): o for o in r["cells"]}
    L.append(f"| {v} | " + " | ".join(f"{cell[k]['lower95_onesided']:.3g} ({-cell[k]['margin']:g}){'' if cell[k]['noninferior_holm'] else ' X'}" for k in cols) + f" | {'MET' if r['all_noninferior_holm'] else 'NOT MET'} |")
(HERE / "NI_BAR.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
