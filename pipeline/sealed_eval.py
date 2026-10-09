#!/usr/bin/env python3
"""The ONLY code allowed to read test windows (PREREG.md, Test looks).

    python pipeline/sealed_eval.py log <candidate.json>      # step 1: log the look (append-only), commit, push
    python pipeline/sealed_eval.py run <candidate.json>      # step 2: run it once, print only the gate
    python pipeline/sealed_eval.py confirm <candidate.json>  # after a PASS only: same look, new bootstrap seed

It refuses to run when PREREG.md or SPLITS.json differ from PREREG.lock, when the worktree is not the
candidate's clean commit, when a checkpoint hash differs, when the look was not logged first, or when the
look would exceed K_MAX. It prints the gate result only: pass/fail per scenario, the pool effect, its CI and
the adjusted p-values. No window or recording number is printed, written or returned.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone

from common import (ALPHA_LOOK, K_MAX, PIPE, REPO, candidate_hash, gate, load_json, lumos_recordings, sha256_file,
                    sha256_text, score_windows, verify_candidate, windows_of)

LOOKS = PIPE / "TEST_LOOKS.jsonl"


def _looks() -> list[dict]:
    if not LOOKS.exists():
        return []
    return [json.loads(x) for x in LOOKS.read_text().splitlines() if x.strip()]


def _append(entry: dict) -> None:
    entry["utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with open(LOOKS, "a") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")


def _git(*a: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True).stdout.strip()


def _check_frozen() -> None:
    lock = load_json(PIPE / "PREREG.lock")
    for f in ("PREREG.md", "SPLITS.json", "common.py", "sealed_eval.py", "AMENDMENT_1.md"):
        if sha256_file(PIPE / f) != lock["sha256"][f]:
            raise SystemExit(f"REFUSED: pipeline/{f} differs from PREREG.lock")


def _check_commit(cand: dict) -> None:
    head = _git("rev-parse", "HEAD")
    if not head.startswith(cand["commit"]) and not cand["commit"].startswith(head):
        raise SystemExit(f"REFUSED: HEAD {head[:10]} is not the candidate commit {cand['commit'][:10]}")
    dirty = _git("status", "--porcelain", "--untracked-files=no")
    if dirty:
        raise SystemExit("REFUSED: tracked files differ from the candidate commit")


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[1] not in ("log", "run", "confirm"):
        raise SystemExit(__doc__)
    mode, path = sys.argv[1], sys.argv[2]
    _check_frozen()
    cand = load_json(path)
    ch = candidate_hash(cand)
    looks = _looks()
    done = [x for x in looks if x["event"] == "result"]
    logged = [x for x in looks if x["event"] == "logged"]

    if mode == "log":
        if len(logged) >= K_MAX:
            raise SystemExit(f"REFUSED: {len(logged)} looks already logged, K_MAX = {K_MAX}")
        if len(logged) > len(done):
            raise SystemExit("REFUSED: a logged look has not been run yet")
        _append({"event": "logged", "look": len(logged) + 1, "candidate_sha256": ch, "commit": cand["commit"],
                 "description": cand.get("description", "")})
        print(f"look {len(logged) + 1} of {K_MAX} logged for candidate {ch[:12]}; commit and push "
              f"TEST_LOOKS.jsonl, then run: sealed_eval.py run {path}")
        return

    _check_commit(cand)
    verify_candidate(cand)
    if mode == "run":
        if not logged or len(logged) == len(done) or logged[-1]["candidate_sha256"] != ch:
            raise SystemExit("REFUSED: log this look first (sealed_eval.py log), commit and push it")
        look, boot_seed = logged[-1]["look"], 0
        if look > K_MAX:
            raise SystemExit("REFUSED: look budget exhausted")
    else:
        prev = [x for x in done if x["candidate_sha256"] == ch and x.get("kind") == "look" and x["gate"]["PASS"]]
        if not prev:
            raise SystemExit("REFUSED: confirm only re-runs a PASSED look of this candidate")
        look, boot_seed = prev[-1]["look"], 1

    split = load_json(PIPE / "SPLITS.json")["test"]
    scen = {w["window"]: w["scenario"] for w in split["windows"]}
    wins = [w for w in windows_of(lumos_recordings()) if w.name in scen]
    if sha256_text("\n".join(sorted(w.name for w in wins))) != split["sha256_window_list"]:
        raise SystemExit("REFUSED: the test windows differ from SPLITS.json")
    rows = score_windows(wins, cand, int(os.environ.get("WORKERS", str(os.cpu_count() or 2))))
    for r in rows:
        r["scenario"] = scen[r["name"]]
    g = gate(rows, ALPHA_LOOK, seed=1000 * look + boot_seed)
    del rows
    _append({"event": "result", "kind": "look" if mode == "run" else "confirmation", "look": look,
             "candidate_sha256": ch, "commit": cand["commit"], "bootstrap_seed": 1000 * look + boot_seed, "gate": g})
    print(json.dumps(g, indent=1))
    print(f"\n{'PASS' if g['PASS'] else 'FAIL'}  (look {look} of {K_MAX}, alpha_look {ALPHA_LOOK})")


if __name__ == "__main__":
    main()
