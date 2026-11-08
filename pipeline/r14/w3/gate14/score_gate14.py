"""R14 W3 dev-holdout gate look: SCORING side (prepared, not run).

  python3 -I score_gate14.py --cand NAME [--standin] [--b 10000] [--analysis-commit REF]

Reads results[_standin]/NAME/<arm>.jsonl.gz (run `run_gate14.py gzip` first; shard files are merged on the fly if gzip was not run).
analysis14.py is taken from git (`git show REF:pipeline/r14/w4/analysis14.py`, REF default origin/main; the real look passes the commit pinned in
the LEDGER freeze line) and its sha256 must equal HASHES14.json["analysis14.py"] at the same REF, else REFUSE. Test family = analysis14.default_tests()
(the 10 registered primaries; the 2 EXCLUDED_CELLS fugu:vmaf_mean and dashjs_bola:rebuffer_ratio are descriptive, outside Holm; B=10000, seed 14050), pooled over the 1500 windows; refuses on an incomplete window (no allow_incomplete).
Arm names -> analysis14's: released_robustmpc -> robustmpc, released_fugu -> fugu, ml -> ml (seed i%5 unit); released_bba / released_mpc are descriptive.

ALIGNED to analysis14 at main ffbcb895 (audit R3 A1/A3, coordinator 14:52Z): PASS iff analysis14.gate()["gate_holds"] = primary_all_rejected (all 10
Holm-rejected) AND secondary_ok (no comparator significantly better after Holm over the secondary / regime / tail family, excluded cells skipped).
The per-test z (= advantage / boot_sd, analysis14) is reported, with min z (the E1 operating-point statistic and the freeze bar z >= 4 / 2.5).
The earlier W3 secondary-LOSS rule (pooled two-sided 95% CI entirely < 0, startup excluded) is kept as an informational column only.
Writes results[_standin]/NAME/GATE.md and gate.json (stand-in output goes to results_standin and is for plumbing tests only).
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
ARM_MAP = {"ml": "ml", "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola",
           "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
DESCRIPTIVE = {"released_bba": "bba", "released_mpc": "mpc"}
ALL_ARMS = list(ARM_MAP) + list(DESCRIPTIVE)
SEC_EXCLUDED = ("startup_time_s",)


def git_show(ref: str, path: str) -> bytes:
    return subprocess.run(["git", "-C", str(REPO), "show", f"{ref}:{path}"], capture_output=True, check=True).stdout


def load_analysis(ref: str, out_dir: Path):
    subprocess.run(["git", "-C", str(REPO), "fetch", "origin", "main"], capture_output=True, timeout=120)
    src = git_show(ref, "pipeline/r14/w4/analysis14.py")
    want = json.loads(git_show(ref, "pipeline/r14/w4/HASHES14.json"))["analysis14.py"]
    got = hashlib.sha256(src).hexdigest()
    if got != want:
        raise SystemExit(f"REFUSING: analysis14.py at {ref} sha256 {got} != HASHES14.json {want}")
    p = out_dir / "analysis14_from_git.py"
    p.write_bytes(src)
    spec = importlib.util.spec_from_file_location("analysis14", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["analysis14"] = mod
    spec.loader.exec_module(mod)
    return mod, got


def read_rows(d: Path) -> dict[str, list[dict]]:
    out = {}
    for arm in ALL_ARMS:
        rows = {}
        g = d / f"{arm}.jsonl.gz"
        if g.exists():
            with gzip.open(g, "rt") as f:
                for l in f:
                    if l.strip():
                        r = json.loads(l); rows[r["i"]] = r
        for f in sorted((d / "rows").glob(f"{arm}.shard*.jsonl")):
            for l in f.read_text().splitlines():
                if l.strip():
                    r = json.loads(l); rows[r["i"]] = r
        out[arm] = [rows[i] for i in sorted(rows)]
    return out


def fnum(x) -> str:
    return "n/a" if x is None else f"{x:.4g}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cand", required=True)
    ap.add_argument("--standin", action="store_true")
    ap.add_argument("--b", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=14050)
    ap.add_argument("--analysis-commit", default="origin/main")
    ap.add_argument("--title", default=None, help="GATE.md title (default: 'R14 dev-holdout gate'; stand-in runs are labelled as plumbing tests unless a title is given)")
    ap.add_argument("--expect-n", type=int, default=None, help="expected windows (real look: 1500; default 1500 unless --standin)")
    a = ap.parse_args()
    d = HERE / ("results_standin" if a.standin else "results") / a.cand
    d.mkdir(parents=True, exist_ok=True)
    A, a_sha = load_analysis(a.analysis_commit, d)
    by_arm = read_rows(d)
    n_expect = a.expect_n if a.expect_n is not None else (None if a.standin else 1500)
    n_ml = len(by_arm["ml"])
    if n_expect is not None and (any(len(by_arm[x]) != n_expect for x in ARM_MAP) or any(len(by_arm[x]) not in (0, n_expect) for x in DESCRIPTIVE)):
        # gating arms must be complete; the descriptive arms (released_bba / released_mpc) may be absent (R15 CONF registers 5 arms, LEDGER R15 CONF look)
        raise SystemExit(f"REFUSING: rows per arm {({x: len(by_arm[x]) for x in ALL_ARMS})} != {n_expect}")
    rows, desc_rows = [], []
    for arm in ALL_ARMS:
        for r in by_arm[arm]:
            o = {"i": r["i"], "name": r["name"], "arm": ARM_MAP.get(arm) or DESCRIPTIVE[arm], "score": r["m"],
                 "stratum": "slow" if r["slow"] else "normal"}
            (rows if arm in ARM_MAP else desc_rows).append(o)
    tests = A.default_tests()
    res = A.analyse(rows, seed=a.seed, b=a.b, tests=tests)          # no allow_incomplete: refuses on a missing arm/metric
    prim_ok = all(t["reject"] for t in res["primary"])
    # secondary rule (startup excluded)
    sec = res["secondary"]["metrics"]
    losses, cells = [], 0
    for m in A.SECONDARY:
        if m in SEC_EXCLUDED or sec[m].get("missing"):
            continue
        for c, adv in sec[m]["ml_advantage"].items():
            if adv is None:
                continue
            cells += 1
            if adv["ci95"][1] < 0:
                losses.append({"metric": m, "comparator": c, "ml_advantage": adv["mean"], "ci95": adv["ci95"]})
    G = res["gate"]
    assert "gate_holds" in G, "analysis14 at this ref predates audit R3 A1 (no gate_holds); use main >= ffbcb895"
    passed = bool(G["gate_holds"])
    zs = {f'{t["comparator"]}:{t["metric"]}': t["z"] for t in res["primary"]}
    zmin = min(zs.values())
    # descriptive arms: ML advantage vs bba / mpc on the primaries (same cluster bootstrap)
    desc = {}
    if desc_rows:
        ws = A.windows(rows + desc_rows, "imod")
        ws = [w for w in ws if all(x in w["arms"] for x in ("ml", "bba", "mpc"))]
        boot = A.Boot([w["recording"] for w in ws], a.b, a.seed)
        for c in ("bba", "mpc"):
            desc[c] = {}
            for m in A.PRIMARY:
                col = lambda arm: A.column(ws, arm, m)
                dv = A.advantage(col("ml"), col(c), m)
                bm = boot.means_many([dv])[0]
                desc[c][m] = {"n": len(ws), "ml_mean": float(col("ml").mean()), "comp_mean": float(col(c).mean()),
                              "advantage": float(dv.mean()), "ci95": A._ci(bm)}
    out = {"cand": a.cand, "standin": a.standin, "decision": "PASS" if passed else "FAIL", "gate_holds": G["gate_holds"],
           "primary_all_rejected": G["primary_all_rejected"], "secondary_ok": G["secondary_ok"], "primary_z": zs, "primary_min_z": zmin,
           "excluded_cells_descriptive": res.get("excluded_cells"), "w3_rule_primary_all_rejected": prim_ok,
           "primary_passed": res["passed"], "primary_of": res["of"], "w3_secondary_losses_informational": losses, "secondary_cells_checked": cells,
           "secondary_rule": "no comparator significantly better (two-sided 95% clustered CI of ML advantage entirely < 0) on any pooled "
                             "secondary metric; startup_time_s excluded",
           "analysis14_sha256": a_sha, "analysis14_ref": a.analysis_commit, "seed": a.seed, "B": a.b, "n_windows": res["n_windows"],
           "n_recordings": res["n_recordings"], "rows_per_arm": {x: len(by_arm[x]) for x in ALL_ARMS},
           "analysis14_gate_crosscheck": {"pass": res["gate"]["pass"], "n_violations": res["gate"]["n_violations"],
                                          "family_size": res["gate"]["family_size"], "violations": res["gate"]["violations"]},
           "descriptive_bba_mpc": desc, "analysis": res}
    secs = {x: (sum(r.get("secs", 0) for r in by_arm[x]) / max(1, len(by_arm[x]))) for x in ALL_ARMS}
    out["mean_secs_per_window_per_arm"] = secs
    (d / "gate.json").write_text(json.dumps(out, indent=1))
    L = [(f"# {a.title}: {out['decision']}" if a.title else f"# R14 dev-holdout gate: {out['decision']}" + ("  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)" if a.standin else "")), "",
         f"Candidate {a.cand}. {res['n_windows']} windows, {res['n_recordings']} recordings, B={a.b}, seed {a.seed}. "
         f"analysis14 {a_sha[:16]} from git {a.analysis_commit} (matches HASHES14.json). Primary: {res['passed']} of {res['of']} Holm-rejected "
         f"({'all' if prim_ok else 'NOT all'}); min z {zmin:.2f}. analysis14 gate: primary_all_rejected {G['primary_all_rejected']}, "
         f"secondary_ok {G['secondary_ok']} ({G['n_violations']} violations of {G['family_size']} cells) -> gate_holds {G['gate_holds']}.", "",
         "PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).", "", "## Primary z (advantage / boot_sd)", "",
         "| test | advantage | z | Holm reject |", "|---|---|---|---|"]
    L += [f"| {t['comparator']}:{t['metric']} | {fnum(t['advantage'])} | {t['z']:.2f} | {t['reject']} |" for t in res["primary"]]
    L += [f"| ({t['comparator']}:{t['metric']}, descriptive) | {fnum(t['advantage'])} | {t['z']:.2f} | - |" for t in (res.get("excluded_cells") or {}).get("tests", [])]
    L += ["", "## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)", ""]
    L += [f"- {x['metric']} vs {x['comparator']}: ML advantage {fnum(x['ml_advantage'])}, 95% CI [{fnum(x['ci95'][0])}, {fnum(x['ci95'][1])}]" for x in losses] or ["none"]
    L += [""]
    L += ["## Descriptive: ML vs released_bba / released_mpc (not gating)", "", "| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |", "|---|---|---|---|---|---|"]
    for c, e in desc.items():
        for m, v in e.items():
            L.append(f"| {c} | {m} | {fnum(v['ml_mean'])} | {fnum(v['comp_mean'])} | {fnum(v['advantage'])} | [{fnum(v['ci95'][0])}, {fnum(v['ci95'][1])}] |")
    L += ["", "## Mean sim seconds per window per arm", "", "| " + " | ".join(ALL_ARMS) + " |", "|" + "---|" * len(ALL_ARMS),
          "| " + " | ".join(f"{secs[x]:.2f}" for x in ALL_ARMS) + " |", "", "---", "", "# analysis14 report (pooled; strata, secondary, tails, regimes inside)", "", A.markdown(res)]
    (d / "GATE.md").write_text("\n".join(L))
    print(out["decision"], res["passed"], "of", res["of"], f"| min z {zmin:.2f} | secondary_ok", G["secondary_ok"], "| wrote", d / "GATE.md")


if __name__ == "__main__":
    main()
