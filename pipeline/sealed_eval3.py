#!/usr/bin/env python3
"""The single confirmatory test run of PREREG3.md (the only code allowed to build or read the test split).

    python pipeline/sealed_eval3.py log <candidate.json>   # step 1: log the run (append-only), commit and push
    python pipeline/sealed_eval3.py run <candidate.json>   # step 2: download the test days, build, run once
    python pipeline/sealed_eval3.py confirm <candidate.json>  # after the run: new bootstrap seed, not a new look

Refuses when a file hashed in PREREG3.lock differs, a checkpoint hash differs, the run was not logged,
committed and pushed first, or a PREREG3 run already exists. Prints only gate output (p3.gate3, alpha 0.05).
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone

from common import PIPE, REPO, assign_scenarios, load_json, sha256_file, verify_candidate

ALPHA = 0.05
LOOKS = PIPE / "TEST_LOOKS.jsonl"


def _git(*a: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True).stdout.strip()


def _entries() -> list[dict]:
    return [json.loads(x) for x in LOOKS.read_text().splitlines() if x.strip()] if LOOKS.exists() else []


def _append(e: dict) -> None:
    e["utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with open(LOOKS, "a") as f:
        f.write(json.dumps(e, sort_keys=True) + "\n")


def _check_lock() -> str:
    lock = load_json(PIPE / "PREREG3.lock")
    for f, h in lock["sha256"].items():
        if sha256_file(PIPE / f) != h:
            raise SystemExit(f"REFUSED: pipeline/{f} differs from PREREG3.lock")
    return sha256_file(PIPE / "PREREG3.md")


def _check_pushed() -> None:
    if _git("status", "--porcelain", "--untracked-files=no"):
        raise SystemExit("REFUSED: tracked files have uncommitted changes")
    br = _git("rev-parse", "--abbrev-ref", "HEAD")
    _git("fetch", "-q", "origin", br)
    if _git("rev-parse", "HEAD") != _git("rev-parse", f"origin/{br}"):
        raise SystemExit("REFUSED: HEAD is not pushed")


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[1] not in ("log", "run", "confirm"):
        raise SystemExit(__doc__)
    mode, path = sys.argv[1], sys.argv[2]
    pr3 = _check_lock()
    cand = load_json(path)
    ch = sha256_file(path)
    mine = [x for x in _entries() if x.get("prereg") == "PREREG3"]
    logged = [x for x in mine if x["event"] == "logged"]
    runs = [x for x in mine if x["event"] == "result"]
    if mode == "log":
        if logged:
            raise SystemExit("REFUSED: the PREREG3 run is already logged (one run only)")
        _append({"event": "logged", "prereg": "PREREG3", "prereg3_sha256": pr3, "candidate_file_sha256": ch,
                 "candidate": cand["name"], "alpha": ALPHA})
        print("PREREG3 run logged; commit and push TEST_LOOKS.jsonl, then: sealed_eval3.py run " + path)
        return
    _check_pushed()
    verify_candidate(cand)
    if not logged or logged[0]["candidate_file_sha256"] != ch or logged[0]["prereg3_sha256"] != pr3:
        raise SystemExit("REFUSED: log the run first, commit and push it")
    if mode == "run":
        if any(r["kind"] == "run" for r in runs):
            raise SystemExit("REFUSED: the PREREG3 run has already been made")
        seed = 3000
    else:
        if not any(r["kind"] == "run" for r in runs):
            raise SystemExit("REFUSED: confirm only follows the run")
        seed = 3001
    import puffer
    from p3 import gate3, run
    if not (puffer.CACHE / "windows_test.npz").exists():
        puffer.build("test")
    wins = puffer.load("test")
    scen = assign_scenarios(wins)
    params = load_json(PIPE / "dev_runs" / "p3" / "tune" / "baseline_params.json")["baseline_params"]
    part = puffer.CACHE / f"sealed_{mode}.jsonl"
    rows = run(wins, {"kind": "score", "params": params, "seeds": cand["seeds"]}, part)
    for r in rows:
        r["scenario"] = scen[r["name"]]["scenario"]
    g = gate3(rows, ALPHA, seed=seed)
    del rows
    part.unlink()
    _append({"event": "result", "prereg": "PREREG3", "kind": mode, "candidate_file_sha256": ch,
             "bootstrap_seed": seed, "gate": g})
    print(json.dumps(g, indent=1))
    print(f"\nPREREG3 {mode}: {'PASS' if g['PASS'] else 'FAIL'} ({g['metrics_won']} metrics won, startup "
          f"non-inferior {g['startup_ni']})")


if __name__ == "__main__":
    main()
