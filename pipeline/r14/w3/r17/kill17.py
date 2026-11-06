"""R17 §3 simulator kill check (pipeline/r17/R17_PREREG.md main 9d5265d0, §3 + G6), as C1_kill / C4_KILL16 (r16/c4_kill16.py).
F1/F2 (W6's buffer-floor variants, claude/r17-variants) run on SEL 1200 imod K76 via r16/runner16f.sh CELL NAME FCABR_COMMIT
"final_j0 final_j2 none_j0" -> rows on branches r16-w3-sel-<cell>-<profile>.  Evaluator = final (members 0+2, ML and each comparator averaged
per window, merge_seeds.mean_dict); none_j0 reported alongside (descriptive).  Reference c01 = R15 (committed SEL rows).
Scorer: gate14/score_gate14.py (analysis14 from origin/main, sha256 checked against HASHES14; asserted == 19fbb188...), B 10000.
KILLED if (ii) pooled 50/50 slow/normal vmaf_mean vs c01 < -0.1 (strict), or (iii) any of the other 9 primaries (all but Thr rebuffer) not
Holm-rejected, or secondary_ok False.  The sim stall change is reported, never used.
  python3 -I r17/kill17.py CELL [CELL ...] [--b 10000]     -> r17/KILL17.md / .json"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "r16"))
import sel_report16 as SR  # noqa: E402

A14 = "19fbb1887094aec97f8317747ae72c9750a47d469c4044195d8ee4e5d10dd240"


def ml_rows(cell, prof):
    if prof == "final":
        return SR.mean_rows([SR.from_branch(cell, s) for s in ("final_j0", "final_j2")])
    return SR.from_branch(cell, "none_j0")


def main():
    B = sys.argv[sys.argv.index("--b") + 1] if "--b" in sys.argv else "10000"
    cells = [a for a in sys.argv[1:] if not a.startswith("--") and a != B]
    assert cells, "usage: kill17.py CELL [CELL ...]"
    SR.git("fetch", "-q", "origin")
    SR.BRANCHES[:] = [b.strip().removeprefix("origin/") for b in SR.git("branch", "-r").split() if "r16-w3-sel-" in b]
    out, names = {}, []
    for prof in ("final", "none"):
        comps = SR.comp_rows(prof)
        base = SR.ml_rows("c01_R15_n3cb3", prof)
        for cell in cells:
            ml = ml_rows(cell, prof)
            name = f"r17_{prof}_{cell}"
            SR.write(name, ml, comps)
            out[name] = {"cell": cell, "profile": prof, "n": len(ml), "dvmaf_vs_c01": SR.pooled(ml, base, "vmaf_mean"),
                         "dyin_vs_c01": SR.pooled(ml, base, "yin_qoe"), "dreb_vs_c01": SR.pooled(ml, base, "rebuffer_ratio")}
            names.append(name)
    ps = [subprocess.Popen([sys.executable, "-I", str(SR.G / "score_gate14.py"), "--cand", n, "--standin", "--b", B, "--analysis-commit", "origin/main",
                            "--title", f"R17 §3 kill check ({n})"], cwd=SR.G, stdout=open(SR.G / "results_standin" / f"{n}.log", "w"), stderr=subprocess.STDOUT)
          for n in names]
    for p in ps:
        assert p.wait() == 0, "score_gate14 failed"
    L = [f"# R17 §3 simulator kill check (R17_PREREG §3/G6). SEL 1200 imod K76, members 0+2, B {B}, analysis14 {A14[:8]}", "",
         "Evaluator: final. none = descriptive. Sim stall change reported, never used (sim untrusted for stalls).", "",
         "| cell | profile | dVMAF vs c01 | dYin vs c01 | dRebuf vs c01 (not used) | other 9 all Holm-rejected | secondary_ok | Thr-rebuffer z (descriptive) |",
         "|---|---|---|---|---|---|---|---|"]
    for n, r in out.items():
        g = json.loads((SR.G / "results_standin" / n / "gate.json").read_text())
        assert g["analysis14_sha256"] == A14, (n, g["analysis14_sha256"])
        rej = {f"{t['comparator']}:{t['metric']}": bool(t["reject"]) for t in g["analysis"]["primary"]}
        assert len(rej) == 10
        r["other9_all_rejected"] = all(v for k, v in rej.items() if k != "dashjs_throughput:rebuffer_ratio")
        r["not_rejected"] = [k for k, v in rej.items() if not v and k != "dashjs_throughput:rebuffer_ratio"]
        r["secondary_ok"] = bool(g["analysis"]["gate"]["secondary_ok"])
        r["z"] = g["primary_z"]
        r["violations"] = g["analysis"]["gate"]["violations"]
        L.append(f"| {r['cell']} | {r['profile']} | {r['dvmaf_vs_c01']:+.3f} | {r['dyin_vs_c01']:+.2f} | {r['dreb_vs_c01']:+.5f} | {r['other9_all_rejected']} | "
                 f"{r['secondary_ok']} | {r['z']['dashjs_throughput:rebuffer_ratio']:.2f} |")
    verdict = {}
    for c in cells:
        r = out[f"r17_final_{c}"]
        ii, iii = r["dvmaf_vs_c01"] < -0.1, not (r["other9_all_rejected"] and r["secondary_ok"])
        verdict[c] = {"ii_vmaf_kill": ii, "iii_primaries_secondary_kill": iii, "killed": ii or iii, "not_rejected": r["not_rejected"],
                      "flag_within_rounding_of_-0.1": abs(r["dvmaf_vs_c01"] + 0.1) < 0.005}
    L += ["", "## Verdict (final)", ""] + [f"- {c}: {'KILLED' if v['killed'] else 'NOT KILLED'} {v}" for c, v in verdict.items()]
    L += ["", "secondary violations (final):"] + [f"- {r['cell']}: " + "; ".join(f"{v['where']}:{v['metric']} vs {v['comparator']} ({v['ml_advantage']:+.4g})" for v in r["violations"])
                                                   for r in out.values() if r["profile"] == "final" and r["violations"]]
    (HERE / "KILL17.md").write_text("\n".join(L) + "\n")
    (HERE / "KILL17.json").write_text(json.dumps({"results": out, "verdict": verdict, "B": B, "analysis14_sha256": A14}, indent=1) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
