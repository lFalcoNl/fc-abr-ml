"""R14 W3 dev-holdout gate look: SCORING side (prepared, not run).

  python3 -I score_gate14.py --cand NAME [--standin] [--b 10000] [--analysis-commit REF]

Reads results[_standin]/NAME/<arm>.jsonl.gz (run `run_gate14.py gzip` first; shard files are merged on the fly if gzip was not run).
analysis14.py is taken from git (`git show REF:pipeline/r14/w4/analysis14.py`, REF default origin/main; the real look passes the commit pinned in
the LEDGER freeze line) and its sha256 must equal HASHES14.json["analysis14.py"] at the same REF, else REFUSE. Test family = analysis14.default_tests()
(12 primaries, Holm, B=10000, seed 14050), pooled over the 1500 windows; refuses on an incomplete window (no allow_incomplete).
Arm names -> analysis14's: released_robustmpc -> robustmpc, released_fugu -> fugu, ml -> ml (seed i%5 unit); released_bba / released_mpc are descriptive.

PASS iff all 12 primaries are Holm-rejected AND no secondary LOSS. Secondary LOSS (the W3 gate rule): a comparator significantly better than the ML
on a pooled secondary metric (analysis14.SECONDARY, startup_time_s excluded): the two-sided 95% cluster-bootstrap CI of the ML advantage
(positive = ML better) lies entirely below 0. analysis14's own gate() (Holm over the whole secondary/regime/tail family, startup tails included)
is reported next to it as an informational cross-check; it does not decide PASS here.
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
    ap.add_argument("--expect-n", type=int, default=None, help="expected windows (real look: 1500; default 1500 unless --standin)")
    a = ap.parse_args()
    d = HERE / ("results_standin" if a.standin else "results") / a.cand
    d.mkdir(parents=True, exist_ok=True)
    A, a_sha = load_analysis(a.analysis_commit, d)
    by_arm = read_rows(d)
    n_expect = a.expect_n if a.expect_n is not None else (None if a.standin else 1500)
    n_ml = len(by_arm["ml"])
    if n_expect is not None and any(len(by_arm[x]) != n_expect for x in ALL_ARMS):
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
    passed = bool(prim_ok and not losses)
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
    out = {"cand": a.cand, "standin": a.standin, "decision": "PASS" if passed else "FAIL", "primary_all_rejected": prim_ok,
           "primary_passed": res["passed"], "primary_of": res["of"], "secondary_losses": losses, "secondary_cells_checked": cells,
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
    L = [f"# R14 dev-holdout gate: {out['decision']}" + ("  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)" if a.standin else ""), "",
         f"Candidate {a.cand}. {res['n_windows']} windows, {res['n_recordings']} recordings, B={a.b}, seed {a.seed}. "
         f"analysis14 {a_sha[:16]} from git {a.analysis_commit} (matches HASHES14.json). Primary: {res['passed']} of {res['of']} Holm-rejected "
         f"({'all' if prim_ok else 'NOT all'}). Secondary losses: {len(losses)} of {cells} cells checked (startup excluded).", "",
         "PASS iff all 12 primaries pass AND no secondary LOSS.", "", "## Secondary LOSS cells", ""]
    L += [f"- {x['metric']} vs {x['comparator']}: ML advantage {fnum(x['ml_advantage'])}, 95% CI [{fnum(x['ci95'][0])}, {fnum(x['ci95'][1])}]" for x in losses] or ["none"]
    L += ["", f"Cross-check (informational): analysis14.gate() over its Holm secondary/regime/tail family says "
          f"{'PASS' if res['gate']['pass'] else 'FAIL'} ({res['gate']['n_violations']} violations of {res['gate']['family_size']} cells).", ""]
    L += ["## Descriptive: ML vs released_bba / released_mpc (not gating)", "", "| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |", "|---|---|---|---|---|---|"]
    for c, e in desc.items():
        for m, v in e.items():
            L.append(f"| {c} | {m} | {fnum(v['ml_mean'])} | {fnum(v['comp_mean'])} | {fnum(v['advantage'])} | [{fnum(v['ci95'][0])}, {fnum(v['ci95'][1])}] |")
    L += ["", "## Mean sim seconds per window per arm", "", "| " + " | ".join(ALL_ARMS) + " |", "|" + "---|" * len(ALL_ARMS),
          "| " + " | ".join(f"{secs[x]:.2f}" for x in ALL_ARMS) + " |", "", "---", "", "# analysis14 report (pooled; strata, secondary, tails, regimes inside)", "", A.markdown(res)]
    (d / "GATE.md").write_text("\n".join(L))
    print(out["decision"], res["passed"], "of", res["of"], "| secondary losses", len(losses), "| wrote", d / "GATE.md")


if __name__ == "__main__":
    main()
