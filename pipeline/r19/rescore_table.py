"""Verdict table of every scored variant under the do-no-harm rule with the 0.5 VMAF tolerance (DECISIONS 09:20), old strict result alongside. Reads SIMCHECK_R19*.json."""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
names = [("r19a", "R19a"), ("r19b", "R19b"), ("r19c", "R19c"), ("r19e_s2", "R19e_s2"), ("r19d_f15", "R19d_f15"), ("r19f", "R19f"), ("r19g_m0", "R19g_m0"), ("r19h", "R19h"),
         ("r19i", "R19i"), ("r19m_c3", "R19m_c3"), ("r19l", "R19l")]
rows, out = [], {}
for v, tag in names:
    o = {}
    for h, suf in (("full", ""), ("A", "_halfA"), ("B", "_halfB")):
        p = H / f"SIMCHECK_{tag}{suf}.json"
        if not p.exists():
            continue
        r = json.loads(p.read_text())
        vm = min(x["diff_advantage_mean"] for x in r["paired_primary"] if x["metric"] == "vmaf_mean")
        o[h] = {"PASS": r["PASS"], "PASS_strict_old": r.get("PASS_strict_old_rule"), "gate_holds": r["gate"]["gate_holds"], "min_z": round(r["gate"]["min_z"], 2),
                "violations": r["gate"]["secondary_violations"], "cells_harmed": r["paired_primary_n_significantly_worse"], "cells_harmed_strict": r.get("paired_primary_n_significantly_worse_strict"),
                "vmaf_vs_R15": round(vm, 4), "target_met": r["target"]["R19_TARGET_MET"], "informational_losses": len(r["target"]["informational_losses"])}
    out[v] = o
    f = o.get("full", {})
    rows.append(f"| {tag} | " + " | ".join(
        f"{'PASS' if o[k]['PASS'] else 'FAIL'}" + ("" if k != "full" else "") + f" (z {o[k]['min_z']}, gate {o[k]['gate_holds']}, viol {o[k]['violations']}, harmed {o[k]['cells_harmed']})" if k in o else "-" for k in ("full", "A", "B")) +
        f" | {'PASS' if f.get('PASS_strict_old') else 'FAIL'} ({f.get('cells_harmed_strict')}) | {f.get('vmaf_vs_R15')} | {f.get('informational_losses')} | {f.get('target_met')} |")
md = ["# Minimum criterion under the 0.5 VMAF tolerance (DECISIONS 2026-11-08 09:20), every scored variant", "",
      "PASS = gate_holds AND all 10 primary z >= 4 AND no primary cell harmed (vmaf_mean cells: significantly worse than -0.5; other cells: significantly worse than 0; Holm 10, one-sided 0.05).", "",
      "| variant | full 4000 | half A (i even) | half B (i odd) | old strict rule (full; cells) | vmaf vs R15 | informational losses | R19 target |", "|---|---|---|---|---|---|---|---|", *rows]
(H / "RESCORE_0p5.md").write_text("\n".join(md) + "\n")
(H / "RESCORE_0p5.json").write_text(json.dumps(out, indent=1) + "\n")
print("\n".join(md))
