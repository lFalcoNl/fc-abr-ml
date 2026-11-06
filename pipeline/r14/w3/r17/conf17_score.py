"""R17 §5 simulator CONF scoring (R17_PREREG G8, G13).  SEALED: refuses unless --unblocked (given only after the coordinator reports that BOTH
the browser confirmation and the sim CONF runs are complete and unblocks the verdict).
Rows: winner = runs/m/r17conf_<cell>_{final_j0,final_j2,none_j0} (branches r17-w3-conf-<cell>-<p>); comparators = local
runs/m/r17conf_comps_<p>.  Evaluator 'final' = members 0 and 2 averaged per window (merge_seeds.mean_dict, ML and each comparator);
'none' (none_j0) descriptive.  gate14/score_gate14.py --standin --expect-n N, B 10000, analysis14 from origin/main asserted sha256 19fbb188...;
Holm over the 10 primaries.  PASS (sim) = gate_holds AND secondary_ok under final.
  python3 -I r17/conf17_score.py CELL --unblocked [--b 10000]     -> r17/CONF17_SIM.md / .json"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "r16"))
import sel_report16 as SR  # noqa: E402

A14 = "19fbb1887094aec97f8317747ae72c9750a47d469c4044195d8ee4e5d10dd240"


def from_branch(cell, sub):
    rel = f"pipeline/r14/w3/cand15/runs/m/r17conf_{cell}_{sub}"
    b = f"origin/r17-w3-conf-{cell}-{sub}"
    rows = {}
    for f in [f for f in SR.git("ls-tree", "-r", "--name-only", b, rel).split() if f.endswith(".jsonl")]:
        for line in SR.git("show", f"{b}:{f}").splitlines():
            r = json.loads(line)
            rows[r["i"]] = r
    assert rows, rel
    return rows


def write(name, ml, comps, n):
    import gzip
    d = SR.G / "results_standin" / name
    d.mkdir(parents=True, exist_ok=True)
    for a, rows in [("ml", ml)] + list(comps.items()):
        assert len(rows) == n, (name, a, len(rows))
        with gzip.open(d / f"{a}.jsonl.gz", "wt") as g:
            for i in sorted(rows):
                r = dict(rows[i])
                r["slow"] = r["stratum"] == "slow"
                g.write(json.dumps(r) + "\n")


def main():
    if "--unblocked" not in sys.argv:
        raise SystemExit("conf17_score: SEALED (G13): needs --unblocked from the coordinator")
    B = sys.argv[sys.argv.index("--b") + 1] if "--b" in sys.argv else "10000"
    cell = sys.argv[1]
    lst = json.loads((SR.W3 / "cand15" / "lists" / "conf17.json").read_text())["windows"]
    n, ids = len(lst), {w["i"] for w in lst}
    SR.git("fetch", "-q", "origin")
    out = {}
    for prof, subs in (("final", ("final_j0", "final_j2")), ("none", ("none_j0",))):
        ml = SR.mean_rows([from_branch(cell, s) for s in subs])
        comps = {a: SR.mean_rows([SR.local(f"runs/m/r17conf_comps_{s}/{a}.s*") for s in subs]) for a in SR.COMPS}
        assert set(ml) == ids and all(set(c) == ids for c in comps.values()), "rows do not cover conf17 exactly"
        name = f"r17conf_{prof}_{cell}"
        write(name, ml, comps, n)
        p = subprocess.run([sys.executable, "-I", str(SR.G / "score_gate14.py"), "--cand", name, "--standin", "--b", B, "--expect-n", str(n),
                            "--analysis-commit", "origin/main", "--title", f"R17 §5 simulator CONF ({prof}, {cell})"], cwd=SR.G,
                           stdout=open(SR.G / "results_standin" / f"{name}.log", "w"), stderr=subprocess.STDOUT)
        assert p.returncode == 0, "score_gate14 failed"
        g = json.loads((SR.G / "results_standin" / name / "gate.json").read_text())
        assert g["analysis14_sha256"] == A14
        prim = g["analysis"]["primary"]
        assert len(prim) == 10
        out[prof] = {"n": n, "z": g["primary_z"], "rejected": {f"{t['comparator']}:{t['metric']}": bool(t["reject"]) for t in prim},
                     "gate_holds": bool(g["analysis"]["gate"]["gate_holds"]), "secondary_ok": bool(g["analysis"]["gate"]["secondary_ok"]),
                     "violations": g["analysis"]["gate"]["violations"]}
    f = out["final"]
    verdict = {"sim_conf_pass": f["gate_holds"] and f["secondary_ok"], "evaluator": "final (members 0+2)", "none": "descriptive"}
    L = [f"# R17 §5 simulator CONF ({cell}) on conf17 = Tier S U Tier G (n {n}), B {B}, analysis14 {A14[:8]}, Holm over 10", ""]
    for prof, r in out.items():
        L += [f"## {prof}" + (" (evaluator)" if prof == "final" else " (descriptive)"), "", f"gate_holds {r['gate_holds']}, secondary_ok {r['secondary_ok']}", ""]
        L += [f"- {k}: z {r['z'][k]:.2f}, Holm-rejected {r['rejected'][k]}" for k in r["z"]] + [""]
    L += ["## Verdict", "", f"- {verdict}"]
    (HERE / "CONF17_SIM.md").write_text("\n".join(L) + "\n")
    (HERE / "CONF17_SIM.json").write_text(json.dumps({"cell": cell, "results": out, "verdict": verdict, "B": B, "analysis14_sha256": A14}, indent=1) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
