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


def git_bytes(ref: str, rel: str) -> bytes | None:
    r = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=REPO, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def load_from_logs(source: str, K: int, S: int, tmp: Path) -> tuple[str | None, str | None, list[str]]:
    """Blind mode: score the pushed event logs here. Returns (scored jsonl text, status text, hash problems)."""
    import hashlib
    sys.path.insert(0, str(REPO / "realdash14"))
    import score_rows as SR
    tg = f"m{K:02d}_s{S}"
    if source == "git":
        ref = f"origin/claude/r14-m{K}"
        rows, logs, status = (git_bytes(ref, f"{RUNS}/{tg}.jsonl"), git_bytes(ref, f"{RUNS}/{tg}.jsonl.logs.jsonl.gz"), git_text(ref, f"{RUNS}/{tg}.status.json"))
    else:
        d = Path(source)
        rd = lambda n: (d / n).read_bytes() if (d / n).exists() else None   # noqa: E731
        rows, logs, status = rd(f"{tg}.jsonl"), rd(f"{tg}.jsonl.logs.jsonl.gz"), (d / f"{tg}.status.json").read_text() if (d / f"{tg}.status.json").exists() else None
    if rows is None or logs is None:
        return None, status, []
    lp = tmp / f"{tg}.logs.jsonl.gz"
    lp.write_bytes(logs)
    meta = {}
    for ln in rows.decode().splitlines():
        if ln.strip():
            r = json.loads(ln)
            meta[r["i"]] = r
    vmaf = json.loads((REPO / "pipeline" / "r14" / "media" / "vmaf_table.json").read_text())
    ssim = json.loads((REPO / "pipeline" / "r14" / "media" / "ssim_table.json").read_text())
    out, problems = [], []
    for w in SR.iter_windows(lp):
        r = meta.get(w["i"])
        if r is None:
            problems.append(f"{tg} window {w['i']}: log without a row")
            continue
        if r.get("row_sha256") != hashlib.sha256(json.dumps(w).encode()).hexdigest():
            problems.append(f"{tg} window {w['i']}: row_sha256 does not match the logs")
            continue
        arms, nbad = SR.score_window(w, vmaf, ssim)
        if len(arms) == len(w["logs"]):
            out.append(json.dumps({"i": w["i"], "name": r["name"], "arms": arms}))
    return "\n".join(out), status, problems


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
    ap.add_argument("--from-logs", action="store_true", help="BLIND final run: workers pushed rows + hashed event logs only; verify row_sha256 and score centrally")
    ap.add_argument("--expect-n", type=int, default=None, help="refuse unless exactly this many windows are merged (default: the length of --list)")
    ap.add_argument("--allow-incomplete", action="store_true")
    ap.add_argument("--replicate-out", default="", help="rows of the descriptive fastSwitch-off replicate (segment r, 6 arms incl. dashjs_dynamic); never merged into --out")
    ap.add_argument("--seg-len", type=int, default=int(os.environ.get("RD14_SEG_LEN", 60)))
    a = ap.parse_args()
    lst = json.loads(Path(a.list).read_text())
    wl = lst["windows"]
    machines = parse_machines(a.machines)
    if a.source == "git":
        for K in machines:
            subprocess.run(["git", "fetch", "-q", "origin", f"+claude/r14-m{K}:refs/remotes/origin/claude/r14-m{K}"], cwd=REPO, capture_output=True)
    import tempfile
    tmpdir = Path(tempfile.mkdtemp(prefix="rd14_merge_"))
    rows: dict[int, dict] = {}
    rep_rows: dict[int, dict] = {}
    nseg = 2 if "RD14_SEG_LEN" in os.environ else -(-(len(wl) // MACHINES) // a.seg_len)      # ceil: shorter last segment
    segs = list(range(nseg)) + (["r"] if lst.get("replicate") else [])
    dups: list[str] = []
    rep: dict = {"week": lst.get("week"), "machines": {}, "arm_failures": {}, "windows_with_missing_arms": [], "window_session_s": {}}
    wall: list[float] = []
    for K in machines:
        mine = [i for i in range(len(wl)) if (i // BLOCK) % MACHINES == K]
        m = {"expected": len(mine), "scored": 0, "segments": {}}
        for S in segs:
            if S == "r":
                rw = lst["replicate"]["windows"]
                exp = {rw[p] for p in range(len(rw)) if (p // BLOCK) % MACHINES == K}
                m["expected_replicate"] = len(exp)
            else:
                exp = {wl[p] for p in mine[a.seg_len * S: a.seg_len * S + a.seg_len]}
            if a.from_logs:
                scored, status, probs = load_from_logs(a.source, K, S, tmpdir)
                dups += probs
            else:
                scored, status = load(a.source, K, S)
            if scored is None:
                m["segments"][S] = {"present": False, "expected": len(exp)}
                continue
            got = [json.loads(x) for x in scored.splitlines() if x.strip()]
            st = json.loads(status) if status else {}
            foreign = [w["i"] for w in got if w["i"] not in exp]
            if foreign:
                dups.append(f"machine {K} segment {S} holds windows it does not own: {foreign[:5]}")
            if S == "r":                                           # descriptive replicate: kept apart, outside the primary rows and the N check
                for w in got:
                    rep_rows[w["i"]] = {"i": w["i"], "name": w["name"], "recording": str(w["name"]).split("#")[0], "arms": w["arms"], "machine": K, "segment": "r"}
                m["segments"]["r"] = {"present": True, "expected": len(exp), "scored": len({w["i"] for w in got} & exp)}
                continue
            for w in got:
                if w["i"] in rows:
                    dups.append(f"window {w['i']} twice (machine {rows[w['i']]['machine']} and {K}/{S})")
                    continue
                rows[w["i"]] = {"i": w["i"], "name": w["name"], "recording": str(w["name"]).split("#")[0], "arms": w["arms"], "machine": K, "segment": S}
                if not set(ARMS) <= set(w["arms"]):
                    rep["windows_with_missing_arms"].append({"i": w["i"], "arms": sorted(w["arms"])})
            for slot, n in st.get("failed_arms", {}).items():
                rep["arm_failures"][slot] = rep["arm_failures"].get(slot, 0) + n
            ws = st.get("window_session_s", {})
            wall += [float(v) for v in ws.values()]
            m["segments"][S] = {"present": True, "expected": len(exp), "scored": len({w["i"] for w in got} & exp), "played": st.get("windows_played"),
                                "missing": sorted(exp - {w["i"] for w in got})[:20], "utc": st.get("utc"), "head": st.get("head")}
            m["scored"] += m["segments"][S]["scored"]
        rep["machines"][K] = m
    rep["first_rung_mismatch_windows"] = sorted(i for i, r in rows.items() if len({a.get("first_rung") for a in r["arms"].values() if a.get("first_rung") is not None}) > 1)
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
    print(f"first-segment-rung mismatches (arms not starting alike): {len(rep['first_rung_mismatch_windows'])} windows")
    print(f"windows with missing arms: {len(rep['windows_with_missing_arms'])}; wall: {rep['window_session_s']}")
    expect_n = a.expect_n if a.expect_n is not None else len(wl)
    if len(rows) != expect_n and not a.allow_incomplete:
        dups.append(f"merged {len(rows)} windows, frozen N is {expect_n}: refusing (use --allow-incomplete only for a diagnostic merge)")
    rep["frozen_n"] = expect_n
    if dups:
        print("REFUSED (duplicates / foreign windows / hash / N):\n  " + "\n  ".join(dups), file=sys.stderr)
        sys.exit(1)
    if a.replicate_out:
        with Path(a.replicate_out).open("w") as fh:
            for i in sorted(rep_rows):
                fh.write(json.dumps(rep_rows[i]) + "\n")
        print(f"{len(rep_rows)} replicate windows -> {a.replicate_out}")
    with Path(a.out).open("w") as fh:
        for i in sorted(rows):
            fh.write(json.dumps(rows[i]) + "\n")
    print(f"{len(rows)} windows -> {a.out}")


if __name__ == "__main__":
    main()
