#!/usr/bin/env python3
"""PREREG8D gate: the single sealed test8 look of the frozen candidate under claim8d.

    python pipeline/gate8d.py log test8           # append the look to TEST_LOOKS.jsonl; commit and push it
    cd abr_v2 && python ../pipeline/gate8d.py run test8

``run`` refuses unless:
- PREREG6.lock, PREREG7.lock, PREREG8C.lock and PREREG8D.lock all match;
- the candidate file is PREREG8C's frozen final8c.json unchanged (by sha256);
- the committed TEST_LOOKS.jsonl holds PREREG8C's confirm8 result (the FAIL this pre-registration follows) and no
  PREREG8C test8 look, a PREREG8D test8 look logged for the candidate, and no PREREG8D result.
It then builds test8 (Puffer 2024-01-01..07, the first 3000 windows in hash order, PREREG4's trace rule via puffer8),
plays the candidate's 5 seeds and the frozen comparators on every window (ml8.play; rows resumable after a crash,
never inspected before the result), scores claim8d with bootstrap seed 8810 (the result) and 8811 (a second seed,
reported) and appends the result to TEST_LOOKS.jsonl.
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
CANDIDATE_SHA256 = "48b44dc599478aa97c237f643d0ae69d4963e3151ee045489e834a4f9ff6cb92"   # PREREG8C's frozen candidate
KIND = "test8"
SEEDS = (8810, 8811)
PREREG = "PREREG8D"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [json.loads(x) for x in out.splitlines() if x.strip()]


def check_looks(looks: list[dict[str, Any]], h: str) -> None:
    """Raise SystemExit unless the test8 look may run now for the candidate hash ``h``."""
    if h != CANDIDATE_SHA256:
        raise SystemExit("the candidate file is not PREREG8C's frozen final8c.json: refusing")
    c8 = [e for e in looks if e.get("prereg") == "PREREG8C"]
    if not any(e["event"] == "result" and e["kind"] == "confirm8" and not e["PASS"] for e in c8):
        raise SystemExit("PREREG8C's confirm8 FAIL, which this pre-registration follows, is not committed: refusing")
    if any(e["kind"] == KIND for e in c8):
        raise SystemExit("PREREG8C has a test8 look: test8 is not unread")
    d8 = [e for e in looks if e.get("prereg") == PREREG]
    if not any(e["event"] == "logged" and e["kind"] == KIND and e["candidate_file_sha256"] == h for e in d8):
        raise SystemExit("no committed PREREG8D test8 look logged for this candidate: refusing")
    if any(e["event"] == "result" for e in d8):
        raise SystemExit("a PREREG8D result already exists: one run only")


def cmd_log() -> None:
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "logged", "kind": KIND, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": _sha(CANDIDATE), "lock_sha256": _sha(PIPE / "PREREG8D.lock"),
                             "utc": _now()}) + "\n")
    print("logged the test8 look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def cmd_run() -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    for lock in ("lock6.py", "lock7.py", "lock8.py", "lock8d.py"):
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    h = _sha(CANDIDATE)
    check_looks(_committed_looks(), h)
    import ml8
    import puffer8
    import specs8
    from claim8d import claim
    puffer8.SEALED_OK = True                                   # after every check; forked workers inherit it
    from puffer4 import CACHE
    if not (CACHE / f"windows6_{KIND}.npz").exists():
        puffer8.build(KIND)
    n = puffer8.KEEP[KIND]
    comps = specs8.comparators()
    ml = specs8.ml(json.loads(CANDIDATE.read_text()))
    out = PIPE / "p8_runs" / "sealed8"
    rows = ml8.play(KIND, list(range(n)), {**comps, **ml}, out / f"{KIND}_rows.jsonl")
    rows = [{"name": r["name"], "m": {k: r["m"][k] for k in [*comps, *ml]}} for r in rows]
    res = {s: claim(rows, seed=s) for s in SEEDS}
    main, second = res[SEEDS[0]], res[SEEDS[1]]
    result = {"kind": KIND, "prereg": PREREG, "candidate_file_sha256": h, "n_windows": len(rows), "claim": main,
              "second_seed_PASS": second["PASS"]}
    (out / f"{KIND}_result.json").write_text(json.dumps(result, indent=1))
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "result", "kind": KIND, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": h, "PASS": bool(main["PASS"]), "passed": main["passed"],
                             "of": main["of"], "second_seed_PASS": bool(second["PASS"]), "n_windows": len(rows),
                             "utc": _now()}) + "\n")
    print(json.dumps({"kind": KIND, "PASS": main["PASS"], "passed": main["passed"], "of": main["of"],
                      "second_seed_PASS": second["PASS"]}))


def main() -> None:
    if len(sys.argv) == 3 and sys.argv[2] == KIND and sys.argv[1] in ("log", "run"):
        (cmd_log if sys.argv[1] == "log" else cmd_run)()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
