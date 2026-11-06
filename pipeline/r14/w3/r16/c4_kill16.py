"""R16: C4's registered kill rule (LEDGER_C4 line 1, 11:58Z) applied to c15 (B_rfB4_m0.2) and c16 (B_rfB4_m0, ablation) on SEL, as C1_kill was
applied to c09/c10 (coordinator 17:48Z, DECISIONS A5).  fcabr variants (browser kit d8a4cde7) via runner16f.sh, members 0+2 under final and none_j0.
Parts: (i) starving-window stall MOOT (sim untrusted for stalls); (ii) pooled vmaf_mean vs c01 lower by > 0.1 -> kill (strict, LEDGER_C4 line 1); (iii) any of the other 9
primaries not Holm-rejected, or secondary_ok False -> kill.  Evaluator = final; 'none' reported alongside.
  python3 -I r16/c4_kill16.py [--b 10000]   -> r16/C4_KILL16.md / .json"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sel_report16 as SR  # noqa: E402

CELLS = ["c15_rfB4_m0.2", "c16_rfB4_m0"]


def main():
    B = sys.argv[sys.argv.index("--b") + 1] if "--b" in sys.argv else "10000"
    SR.BRANCHES[:] = [b.strip().removeprefix("origin/") for b in SR.git("branch", "-r").split() if "r16-w3-sel-" in b]
    out, names = {}, []
    for prof in ("final", "none"):
        comps = SR.comp_rows(prof)
        base = SR.ml_rows("c01_R15_n3cb3", prof)
        for cell in CELLS:
            ml = SR.ml_rows(cell, prof)
            name = f"r16_{prof}_{cell}"
            SR.write(name, ml, comps)
            out[name] = {"cell": cell, "profile": prof, "n": len(ml), "dvmaf_vs_c01": SR.pooled(ml, base, "vmaf_mean"),
                         "dyin_vs_c01": SR.pooled(ml, base, "yin_qoe"), "dreb_vs_c01": SR.pooled(ml, base, "rebuffer_ratio")}
            names.append(name)
    ps = [subprocess.Popen([sys.executable, "-I", str(SR.G / "score_gate14.py"), "--cand", n, "--standin", "--b", B, "--title", f"R16 C4 kill check ({n})"],
                           cwd=SR.G, stdout=open(SR.G / "results_standin" / f"{n}.log", "w"), stderr=subprocess.STDOUT) for n in names]
    for p in ps:
        assert p.wait() == 0, "score_gate14 failed"
    L = ["# R16 C4 kill check (LEDGER_C4 line 1 rule; DECISIONS A5). SEL 1200 imod K76, members 0+2, B " + B, "",
         "Part (i) starving-window stall: MOOT (the sim is not trusted for stalls, DECISIONS ff363cb6). Evaluator for (ii)/(iii): final.", "",
         "| cell | profile | dVMAF vs c01 | dYin vs c01 | dRebuf vs c01 | other 9 all Holm-rejected | secondary_ok | Thr-rebuffer z (descriptive) |",
         "|---|---|---|---|---|---|---|---|"]
    for n, r in out.items():
        g = json.loads((SR.G / "results_standin" / n / "gate.json").read_text())
        rej = {f"{t['comparator']}:{t['metric']}": bool(t["reject"]) for t in g["analysis"]["primary"]}
        r["other9_all_rejected"] = all(v for k, v in rej.items() if k != "dashjs_throughput:rebuffer_ratio")
        r["secondary_ok"] = bool(g["analysis"]["gate"]["secondary_ok"])
        r["z"] = g["primary_z"]
        r["violations"] = g["analysis"]["gate"]["violations"]
        L.append(f"| {r['cell']} | {r['profile']} | {r['dvmaf_vs_c01']:+.3f} | {r['dyin_vs_c01']:+.2f} | {r['dreb_vs_c01']:+.5f} | {r['other9_all_rejected']} | "
                 f"{r['secondary_ok']} | {r['z']['dashjs_throughput:rebuffer_ratio']:.2f} |")
    verdict = {}
    for c in CELLS:
        r = out[f"r16_final_{c}"]
        ii, iii = r["dvmaf_vs_c01"] < -0.1, not (r["other9_all_rejected"] and r["secondary_ok"])
        verdict[c] = {"i": "moot", "ii_vmaf_kill": ii, "iii_primaries_secondary_kill": iii, "killed": ii or iii,
                      "flag_within_rounding_of_-0.1": abs(r["dvmaf_vs_c01"] + 0.1) < 0.005}
    L += ["", "## Verdict (final)", ""] + [f"- {c}: {v}" for c, v in verdict.items()]
    L += ["", "secondary violations (final):"] + [f"- {r['cell']}: " + "; ".join(f"{v['where']}:{v['metric']} vs {v['comparator']} ({v['ml_advantage']:+.4g})" for v in r["violations"])
                                                   for r in out.values() if r["profile"] == "final" and r["violations"]]
    (SR.HERE / "C4_KILL16.md").write_text("\n".join(L) + "\n")
    (SR.HERE / "C4_KILL16.json").write_text(json.dumps({"results": out, "verdict": verdict, "B": B}, indent=1) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
