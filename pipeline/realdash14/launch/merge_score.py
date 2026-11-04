#!/usr/bin/env python3
"""Collect the scored rows of all machine branches into ONE rows file in analysis14.py's input format. Refuses duplicates.

    python3 pipeline/realdash14/launch/merge_score.py --list WINDOWS.json --out ROWS.jsonl [--report REPORT.json]
              [--source git|<dir with mKK_sS.scored.jsonl + status.json>] [--machines 0-49]

--source git (default): `git fetch origin claude/r14-mK` for every machine and read realdash14/runs/r14/mKK_sS.* from FETCH_HEAD.
Output rows: {"i": window index, "name": ..., "recording": name.split('#')[0], "arms": {slot: score}, "machine": K, "segment": S}.
A window with fewer than 5 arms, a missing segment or a duplicated window index is reported; duplicates (same i twice) abort with exit 1,
no output is written. Use `analysis14.py ROWS.jsonl --allow-incomplete` only if the prereg's incompleteness rule says so.
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
RUNS = "realdash14/runs/r14"
ARMS = ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "ml")
MACHINES, BLOCK = 50, 5


def git_text(ref: str, rel: str) -> str | None:
    r = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=REPO, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def load(source: str, K: int, S: int) -> tuple[str | None, str | None]:
    tg = f"m{K:02d}_s{S}"
    if source == "git":
        return git_text(f"origin/claude/r14-m{K}", f"{RUNS}/{tg}.scored.jsonl"), git_text(f"origin/claude/r14-m{K}", f"{RUNS}/{tg}.status.json")
    d = Path(source)
    f = [d / f"{tg}.scored.jsonl", d / f"{tg}.status.json"]
    return tuple(p.read_text() if p.exists() else None for p in f)  # type: ignore[return-value]


def parse_machines(spec: str) -> list[int]:
    a, _, b = spec.partition("-")
    return list(range(int(a), int(b or a) + 1))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--report")
    ap.add_argument("--source", default="git")
    ap.add_argument("--machines", default=f"0-{MACHINES - 1}")
    ap.add_argument("--seg-len", type=int, default=int(os.environ.get("RD14_SEG_LEN", 60)))
    a = ap.parse_args()
    lst = json.loads(Path(a.list).read_text())
    wl = lst["windows"]
    machines = parse_machines(a.machines)
    if a.source == "git":
        for K in machines:
            subprocess.run(["git", "fetch", "-q", "origin", f"+claude/r14-m{K}:refs/remotes/origin/claude/r14-m{K}"], cwd=REPO, capture_output=True)
    rows: dict[int, dict] = {}
    dups: list[str] = []
    rep: dict = {"week": lst.get("week"), "machines": {}, "arm_failures": {}, "windows_with_missing_arms": [], "window_session_s": {}}
    wall: list[float] = []
    for K in machines:
        mine = [i for i in range(len(wl)) if (i // BLOCK) % MACHINES == K]
        m = {"expected": len(mine), "scored": 0, "segments": {}}
        for S in (0, 1):
            exp = {wl[p] for p in mine[a.seg_len * S: a.seg_len * S + a.seg_len]}
            scored, status = load(a.source, K, S)
            if scored is None:
                m["segments"][S] = {"present": False, "expected": len(exp)}
                continue
            got = [json.loads(x) for x in scored.splitlines() if x.strip()]
            st = json.loads(status) if status else {}
            foreign = [w["i"] for w in got if w["i"] not in exp]
            if foreign:
                dups.append(f"machine {K} segment {S} holds windows it does not own: {foreign[:5]}")
            for w in got:
                if w["i"] in rows:
                    dups.append(f"window {w['i']} twice (machine {rows[w['i']]['machine']} and {K}/{S})")
                    continue
                rows[w["i"]] = {"i": w["i"], "name": w["name"], "recording": str(w["name"]).split("#")[0], "arms": w["arms"], "machine": K, "segment": S}
                if set(w["arms"]) != set(ARMS):
                    rep["windows_with_missing_arms"].append({"i": w["i"], "arms": sorted(w["arms"])})
            for slot, n in st.get("failed_arms", {}).items():
                rep["arm_failures"][slot] = rep["arm_failures"].get(slot, 0) + n
            ws = st.get("window_session_s", {})
            wall += [float(v) for v in ws.values()]
            m["segments"][S] = {"present": True, "expected": len(exp), "scored": len({w["i"] for w in got} & exp), "played": st.get("windows_played"),
                                "missing": sorted(exp - {w["i"] for w in got})[:20], "utc": st.get("utc"), "head": st.get("head")}
            m["scored"] += m["segments"][S]["scored"]
        rep["machines"][K] = m
    rep["windows_total"] = len(rows)
    rep["windows_expected"] = sum(m["expected"] for m in rep["machines"].values())
    rep["machines_complete"] = [K for K, m in rep["machines"].items() if m["scored"] == m["expected"]]
    rep["machines_incomplete"] = {K: f"{m['scored']}/{m['expected']}" for K, m in rep["machines"].items() if m["scored"] != m["expected"]}
    if wall:
        rep["window_session_s"] = {"n": len(wall), "mean": round(statistics.mean(wall), 1), "median": round(statistics.median(wall), 1), "max": max(wall),
                                   "note": "sum over the 5 arms of the last event time of the session (media-clock seconds); not the real wall time of a lane"}
    if a.report:
        Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: rep[k] for k in ("windows_total", "windows_expected", "machines_incomplete", "arm_failures")}, indent=1))
    print(f"windows with missing arms: {len(rep['windows_with_missing_arms'])}; wall: {rep['window_session_s']}")
    if dups:
        print("REFUSED (duplicates / foreign windows):\n  " + "\n  ".join(dups), file=sys.stderr)
        sys.exit(1)
    with Path(a.out).open("w") as fh:
        for i in sorted(rows):
            fh.write(json.dumps(rows[i]) + "\n")
    print(f"{len(rows)} windows -> {a.out}")


if __name__ == "__main__":
    main()
