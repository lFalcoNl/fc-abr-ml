#!/usr/bin/env python3
"""R15 calibration slice report (coordinator task): merge the K calib branches (rows+logs), score centrally (V4 rule), join W3's sim twin rows per week, compute
browser/sim rebuffer ratios r_ml / r_thr / r_bola per stratum (recording-clustered bootstrap), row counts per arm and missing windows, and run analysis14 on the browser rows.

    python realdash14/calib_report.py --workers 22 --out /tmp/claude-0/calib_report [--w3-ref origin/claude/r14-w3]
rp9 window ids are offset by 100000 (rp13 and rp9 positions overlap)."""
import argparse, collections, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402

OFF = {"rp13": 0, "rp9": 100000}
ARMS = ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")


def git_bytes(ref, rel):
    r = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=ROOT, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--w3-ref", default="origin/claude/r14-w3"); ap.add_argument("--prefix", default="calib")
    ap.add_argument("--B", type=int, default=4000)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    meta = json.loads((ROOT / "realdash14/lists/calib300_meta.json").read_text())
    want = {"rp13": set(json.loads((ROOT / "realdash14/lists/calib300_rp13.json").read_text())), "rp9": set(json.loads((ROOT / "realdash14/lists/calib300_rp9.json").read_text()))}
    slow = sorted(pos + OFF[s] for s, pos in meta["slow"])
    (out / "slow_ids.json").write_text(json.dumps(slow))
    subprocess.run(["git", "fetch", "-q", "origin"] + [f"+claude/r14-w1-{a.prefix}-{k}:refs/remotes/origin/claude/r14-w1-{a.prefix}-{k}" for k in range(a.workers)], cwd=ROOT, capture_output=True)
    scored, nrows, branches_missing = {}, collections.Counter(), []
    ml_meta = collections.Counter()      # ML sessions per (config, frozen_verified, tree hash prefix): anything but the frozen fcabr config would be a fallback
    tmp = out / "tmp"; tmp.mkdir(exist_ok=True)
    for k in range(a.workers):
        ref = f"origin/claude/r14-w1-{a.prefix}-{k}"
        got = False
        for w in ("rp13", "rp9"):
            rows = git_bytes(ref, f"realdash14/runs/{a.prefix}/{a.prefix}_{w}_{k}.jsonl"); logs = git_bytes(ref, f"realdash14/runs/{a.prefix}/{a.prefix}_{w}_{k}.jsonl.logs.jsonl.gz")
            if rows is None or logs is None:
                continue
            got = True
            names = {json.loads(l)["i"]: json.loads(l)["name"] for l in rows.decode().splitlines() if l.strip()}
            lp = tmp / f"{w}_{k}.logs.jsonl.gz"; lp.write_bytes(logs)
            for win in SR.iter_windows(lp):
                arms, bad = SR.score_window(win, vmaf, ssim)
                for slot in arms:
                    nrows[slot] += 1
                cand = ((((win["logs"].get("ml") or {}).get("extra") or {}).get("meta") or {}).get("candidate") or {})
                if "ml" in win["logs"]:
                    ml_meta[(cand.get("config"), cand.get("frozen_verified"), str(cand.get("tree_sha256"))[:8])] += 1
                if win["i"] in want[w] and arms:
                    i = win["i"] + OFF[w]
                    r = scored.setdefault(i, {"i": i, "name": names.get(win["i"], str(win["i"])), "arms": {}})
                    r["arms"].update(arms)
        if not got:
            branches_missing.append(k)
    browser = out / "browser.scored.jsonl"
    browser.write_text("".join(json.dumps(r) + "\n" for r in sorted(scored.values(), key=lambda r: r["i"])))
    # W3 sim twin rows, per week, offset ids
    sim = {}
    for slot in ARMS:
        merged = []
        for w in ("rp13", "rp9"):
            b = git_bytes(a.w3_ref, f"pipeline/r14/w3/cand15/runs/m/calib300_{w}_r150k76/merged/{slot}.jsonl")
            if b is None:
                continue
            for l in b.decode().splitlines():
                if l.strip():
                    r = json.loads(l); r["i"] = r["i"] + OFF[w]; merged.append(r)
        p = out / f"sim_{slot}.jsonl"; p.write_text("".join(json.dumps(r) + "\n" for r in merged)); sim[slot] = p
    missing = sorted(i for w in want for i in (x + OFF[w] for x in want[w]) if i not in scored or set(scored[i]["arms"]) != set(ARMS))
    subprocess.run([sys.executable, str(ROOT / "realdash14/fcabr_slice_report.py"), str(browser), "--sim-ml", str(sim["ml"]), "--sim-bola", str(sim["dashjs_bola"]), "--sim-thr", str(sim["dashjs_throughput"]), "--sim-rmpc", str(sim["robustmpc"]), "--sim-fugu", str(sim["fugu"]),
                    "--slow", str(out / "slow_ids.json"), "--B", str(a.B), "--out", str(out / "ratios.json")], cwd=ROOT, check=True, capture_output=True)
    ratios = json.loads((out / "ratios.json").read_text())
    summary = {"workers": a.workers, "branches_without_rows": branches_missing, "windows_scored": len(scored), "windows_expected": sum(len(v) for v in want.values()),
               "rows_per_arm": dict(nrows), "ml_sessions_by_config_frozen_tree": {str(k): v for k, v in ml_meta.items()}, "ml_fallback_sessions": sum(v for k, v in ml_meta.items() if not (k[0] or "").startswith("srch_abm") or k[1] is not True), "windows_missing_or_incomplete": len(missing), "missing_example": missing[:10], "ratios": ratios["strata"]}
    (out / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    an = subprocess.run([sys.executable, str(ROOT / "pipeline/r14/w4/analysis14.py"), str(browser), "--allow-incomplete", "--out", str(out / "analysis.json"), "--md", str(out / "analysis.md")], cwd=ROOT, capture_output=True, text=True)
    summary["analysis14_rc"] = an.returncode
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
