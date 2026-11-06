#!/usr/bin/env python3
"""Blind stage looks (reserve_fresh / holdout500 / stageB500): verify, then unseal ONCE.

    python realdash14/stage_unseal.py NAME SLICES --expect-n N --mode verify          # completeness only; never scores, never reads an outcome
    python realdash14/stage_unseal.py NAME SLICES --expect-n N --mode unseal --out DIR [--prefix realdash14/stagedata/NAME]

verify: branches claude/r14-w1-stage-NAME-K (K < SLICES) have rows+logs; N windows x 5 arms; blind rows (no 'summary'); row_sha256 = sha256 of the window's log record;
        every ML session carries ONE tree_sha256 and meta config srch_abm* with frozen_verified (= no fallback). Exit 1 on any failure.
unseal: verify first (refuses on failure), then central scoring, rows.jsonl (analysis14 input), registered gate: fcabr.pipeline.gate (analysis14 gate_holds: all 10 primaries
        Holm-rejected, no comparator significantly better on the secondary family) AND z >= 2.5 on every primary. Writes DIR/{rows.jsonl,gate.json,GATE.md,verdict.json}.
The ids/names/strata come from PREFIX.npz (selwin contract). Prints GATE PASS / GATE FAIL; run unseal exactly once per look."""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14")); sys.path.insert(0, str(ROOT / "pipeline" / "r14")); sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
ARMS = {"ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"}
Z_MIN = 2.5


def show(ref, rel):
    r = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=ROOT, capture_output=True); return r.stdout if r.returncode == 0 else None


def collect(name, slices, expect_n, tmpdir, score, retries=()):
    import score_rows as SR
    fails, rows, trees, metas, wins = [], {}, set(), set(), {}
    subprocess.run(["git", "fetch", "-q", "origin"] + [f"+claude/r14-w1-stage-{name}-{k}:refs/remotes/origin/claude/r14-w1-stage-{name}-{k}" for k in range(slices)], cwd=ROOT, capture_output=True)
    tmpdir.mkdir(parents=True, exist_ok=True)
    for k in range(slices):
        ref = f"origin/claude/r14-w1-stage-{name}-{k}"
        rb, lb = show(ref, f"realdash14/runs/stage/{name}_{k}.jsonl"), show(ref, f"realdash14/runs/stage/{name}_{k}.jsonl.logs.jsonl.gz")
        if rb is None or lb is None:
            fails.append(f"slice {k}: branch/files missing"); continue
        for l in rb.decode().splitlines():
            if l.strip():
                r = json.loads(l); rows[r["i"]] = r
        lp = tmpdir / f"{name}_{k}.logs.jsonl.gz"; lp.write_bytes(lb)
        for w in SR.iter_windows(lp):
            r = rows.get(w["i"])
            if r is None: fails.append(f"window {w['i']}: log without row"); continue
            if r.get("row_sha256") != hashlib.sha256(json.dumps(w).encode()).hexdigest(): fails.append(f"window {w['i']}: row_sha256 mismatch")
            if "ml" in w["logs"]:
                cand = (((w["logs"]["ml"].get("extra") or {}).get("meta") or {}).get("candidate")) or {}
                trees.add(cand.get("tree_sha256")); metas.add((cand.get("config"), cand.get("frozen_verified")))
            wins[w["i"]] = w
    for att in retries:                               # registered retry of failed (window, arm) sessions: fill ONLY arms that failed/are missing in the main run
        ref = f"origin/claude/r14-w1-stage-{name}-retry{att}"
        subprocess.run(["git", "fetch", "-q", "origin", f"+claude/r14-w1-stage-{name}-retry{att}:refs/remotes/{ref}"], cwd=ROOT, capture_output=True)
        rb, lb = show(ref, f"realdash14/runs/stage/{name}_retry{att}.jsonl"), show(ref, f"realdash14/runs/stage/{name}_retry{att}.jsonl.logs.jsonl.gz")
        if rb is None or lb is None:
            fails.append(f"retry {att}: branch/files missing"); continue
        rr = {json.loads(l)["i"]: json.loads(l) for l in rb.decode().splitlines() if l.strip()}
        lp = tmpdir / f"{name}_retry{att}.logs.jsonl.gz"; lp.write_bytes(lb)
        for w in SR.iter_windows(lp):
            r = rr.get(w["i"])
            if r is None or r.get("row_sha256") != hashlib.sha256(json.dumps(w).encode()).hexdigest(): fails.append(f"retry {att} window {w['i']}: row/row_sha256 mismatch"); continue
            if w["i"] not in wins: fails.append(f"retry {att} window {w['i']}: not in the main run"); continue
            for slot, L in w["logs"].items():
                if slot in wins[w["i"]]["logs"] and "error" not in rows[w["i"]]["arms"].get(slot, {}):
                    continue                                  # an arm that already ran fine is never overwritten
                if "error" in r["arms"].get(slot, {}):
                    print(f"retry {att}: window {w['i']} {slot} failed again"); continue
                wins[w["i"]]["logs"][slot] = L; rows[w["i"]]["arms"][slot] = r["arms"][slot]; print(f"retry {att}: window {w['i']} {slot} filled")
    failed = {}                                       # registered rule: a (window, arm) session may be absent only if recorded failed after 3 attempts (main run + 2 retries)
    for i, w in sorted(wins.items()):
        for slot in sorted(ARMS - set(w["logs"])):
            err = (rows[i]["arms"].get(slot) or {}).get("error")
            if len(retries) >= 2 and err:
                failed.setdefault(i, {})[slot] = {"attempts": 3, "cause": str(err)[:300]}
            else:
                fails.append(f"window {i}: arm {slot} missing (retries given: {list(retries)})")
    for i, r in rows.items():
        for s, a in r["arms"].items():
            if "error" in a and s in wins.get(i, {}).get("logs", {}): fails.append(f"window {i} {s}: error")
            if "summary" in a: fails.append(f"window {i} {s}: summary text in a blind row")
    if len(wins) != expect_n or set(rows) != set(wins): fails.append(f"windows with logs {len(wins)}, rows {len(rows)}, expected {expect_n}")
    if len(trees) != 1 or None in trees: fails.append(f"ML tree_sha256 values {sorted(map(str, trees))}")
    if len(metas) != 1 or any(not c or not c.startswith("srch_abm") or v is not True for c, v in metas): fails.append(f"ML meta {sorted(map(str, metas))} (fallback / unverified)")
    return fails, rows, wins, trees, failed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name"); ap.add_argument("slices", type=int); ap.add_argument("--expect-n", type=int, required=True)
    ap.add_argument("--mode", choices=("verify", "unseal"), required=True); ap.add_argument("--out"); ap.add_argument("--prefix"); ap.add_argument("--B", type=int, default=10000); ap.add_argument("--retries", default="", help="comma list of retry attempts (branches claude/r14-w1-stage-NAME-retryA) that fill failed arms")
    a = ap.parse_args()
    tmp = Path("/tmp/claude-0/stage_unseal") / a.name
    fails, rows, wins, trees, failed = collect(a.name, a.slices, a.expect_n, tmp, a.mode == "unseal", [x for x in a.retries.split(",") if x])
    print(f"{a.name}: {len(wins)}/{a.expect_n} windows x {len(ARMS)} arms, ML tree {sorted(map(str, trees))}, failed-after-3 sessions {failed or 'none'}")
    if fails:
        print("VERIFY FAIL: " + " | ".join(fails[:10])); sys.exit(1)
    if a.mode == "verify":
        print("VERIFY PASS (nothing scored)"); return
    import numpy as np
    import score_rows as SR
    import fcabr.analysis as FA
    from fcabr.pipeline import gate as FG
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    prefix = a.prefix or str(ROOT / "realdash14" / "stagedata" / a.name)
    z = np.load(prefix + ".npz", allow_pickle=True)
    strat = {int(i): str(s) for i, s in zip(z["ids"], z["stratum"])}
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    GN = {"robustmpc": "released_robustmpc", "fugu": "released_fugu"}
    by_arm = {GN.get(s, s): [] for s in ARMS}; flat = []
    for i in sorted(wins):
        arms, bad = SR.score_window(wins[i], vmaf, ssim)
        if bad or set(arms) != (ARMS - set(failed.get(i, {}))): print(f"UNSEAL ABORT: window {i} did not score ({bad} bad)"); sys.exit(1)
        if i not in strat: print(f"UNSEAL ABORT: window {i} not in {prefix}.npz"); sys.exit(1)
        name = rows[i]["name"]
        flat.append({"i": i, "name": name, "recording": str(name).split("#")[0], "stratum": strat[i], "arms": arms})
        for s in arms: by_arm[GN.get(s, s)].append({"i": i, "name": name, "m": arms[s], "stratum": strat[i]})
    (out / "rows.jsonl").write_text("".join(json.dumps(r) + "\n" for r in flat))
    class _A:                                         # proxy: analysis14 unchanged; rows get the registered failed_sessions record (the fcabr gate wrapper does not pass it)
        def __init__(self, m): self._m = m
        def __getattr__(self, k): return getattr(self._m, k)
        def analyse(self, rws, *args, **kw):
            for r in rws:
                if r["i"] in failed: r["failed_sessions"] = failed[r["i"]]
            if failed:                                    # every gap is a recorded failed-after-3 session (checked in collect): the registered drop, not an unexplained incompleteness
                kw["allow_incomplete"] = True
            return self._m.analyse(rws, *args, **kw)
    res = FG.gate(_A(FA.scorer()), by_arm, b=a.B)
    (out / "gate.json").write_text(json.dumps(res, indent=1, default=str))
    zs = res["primary_z"]; ok = bool(res["gate_holds"]) and len(zs) == 10 and all(v >= Z_MIN for v in zs.values())
    verdict = {"look": a.name, "n_windows": res["n_windows"], "gate_holds": res["gate_holds"], "primary_passed": res["primary_passed"], "primary_of": res["primary_of"],
               "min_z": res["primary_min_z"], "z_min_rule": Z_MIN, "primary_z": zs, "ml_tree_sha256": sorted(trees)[0], "failed_sessions": {str(k): v for k, v in failed.items()}, "drops": res["analysis"].get("drops"), "n_windows_analysed": res["n_windows"], "drop_deviation_over_2pct": res["analysis"].get("drop_deviation_over_2pct"), "drop_rule": "PREREG s7 / DECISIONS 17:20Z item 10: a (window, arm) may be absent only if recorded failed after 3 attempts with cause; analysis14 drops that window; >2% dropped = deviation", "decision": "PASS" if ok else "FAIL"}
    (out / "verdict.json").write_text(json.dumps(verdict, indent=1))
    md = [f"# GATE {a.name}: {verdict['decision']}", "", f"N={res['n_windows']} windows x 5 arms, ML tree_sha256 `{verdict['ml_tree_sha256']}`", "",
          f"Drop rule (PREREG s7 / DECISIONS 17:20Z item 10): a (window, arm) session may be absent only if recorded failed after 3 attempts with its cause; analysis14 drops that window. Failed-after-3 sessions: {failed or 'none'}; analysis14 drops: {res['analysis'].get('drops')}; windows analysed: {res['n_windows']}; drop deviation >2%: {res['analysis'].get('drop_deviation_over_2pct')}", "", f"analysis14 gate_holds: {res['gate_holds']}; primaries rejected {res['primary_passed']}/{res['primary_of']}; min z {res['primary_min_z']:.2f} (rule z >= {Z_MIN} on all 10)", "",
          "| primary test | z |", "|---|---|"] + [f"| {k} | {v:.2f} |" for k, v in zs.items()]
    (out / "GATE.md").write_text("\n".join(md) + "\n")
    print(f"GATE {verdict['decision']}: gate_holds={res['gate_holds']} primaries {res['primary_passed']}/{res['primary_of']} min_z={res['primary_min_z']:.2f}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
