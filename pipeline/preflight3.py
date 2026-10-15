#!/usr/bin/env python3
"""Preflight checks for PREREG3 steps that the locked scripts do not make themselves (never reads the test split).

    cd abr_v2 && python ../pipeline/preflight3.py sealed <candidate.json> run|confirm   # before sealed_eval3.py
    cd abr_v2 && python ../pipeline/preflight3.py dev <candidate.json> <tag>            # before p3.py score

Added after the audit of the learned-policy pipeline (LEDGER, PREREG3 audit note). The checked scripts are
locked by PREREG3.lock, so the checks live here and the procedure (LEDGER) is to run this first and stop on
any refusal. Exit status 1 with a REFUSED line on failure, 0 with OK lines otherwise.

sealed (before sealed_eval3.py log/run/confirm):
1. every file hashed in PREREG3.lock matches;
2. the candidate verifies (checkpoint hashes) and has the N_SEEDS seeds gate3 averages, and the working
   directory is abr_v2: checkpoints are hash-checked under abr_v2 but loaded relative to the working directory,
   so run from elsewhere the sealed run would fail after building the test split (or load other files);
3. itu_p1203 imports, and on SMOKE_WINDOWS Puffer DEV windows every one of the 14 metrics is finite for the
   candidate's seeds and the best baseline (a missing package would otherwise make P.1203 NaN, which the
   bootstrap reports as p = 1e-4, and the one sealed run would end in a FAIL instead of a refusal);
4. no partial sealed file is left from an interrupted run (its rows would be resumed without a record);
5. confirm: the run result exists and no confirm result exists yet (confirm is made once, right after run).
dev (before p3.py score): the tag directory is new, since p3.run resumes rows by window position only.
"""
from __future__ import annotations

import json
import math
import sys
import tempfile
from pathlib import Path

from common import ABR, N_SEEDS, PIPE, load_json, sha256_file, verify_candidate

SMOKE_WINDOWS = 8
BEST = "mpc"


def refuse(msg: str) -> None:
    raise SystemExit(f"REFUSED: {msg}")


def check_lock() -> None:
    lock = load_json(PIPE / "PREREG3.lock")
    for f, h in lock["sha256"].items():
        if sha256_file(PIPE / f) != h:
            refuse(f"pipeline/{f} differs from PREREG3.lock")
    print("OK  PREREG3.lock hashes match")


def check_cwd() -> None:
    if Path.cwd().resolve() != ABR.resolve():
        refuse(f"run from {ABR} (cd abr_v2 && python ../pipeline/...), where the checkpoints are loaded from")


def check_candidate(cand: dict) -> None:
    check_cwd()
    verify_candidate(cand)
    if len(cand["seeds"]) != N_SEEDS:
        refuse(f"the candidate has {len(cand['seeds'])} seeds; gate3 averages {N_SEEDS}")
    print(f"OK  candidate {cand['name']}: {N_SEEDS} seeds, checkpoint hashes verified")


def check_metrics(cand: dict) -> None:
    try:
        import itu_p1203  # noqa: F401
    except ImportError:
        refuse("itu_p1203 is not importable; P.1203 (metric 4) would be NaN")
    import puffer
    from p3 import run
    params = load_json(PIPE / "dev_runs" / "p3" / "tune" / "baseline_params.json")["baseline_params"]
    wins = sorted(puffer.load("dev"), key=lambda w: w.name)[:SMOKE_WINDOWS]
    with tempfile.TemporaryDirectory() as d:
        rows = run(wins, {"kind": "score", "params": params, "seeds": cand["seeds"]}, Path(d) / "partial.jsonl")
    bad = [(r["name"], pol, k) for r in rows for pol, m in r["m"].items()
           if pol == BEST or pol.startswith("ml_s") for k, v in m.items() if not math.isfinite(v)]
    if bad:
        refuse(f"non-finite metrics on dev windows, e.g. {bad[:5]}")
    print(f"OK  itu_p1203 present; all 14 metrics finite on {len(wins)} dev windows for {BEST} and every seed")


def check_sealed_state(mode: str) -> None:
    import puffer
    for m in ("run", "confirm"):
        if (puffer.CACHE / f"sealed_{m}.jsonl").exists():
            refuse(f"a partial sealed_{m}.jsonl exists (an interrupted sealed run); log it before anything else")
    looks = PIPE / "TEST_LOOKS.jsonl"
    mine = [json.loads(x) for x in looks.read_text().splitlines() if x.strip()] if looks.exists() else []
    runs = [x for x in mine if x.get("prereg") == "PREREG3" and x.get("event") == "result"]
    if mode == "confirm":
        if not any(r["kind"] == "run" for r in runs):
            refuse("confirm only follows the run")
        if any(r["kind"] == "confirm" for r in runs):
            refuse("the PREREG3 confirm has already been made (once only)")
    print(f"OK  sealed state allows {mode}")


def main() -> None:
    if len(sys.argv) != 4 or sys.argv[1] not in ("sealed", "dev"):
        raise SystemExit(__doc__)
    what, path, arg = sys.argv[1:]
    cand = load_json(path)
    if what == "dev":
        out = PIPE / "dev_runs" / "p3" / arg
        if out.exists():
            refuse(f"{out} exists; score each candidate under a new tag")
        check_cwd()
        verify_candidate(cand)
        print(f"OK  tag {arg} is new; candidate {cand['name']} verified")
        return
    if arg not in ("run", "confirm"):
        raise SystemExit(__doc__)
    check_lock()
    check_candidate(cand)
    check_sealed_state(arg)
    check_metrics(cand)
    print("PREFLIGHT PASSED")


if __name__ == "__main__":
    main()
