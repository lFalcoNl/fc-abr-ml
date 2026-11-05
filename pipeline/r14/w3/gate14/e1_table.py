"""E1 gate table from results_standin/f100_*/gate.json (score_gate14 aligned to analysis14 main incl. EXCLUDED_SECONDARY).
Selection (coordinator 14:54Z/15:22Z): eligible cells with gate_holds on SEL; among them max of min raw z over the 10 registered tests.  hys5 = reported only.
-> results_standin/E1_GATE_f100.md (+ prints it)."""
import glob
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = []
for f in sorted(glob.glob(str(HERE / "results_standin" / "f100_*" / "gate.json"))):
    g = json.loads(Path(f).read_text())
    G = g["analysis"]["gate"]
    name = Path(f).parent.name
    z = g["primary_z"]
    zmin_k = min(z, key=z.get)
    viol = [f"{v['where']}:{v['metric']} vs {v['comparator']} ({v['ml_advantage']:+.4g})" for v in G["violations"]]
    rows.append({"cell": name, "eligible": not name.endswith("_hys5"), "gate_holds": G["gate_holds"], "prim": G["primary_all_rejected"],
                 "sec": G["secondary_ok"], "zmin": g["primary_min_z"], "zmin_at": zmin_k, "viol": viol, "z": z,
                 "ex": {f"{t['comparator']}:{t['metric']}": t["z"] for t in (g.get("excluded_cells_descriptive") or {}).get("tests", [])}})
win = [r for r in rows if r["eligible"] and r["gate_holds"]]
win = max(win, key=lambda r: r["zmin"]) if win else None
L = ["# E1 gate table: f100, SEL 1200 imod, K76, mode-c Fugu (analysis14 origin/main, B 10000)", "",
     "| cell | eligible | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | blocking cells |", "|---|---|---|---|---|---|---|---|"]
for r in sorted(rows, key=lambda r: -r["zmin"]):
    L.append(f"| {r['cell']} | {'yes' if r['eligible'] else 'reported only'} | {r['gate_holds']} | {r['prim']} | {r['sec']} | {r['zmin']:.2f} | {r['zmin_at']} | "
             f"{'; '.join(r['viol']) or '-'} |")
order = list(rows[0]["z"]) if rows else []
L += ["", "## All 10 raw z (+ the 2 excluded cells, descriptive)", "", "| cell | " + " | ".join(order) + " | " + " | ".join(rows[0]["ex"]) + " |",
      "|---|" + "---|" * (len(order) + len(rows[0]["ex"]))] if rows else []
for r in rows:
    L.append(f"| {r['cell']} | " + " | ".join(f"{r['z'][k]:.2f}" for k in order) + " | " + " | ".join(f"({v:.2f})" for v in r["ex"].values()) + " |")
L += ["", f"E1 SELECTION: {win['cell'] + ' (min raw z %.2f)' % win['zmin'] if win else 'NONE holds the gate -> R14 stops before CONF'}"]
(HERE / "results_standin" / "E1_GATE_f100.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
