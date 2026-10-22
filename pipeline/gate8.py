#!/usr/bin/env python3
"""PREREG8 Part C gate: the single confirmation look (confirm8) and the single sealed test (test8) of the frozen
candidate under claim8c.

    python pipeline/gate8.py log confirm8          # append the look to TEST_LOOKS.jsonl; commit and push it
    cd abr_v2 && python ../pipeline/gate8.py run confirm8
    python pipeline/gate8.py log test8             # only after a committed confirm8 PASS
    cd abr_v2 && python ../pipeline/gate8.py run test8

``run`` refuses unless:
- PREREG6.lock, PREREG7.lock and PREREG8C.lock all match (no file a sealed result used, or this look uses, changed);
- a look of this kind for the frozen candidate (p8_specs/final8c.json, by sha256) is logged in the COMMITTED
  TEST_LOOKS.jsonl and no PREREG8C result of this kind exists;
- for test8, a committed confirm8 result of the same candidate passed.
It then builds the split (PREREG4's trace rule, puffer8), plays the candidate's 5 seeds and the frozen comparators on
every window (ml8.play; rows resumable after a crash, never inspected before the result), scores claim8c with
bootstrap seed 8800 (the result) and 8801 (a second seed, reported) and appends the result to TEST_LOOKS.jsonl.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
LOOKS = PIPE / "TEST_LOOKS.jsonl"
CANDIDATE = PIPE / "p8_specs" / "final8c.json"
KINDS = ("confirm8", "test8")
SEEDS = (8800, 8801)
PREREG = "PREREG8C"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == PREREG]


def check_looks(looks: list[dict[str, Any]], kind: str, h: str) -> None:
    """Raise SystemExit unless one logged, unused look of ``kind`` exists for the candidate hash ``h`` (and, for
    test8, a passed confirm8 of the same candidate)."""
    if kind not in KINDS:
        raise SystemExit(f"unknown look {kind!r}")
    if not any(e["event"] == "logged" and e["kind"] == kind and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit(f"no committed {kind} look logged for this candidate: refusing")
    if any(e["event"] == "result" and e["kind"] == kind for e in looks):
        raise SystemExit(f"a {PREREG} {kind} result already exists: one run only")
    if kind == "test8" and not any(e["event"] == "result" and e["kind"] == "confirm8" and e["PASS"]
                                   and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit("test8 runs only after a committed confirm8 PASS of the same candidate: refusing")


def cmd_log(kind: str) -> None:
    if kind not in KINDS:
        raise SystemExit(__doc__)
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "logged", "kind": kind, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": _sha(CANDIDATE), "lock_sha256": _sha(PIPE / "PREREG8C.lock"),
                             "utc": _now()}) + "\n")
    print(f"logged the {kind} look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def cmd_run(kind: str) -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    for lock in ("lock6.py", "lock7.py", "lock8.py"):
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    h = _sha(CANDIDATE)
    check_looks(_committed_looks(), kind, h)
    import ml8
    import puffer8
    import specs8
    from claim8c import claim
    puffer8.SEALED_OK = True                                   # after every check; forked workers inherit it
    from puffer4 import CACHE
    if not (CACHE / f"windows6_{kind}.npz").exists():
        puffer8.build(kind)
    n = puffer8.KEEP[kind]
    comps = specs8.comparators()
    ml = specs8.ml(json.loads(CANDIDATE.read_text()))
    out = PIPE / "p8_runs" / "sealed8"
    rows = ml8.play(kind, list(range(n)), {**comps, **ml}, out / f"{kind}_rows.jsonl")
    rows = [{"name": r["name"], "m": {k: r["m"][k] for k in [*comps, *ml]}} for r in rows]
    res = {s: claim(rows, seed=s) for s in SEEDS}
    main, second = res[SEEDS[0]], res[SEEDS[1]]
    result = {"kind": kind, "candidate_file_sha256": h, "n_windows": len(rows), "claim": main,
              "second_seed_PASS": second["PASS"]}
    (out / f"{kind}_result.json").write_text(json.dumps(result, indent=1))
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "result", "kind": kind, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": h, "PASS": bool(main["PASS"]), "passed": main["passed"],
                             "of": main["of"], "second_seed_PASS": bool(second["PASS"]), "n_windows": len(rows),
                             "utc": _now()}) + "\n")
    print(json.dumps({"kind": kind, "PASS": main["PASS"], "passed": main["passed"], "of": main["of"],
                      "second_seed_PASS": second["PASS"]}))


def main() -> None:
    if len(sys.argv) == 3 and sys.argv[1] in ("log", "run") and sys.argv[2] in KINDS:
        (cmd_log if sys.argv[1] == "log" else cmd_run)(sys.argv[2])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
