#!/usr/bin/env python3
"""The one confirmatory test run of PREREG2.md (the only other code allowed to read test windows).

    python pipeline/sealed_eval2.py log      # step 1: log the run (append-only), then commit and push it
    python pipeline/sealed_eval2.py run      # step 2: the single run; prints only the gate and the decision
    python pipeline/sealed_eval2.py confirm  # after the run: same data, new bootstrap seed (not a new look)

It refuses to run when any file hashed in PREREG.lock or PREREG2.lock differs, when a checkpoint hash
differs, when the run was not logged, committed and pushed first, or when a PREREG2 run already exists.
Primary decision (PREREG2 section 3): pooled QoE superiority AND Amendment 1, both at alpha 0.05, from
common.gate. The full 10-scenario criterion is printed as secondary. No window or recording number is
printed, written or returned.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone

from common import (PIPE, REPO, gate, load_json, lumos_recordings, score_windows, sha256_file, sha256_text,
                    verify_candidate, windows_of)

ALPHA = 0.05
LOOKS = PIPE / "TEST_LOOKS.jsonl"
CAND = PIPE / "candidates" / "c9_ens67.json"


def _git(*a: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True).stdout.strip()


def _entries() -> list[dict]:
    if not LOOKS.exists():
        return []
    return [json.loads(x) for x in LOOKS.read_text().splitlines() if x.strip()]


def _append(entry: dict) -> None:
    entry["utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with open(LOOKS, "a") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")


def _check_locks() -> str:
    lock1 = load_json(PIPE / "PREREG.lock")
    for f in ("PREREG.md", "SPLITS.json", "common.py", "sealed_eval.py", "AMENDMENT_1.md"):
        if sha256_file(PIPE / f) != lock1["sha256"][f]:
            raise SystemExit(f"REFUSED: pipeline/{f} differs from PREREG.lock")
    lock2 = load_json(PIPE / "PREREG2.lock")
    for f, h in lock2["sha256"].items():
        if sha256_file(PIPE / f) != h:
            raise SystemExit(f"REFUSED: pipeline/{f} differs from PREREG2.lock")
    return sha256_file(PIPE / "PREREG2.md")


def _check_pushed() -> None:
    if _git("status", "--porcelain", "--untracked-files=no"):
        raise SystemExit("REFUSED: tracked files have uncommitted changes")
    branch = _git("rev-parse", "--abbrev-ref", "HEAD")
    _git("fetch", "-q", "origin", branch)
    if _git("rev-parse", "HEAD") != _git("rev-parse", f"origin/{branch}"):
        raise SystemExit("REFUSED: HEAD is not pushed (the log entry must be on the remote first)")


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] not in ("log", "run", "confirm"):
        raise SystemExit(__doc__)
    mode = sys.argv[1]
    prereg2 = _check_locks()
    cand = load_json(CAND)
    ch = sha256_file(CAND)
    mine = [x for x in _entries() if x.get("prereg") == "PREREG2"]
    logged = [x for x in mine if x["event"] == "logged"]
    results = [x for x in mine if x["event"] == "result"]

    if mode == "log":
        if logged:
            raise SystemExit("REFUSED: the PREREG2 run is already logged (one run only)")
        _append({"event": "logged", "prereg": "PREREG2", "prereg2_sha256": prereg2, "candidate_file_sha256": ch,
                 "candidate": cand["name"], "alpha": ALPHA})
        print("PREREG2 run logged; commit and push TEST_LOOKS.jsonl, then run: sealed_eval2.py run")
        return

    _check_pushed()
    verify_candidate(cand)
    if not logged or logged[0]["candidate_file_sha256"] != ch or logged[0]["prereg2_sha256"] != prereg2:
        raise SystemExit("REFUSED: log the run first (sealed_eval2.py log), commit and push it")
    if mode == "run":
        if any(r["kind"] == "run" for r in results):
            raise SystemExit("REFUSED: the PREREG2 run has already been made (one run only)")
        seed = 2000
    else:
        if not any(r["kind"] == "run" for r in results):
            raise SystemExit("REFUSED: confirm only follows the run")
        seed = 2001

    split = load_json(PIPE / "SPLITS.json")["test"]
    scen = {w["window"]: w["scenario"] for w in split["windows"]}
    wins = [w for w in windows_of(lumos_recordings()) if w.name in scen]
    if sha256_text("\n".join(sorted(w.name for w in wins))) != split["sha256_window_list"]:
        raise SystemExit("REFUSED: the test windows differ from SPLITS.json")
    rows = score_windows(wins, cand, int(os.environ.get("WORKERS", str(os.cpu_count() or 2))))
    for r in rows:
        r["scenario"] = scen[r["name"]]
    g = gate(rows, ALPHA, seed=seed)
    del rows
    primary = bool(g["pool"]["pass"] and g["amendment1"]["pass"])
    _append({"event": "result", "prereg": "PREREG2", "kind": mode, "candidate_file_sha256": ch,
             "bootstrap_seed": seed, "primary_pass": primary, "gate": g})
    print(json.dumps(g, indent=1))
    print(f"\nPRIMARY (pooled QoE and Amendment 1, alpha {ALPHA}): {'PASS' if primary else 'FAIL'}")
    print(f"secondary, full 10-scenario criterion at alpha {ALPHA}: {'PASS' if g['PASS_prereg'] else 'FAIL'} "
          f"({g['scenarios_passed']}/10 scenarios)")


if __name__ == "__main__":
    main()
