#!/usr/bin/env python3
"""R20 BLIND completeness checker (counts only). It reads from each row ONLY the window id "i", the replay index "rep", the arm slot names and
whether an arm carries "error" / "harness_error"; it never reads, computes or prints a metric, an event log or a summary.

Two modes:
  one slice (r20_run.sh):  python3 -I realdash14/r20_complete.py --jobs JOBS.json --rows ROWS.jsonl [--limit N] [--label K]
      exit 0 iff every job (w, rep) of the slice file has a row; prints "R20_ROWS <label> <have>/<want> jobs, <e> with an arm error (<h> harness)".
  whole run (coordinator): python3 -I realdash14/r20_complete.py --global --W 44 --arms a,b,.. --tier-json draw20.json [--fetch] [--replay-out DIR]
      gathers rows of claude/r20-K, claude/r20R-K and claude/r20H-K (K < W) from origin (git show, no checkout), and counts per slice and in total:
      windows with every arm complete (no error), windows with an arm error / timeout, windows never played. A window counts as complete if ANY of
      its rows (first play, reassigned play, re-play) has every arm without error; the first complete row in the order r20, r20R, r20H is the one the
      scorer uses (provenance single-source per window). --replay-out writes, per slice, the ids of incomplete windows (replay candidates; the
      registered re-play rule of the prereg decides what is re-played)."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def row_state(r: dict, arms: list[str] | None = None) -> str:
    a = r.get("arms") or {}
    want = arms or list(r.get("order") or a)
    if any(s not in a for s in want):
        return "missing_arm"
    if any(a[s].get("harness_error") for s in want):
        return "harness_error"
    if any("error" in a[s] for s in want):
        return "arm_error"
    return "complete"


def read_rows(lines) -> list[dict]:
    out = []
    for x in lines:
        x = x.strip()
        if not x:
            continue
        r = json.loads(x)
        out.append({"i": r["i"], "rep": r.get("rep", 0), "order": r.get("order"),
                    "arms": {s: {k: v for k, v in (a or {}).items() if k in ("error", "harness_error")} for s, a in (r.get("arms") or {}).items()}})
    return out


def one(a) -> int:
    jobs = json.loads(Path(a.jobs).read_text())["jobs"]
    if a.limit:
        jobs = jobs[: a.limit]
    want = {(j["w"], j["rep"]) for j in jobs}
    try:
        rows = read_rows(open(a.rows))
    except OSError:
        rows = []
    have = {(r["i"], r["rep"]) for r in rows}
    st = Counter(row_state(r) for r in rows if (r["i"], r["rep"]) in want)
    err = st["arm_error"] + st["harness_error"] + st["missing_arm"]
    print(f"R20_ROWS {a.label} {len(want & have)}/{len(want)} jobs, {err} with an arm error ({st['harness_error']} harness)")
    return 0 if want <= have else 1


def git(*x: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *x], cwd=REPO, capture_output=True, text=True)


def branch_rows(branch: str, fetch: bool) -> list[dict]:
    if fetch:
        git("fetch", "-q", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}")
    ref = f"origin/{branch}"
    if git("rev-parse", "--verify", "-q", ref).returncode:
        return []
    tag = branch.replace("claude/", "")
    p = git("show", f"{ref}:realdash14/runs/r20/{tag}.jsonl")
    return read_rows(p.stdout.splitlines()) if p.returncode == 0 else []


def whole(a) -> int:
    arms = a.arms.split(",")
    tier = json.loads(Path(a.tier_json).read_text())
    browser = sorted(int(w["i"]) for w in tier["windows"] if w.get("browser"))
    best: dict[int, str] = {}
    src: dict[int, str] = {}
    per_slice = {}
    for K in range(a.W):
        c = Counter()
        for pre in ("r20", "r20R", "r20H"):
            for r in branch_rows(f"claude/{pre}-{K}", a.fetch):
                s = row_state(r, arms)
                c[f"{pre}:{s}"] += 1
                if best.get(r["i"]) != "complete":
                    best[r["i"]] = s
                    src[r["i"]] = pre if s == "complete" else src.get(r["i"], pre)
        per_slice[K] = dict(c)
    tot = Counter(best.get(i, "never_played") for i in browser)
    extra = sorted(set(best) - set(browser))
    print(json.dumps({"browser_windows": len(browser), "complete": tot["complete"], "arm_error": tot["arm_error"], "harness_error": tot["harness_error"],
                      "missing_arm": tot["missing_arm"], "never_played": tot["never_played"], "rows_outside_browser_tier": len(extra),
                      "complete_by_source": dict(Counter(src[i] for i in browser if best.get(i) == "complete"))}, sort_keys=True))
    for K, c in per_slice.items():
        print(f"slice {K}: {c}")
    if a.replay_out:
        out = Path(a.replay_out)
        out.mkdir(parents=True, exist_ok=True)
        jobs_of = {}
        for K in range(a.W):
            p = git("show", f"origin/claude/r20-{K}:realdash14/runs/r20/r20-{K}.jsonl")
            for r in read_rows(p.stdout.splitlines()) if p.returncode == 0 else []:
                jobs_of[r["i"]] = K
        lists: dict[int, list[int]] = {}
        for i in browser:
            if best.get(i) != "complete":
                lists.setdefault(jobs_of.get(i, -1), []).append(i)
        for K, ids in lists.items():
            (out / f"{K if K >= 0 else 'unassigned'}.json").write_text(json.dumps(sorted(ids)) + "\n")
        print(f"replay candidate lists: {sum(map(len, lists.values()))} windows in {len(lists)} files under {out}")
    return 0 if tot["complete"] == len(browser) else 1


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs")
    ap.add_argument("--rows")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--label", default="")
    ap.add_argument("--global", dest="glob", action="store_true")
    ap.add_argument("--W", type=int, default=44)
    ap.add_argument("--arms", default="")
    ap.add_argument("--tier-json", default="")
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--replay-out", default="")
    a = ap.parse_args()
    sys.exit(whole(a) if a.glob else one(a))


if __name__ == "__main__":
    main()
