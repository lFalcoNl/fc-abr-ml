"""R15 SEL Stage 2 gate (LEDGER 'R15 SEL Stage 2', commit 3bc60a03): standin assembly as e1_gate.sh, score_gate14 (main's analysis14, B 10000) per cell,
selection = gate_holds first, then max of min raw z over the 10 registered tests.  Bytes (total, redownload) of the ML vs BOLA reported (pooled 50/50).
  python3 -I s2_gate.py NAME=ROWS_GLOB [NAME=ROWS_GLOB ...] [--b 10000] [--out results_standin/S2_GATE.md]
  ROWS_GLOB relative to cand15/, e.g. s2_f100='runs/m/sel_s2_f100k76/*_swk5.59.s*of4.jsonl'"""
import glob
import gzip
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C = HERE.parent / "cand15"
COMP = {"dashjs_throughput": "runs/sel_v2k76imod/dashjs_throughput.s*", "dashjs_bola": "runs/sel_v2k76imod/dashjs_bola.s*",
        "released_robustmpc": "runs/sel_v2k76imod/released_robustmpc.s*", "released_fugu": "runs/sel_v2_x1ck76/released_fugu.s*"}


def load(pat):
    """rows by window; held-out rows (with 'seed') are averaged per window over their instances (merge_seeds.mean_dict, as merge_seeds --heldout)."""
    rows, multi = {}, {}
    for f in sorted(glob.glob(str(C / pat))):
        if f.endswith(".manifest.json"):
            continue
        for line in open(f):
            r = json.loads(line)
            if "seed" in r:
                multi.setdefault(r["i"], []).append(r)
            else:
                rows[r["i"]] = r
    if multi:
        sys.path.insert(0, str(C))
        import merge_seeds as MS
        for i, rs in multi.items():
            assert len(rs) == 4 and sorted(x["seed"] for x in rs) == sorted(s for s in range(5) if s != i % 5), (i, [x["seed"] for x in rs])
            r0 = rs[0]
            rows[i] = {"i": i, "name": r0["name"], "stratum": r0["stratum"], "key": r0["key"], "v": 2, "metrics": r0.get("metrics"), "m_mode": r0.get("m_mode"),
                       "m": MS.mean_dict([x["m"] for x in rs]), "st": MS.mean_dict([x["st"] for x in rs]), "heldout_seeds": sorted(x["seed"] for x in rs)}
    return rows


def assemble(name, pat):
    d = HERE / "results_standin" / name
    d.mkdir(parents=True, exist_ok=True)
    out = {}
    for a, p in [("ml", pat)] + list(COMP.items()):
        rows = load(p)
        assert len(rows) == 1200, (name, a, len(rows))
        assert not any(r["m"].get("unscored") for r in rows.values()), (a, "unscored rows")
        assert all("ssim_db_switch_part" in r["m"] for r in rows.values()), (a, "rows without the switch/rungmix split")
        with gzip.open(d / f"{a}.jsonl.gz", "wt") as g:
            for i in sorted(rows):
                r = rows[i]
                r["slow"] = r["stratum"] == "slow"
                g.write(json.dumps(r) + "\n")
        out[a] = rows
    return out


def pooled_delta(ml, ref, key):
    ids = sorted(ml)
    slow = np.array([ml[i]["stratum"] == "slow" for i in ids])
    x = np.array([ml[i]["m"][key] - ref[i]["m"][key] for i in ids], float)
    return 0.5 * x[slow].mean() + 0.5 * x[~slow].mean()


def main():
    args = [a for a in sys.argv[1:] if "=" in a and not a.startswith("--") and not a.startswith("origin/")]
    B = sys.argv[sys.argv.index("--b") + 1] if "--b" in sys.argv else "10000"
    REF = sys.argv[sys.argv.index("--analysis-commit") + 1] if "--analysis-commit" in sys.argv else "origin/main"   # pin main's analysis14 (sha checked by score_gate14)
    outp = HERE / (sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "results_standin/S2_GATE.md")
    cells, procs, extra = [], [], {}
    for a in args:
        name, pat = a.split("=", 1)
        rows = assemble(name, pat)
        extra[name] = {(c, k): pooled_delta(rows["ml"], rows[c], k) for c in COMP for k in ("total_bytes", "redownload_bytes")}
        cells.append(name)
        log = open(HERE / "results_standin" / f"{name}.log", "w")
        procs.append(subprocess.Popen([sys.executable, "-I", str(HERE / "score_gate14.py"), "--cand", name, "--standin", "--b", B, "--analysis-commit", REF, "--title", f"R15 SEL development gate ({name}; SEL rows, results_standin dir)"], cwd=HERE, stdout=log, stderr=log))
    for p in procs:
        assert p.wait() == 0, "score_gate14 failed (see results_standin/<cell>.log)"
    rows = []
    for name in cells:
        g = json.loads((HERE / "results_standin" / name / "gate.json").read_text())
        G = g["analysis"]["gate"]
        z = g["primary_z"]
        thr = [t for t in g["analysis"]["primary"] if t["comparator"] == "dashjs_throughput" and t["metric"] == "rebuffer_ratio"][0]
        rows.append({"thr_reb": (thr["advantage"], thr["ci95"], thr["z"]), "cell": name, "gate_holds": G["gate_holds"], "prim": G["primary_all_rejected"], "sec": G["secondary_ok"], "zmin": g["primary_min_z"],
                     "zmin_at": min(z, key=z.get), "z": z, "viol": [f"{v['where']}:{v['metric']} vs {v['comparator']} ({v['ml_advantage']:+.4g})" for v in G["violations"]]})
    win = [r for r in rows if r["gate_holds"]]
    win = max(win, key=lambda r: r["zmin"]) if win else None
    L = [f"# R15 SEL Stage 2 gate (SEL 1200 imod, K76, mode-c Fugu; analysis14 origin/main, B {B})", "",
         "| cell | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | Thr rebuffer advantage [95% CI] (z) | blocking |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        a_, ci, zt = r["thr_reb"]
        L.append(f"| {r['cell']} | {r['gate_holds']} | {r['prim']} | {r['sec']} | {r['zmin']:.2f} | {r['zmin_at']} | {a_:+.5f} [{ci[0]:+.5f}, {ci[1]:+.5f}] ({zt:.2f}) | "
                 f"{'; '.join(r['viol']) or '-'} |")
    L += ["", "ML minus comparator, pooled 50/50, MB per session (+ = ML downloads more):", "", "| cell | " + " | ".join(f"{c} total | {c} redownload" for c in COMP) + " |",
          "|---|" + "---|" * (2 * len(COMP))]
    for r in rows:
        e = extra[r["cell"]]
        L.append(f"| {r['cell']} | " + " | ".join(f"{e[(c, 'total_bytes')] / 1e6:+.2f} | {e[(c, 'redownload_bytes')] / 1e6:+.2f}" for c in COMP) + " |")
    order = list(rows[0]["z"])
    L += ["", "| cell | " + " | ".join(order) + " |", "|---|" + "---|" * len(order)]
    for r in rows:
        L.append(f"| {r['cell']} | " + " | ".join(f"{r['z'][k]:.2f}" for k in order) + " |")
    L += ["", f"STAGE 2 SELECTION: {win['cell'] + ' (min raw z %.2f)' % win['zmin'] if win else 'NONE holds the gate'}"]
    outp.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
