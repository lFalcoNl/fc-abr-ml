"""R18 do-no-harm screen, SIM GATE (DECISIONS 2026-11-06 21:47Z entry, identities 22:00Z). Scores candidates r18F1 (B) and r18A (A) on SEL 1200
against R15 (c01_R15_n3cb3) exactly like r16/c4_kill16.py (score_gate14 --standin, analysis14 19fbb188, B 10000, seed 14050 = score_gate14 default).
Evaluator = final (members 0+2 averaged recursively); plain 'none' (member j0 vs c01's local plain rows) reported alongside, descriptive.
PASS (final) iff: pooled dVMAF(cand - R15) >= -0.05 AND every one of the 10 primary z >= R15's z - 0.5 (R15 scored by the same call) AND
slow-window rebuffer difference (mean over slow windows, cand - R15) <= 0.
  python3 -I pipeline/r14/w3/r18s/simgate18.py [--cells r18F1,r18A] [--b 10000]   -> r18s/SIMGATE18.md/.json"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "r16"))
import sel_report16 as SR  # noqa: E402

BASE = "c01_R15_n3cb3"


def slow_diff(ml, ref, key):
    ids = [i for i in sorted(ml) if ml[i]["stratum"] == "slow"]
    return float(np.mean([ml[i]["m"][key] - ref[i]["m"][key] for i in ids]))


def main():
    B = sys.argv[sys.argv.index("--b") + 1] if "--b" in sys.argv else "10000"
    cells = (sys.argv[sys.argv.index("--cells") + 1] if "--cells" in sys.argv else "r18F1,r18A").split(",")
    SR.BRANCHES[:] = [b.strip().removeprefix("origin/") for b in SR.git("branch", "-r").split() if "r16-w3-sel-" in b]
    jobs, out = [], {}
    for prof in ("final", "none"):
        comps = SR.comp_rows(prof)
        base = SR.ml_rows(BASE, prof)
        nb = f"r18s_{prof}_{BASE}"; SR.write(nb, base, comps); jobs.append(nb)
        for cell in cells:
            ml = SR.mean_rows([SR.from_branch(cell, s) for s in ("final_j0", "final_j2")]) if prof == "final" else SR.from_branch(cell, "none_j0")
            assert sorted(ml) == sorted(base), (cell, prof, len(ml))
            name = f"r18s_{prof}_{cell}"; SR.write(name, ml, comps); jobs.append(name)
            out[name] = {"cell": cell, "profile": prof, "n": len(ml), "dvmaf": SR.pooled(ml, base, "vmaf_mean"), "dyin": SR.pooled(ml, base, "yin_qoe"),
                         "dreb_pooled": SR.pooled(ml, base, "rebuffer_ratio"), "dreb_slow": slow_diff(ml, base, "rebuffer_ratio")}
    ps = [subprocess.Popen([sys.executable, "-I", str(SR.G / "score_gate14.py"), "--cand", n, "--standin", "--b", B, "--title", f"R18 sim gate ({n})"],
                           cwd=SR.G, stdout=open(SR.G / "results_standin" / f"{n}.log", "w"), stderr=subprocess.STDOUT) for n in jobs]
    for p in ps:
        assert p.wait() == 0, "score_gate14 failed"
    z = {n: json.loads((SR.G / "results_standin" / n / "gate.json").read_text())["primary_z"] for n in jobs}
    L = ["# R18 do-no-harm SIM GATE (DECISIONS 21:47Z / 22:00Z). SEL 1200, members 0+2 (final), B " + B, "",
         "| cell | profile | dVMAF | dYin | dRebuf pooled | dRebuf slow | min(z - z_R15) | gate_holds |", "|---|---|---|---|---|---|---|---|"]
    verdict = {}
    for n, r in out.items():
        g = json.loads((SR.G / "results_standin" / n / "gate.json").read_text())
        zb = z[f"r18s_{r['profile']}_{BASE}"]
        r["z"], r["z_R15"] = z[n], zb
        r["min_dz"] = min(z[n][k] - zb[k] for k in zb)
        r["gate_holds"] = bool(g.get("gate_holds", g["analysis"]["gate"].get("gate_holds", False)))
        L.append(f"| {r['cell']} | {r['profile']} | {r['dvmaf']:+.3f} | {r['dyin']:+.2f} | {r['dreb_pooled']:+.5f} | {r['dreb_slow']:+.5f} | {r['min_dz']:+.2f} | {r['gate_holds']} |")
        if r["profile"] == "final":
            verdict[r["cell"]] = {"vmaf_ok": r["dvmaf"] >= -0.05, "z_ok": r["min_dz"] >= -0.5, "slow_reb_ok": r["dreb_slow"] <= 0}
            verdict[r["cell"]]["PASS"] = all(verdict[r["cell"]].values())
    L += ["", "## Verdict (final evaluator; registered rule)", ""] + [f"- {c}: {v}" for c, v in verdict.items()]
    L += ["", "Per-primary z (final): candidate vs R15:"] + [f"- {r['cell']}: " + ", ".join(f"{k} {r['z'][k]:.2f}/{r['z_R15'][k]:.2f}" for k in r["z_R15"]) for r in out.values() if r["profile"] == "final"]
    (HERE / "SIMGATE18.md").write_text("\n".join(L) + "\n")
    (HERE / "SIMGATE18.json").write_text(json.dumps({"results": out, "verdict": verdict, "B": B, "cells": cells}, indent=1, default=float) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
