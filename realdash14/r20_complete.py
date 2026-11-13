#!/usr/bin/env python3
"""R20 BLIND completeness checker (counts only). It reads from each row ONLY the window id "i", the replay index "rep", the arm slot names and,
per arm, "error" / "harness_error" / "attempts"; it never reads, computes or prints a metric, an event log or a summary.

Session classes (as R19, realdash14/r19_report.py): an arm with no entry = MISSING; harness_error with attempts < 3 = HARNESS (re-played);
harness_error with attempts >= 3 = HARNESS_PERSIST (final); any other error = ARM (final, never re-played: imputed per contrast by the verdict).
Two modes:
  one slice (r20_run.sh):  python3 -I realdash14/r20_complete.py --jobs JOBS.json --rows ROWS.jsonl [--limit N] [--label K]
      exit 0 iff every job (w, rep) of the slice file has a row; prints "R20_ROWS <label> <have>/<want> jobs, <e> with an arm error (<h> harness)".
  whole run (coordinator): python3 -I realdash14/r20_complete.py --global --W 44 --arms a,b,.. --tier-json draw20.json --windows-npz PREFIX [--fetch]
                                                                   [--replay-out DIR]
      gathers the rows of claude/r20-K, claude/r20R-K and claude/r20H-K (K < W) from origin (git show, no checkout). SOURCE of a window (R19 K1,
      single source): the first row in the order r20, r20R, r20H that does not need a re-play (every arm present, no HARNESS); a later row never
      replaces it, whatever its outcome. A window with no such row is a re-play candidate (MISSING / HARNESS only; an ARM failure is never
      re-played, prereg section 11). Counts per slice and in total. --replay-out writes DIR/K.json (ids of the re-play candidates of slice K, slice
      membership recomputed with realdash14/r20_slices.py from the draw, so a slice that pushed no rows is still covered) for RUN_WORKER.md section D."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))


def arm_class(a: dict | None) -> str:
    if a is None:
        return "MISSING"
    if a.get("harness_error"):
        return "HARNESS_PERSIST" if (a.get("attempts") or 0) >= 3 else "HARNESS"
    if "error" in a:
        return "ARM"
    return "ok"


def row_state(r: dict, arms: list[str] | None = None) -> str:
    """complete | arm_error (ARM failure, final) | harness_persist (final) | harness_error (re-play) | missing_arm (re-play)."""
    a = r.get("arms") or {}
    cls = [arm_class(a.get(s)) for s in (arms or list(r.get("order") or a))]
    if "MISSING" in cls:
        return "missing_arm"
    if "HARNESS" in cls:
        return "harness_error"
    if "HARNESS_PERSIST" in cls:
        return "harness_persist"
    if "ARM" in cls:
        return "arm_error"
    return "complete"


FINAL = ("complete", "arm_error", "harness_persist")             # states that do not need a re-play


def read_rows(lines) -> list[dict]:
    out = []
    for x in lines:
        x = x.strip()
        if not x:
            continue
        try:
            r = json.loads(x)
        except ValueError:                                         # a torn last line (killed mid-write) is not a row
            continue
        out.append({"i": r["i"], "rep": r.get("rep", 0), "order": r.get("order"),
                    "arms": {s: {k: v for k, v in (a or {}).items() if k in ("error", "harness_error", "attempts")} for s, a in (r.get("arms") or {}).items()}})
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
    err = st["arm_error"] + st["harness_error"] + st["harness_persist"] + st["missing_arm"]
    print(f"R20_ROWS {a.label} {len(want & have)}/{len(want)} jobs, {err} with an arm error ({st['harness_error'] + st['harness_persist']} harness)")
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
    src: dict[int, tuple[str, str]] = {}                          # window -> (branch prefix, final state) of its single source row
    seen: dict[int, str] = {}                                     # window -> last non-final state seen (counts only)
    per_slice = {}
    for K in range(a.W):
        c = Counter()
        for pre in ("r20", "r20R", "r20H"):
            for r in branch_rows(f"claude/{pre}-{K}", a.fetch):
                st = row_state(r, arms)
                c[f"{pre}:{st}"] += 1
                i = int(r["i"])
                if i in src:
                    continue                                      # K1: the first final row is the source; later rows never replace it
                if st in FINAL:
                    src[i] = (pre, st)
                else:
                    seen[i] = st
        per_slice[K] = dict(c)
    tot = Counter(src[i][1] if i in src else seen.get(i, "never_played") for i in browser)
    extra = sorted((set(src) | set(seen)) - set(browser))
    print(json.dumps({"browser_windows": len(browser), "complete": tot["complete"], "arm_error_final": tot["arm_error"],
                      "harness_persist_final": tot["harness_persist"], "harness_error_replay": tot["harness_error"], "missing_arm_replay": tot["missing_arm"],
                      "never_played": tot["never_played"], "rows_outside_browser_tier": len(extra),
                      "source": dict(Counter(src[i][0] for i in browser if i in src))}, sort_keys=True))
    for K, c in per_slice.items():
        print(f"slice {K}: {c}")
    todo = [i for i in browser if i not in src]
    if a.replay_out:
        import r20_slices as SL
        est = SL.expected(browser, Path(a.windows_npz).with_suffix(".npz"), len(arms), 100.0)
        slice_of = {i: K for K, ids in enumerate(SL.split(est, a.W)) for i in ids}
        out = Path(a.replay_out)
        out.mkdir(parents=True, exist_ok=True)
        lists: dict[int, list[int]] = {}
        for i in todo:
            lists.setdefault(slice_of[i], []).append(i)
        for K, ids in sorted(lists.items()):
            (out / f"{K}.json").write_text(json.dumps(sorted(ids)) + "\n")
        print(f"re-play candidates (MISSING / HARNESS only): {len(todo)} windows in {len(lists)} slice files under {out}")
    return 0 if not todo else 1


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
    ap.add_argument("--windows-npz", default="", help="--global --replay-out: selwin prefix of the draw20 tier (slice membership)")
    a = ap.parse_args()
    sys.exit(whole(a) if a.glob else one(a))


if __name__ == "__main__":
    main()
