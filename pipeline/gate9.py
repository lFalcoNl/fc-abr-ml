#!/usr/bin/env python3
"""PREREG9 gate: the single confirmation look (confirm9) and the single sealed test (test9) of the frozen R9
candidate under Part B's full target (pipeline/ml8.target, 288 tests).

    python pipeline/gate9.py log confirm9          # append the look to TEST_LOOKS.jsonl; commit and push it
    cd abr_v2 && python ../pipeline/gate9.py run confirm9
    python pipeline/gate9.py log test9             # only after a committed confirm9 PASS
    cd abr_v2 && python ../pipeline/gate9.py run test9

``run`` refuses unless every earlier lock and PREREG9.lock match; a look of this kind is logged for the frozen
candidate (p9_specs/final9.json, by sha256) in the COMMITTED TEST_LOOKS.jsonl and no PREREG9 result of this kind
exists; and, for test9, a committed confirm9 PASS of the same candidate exists. It then builds the split (PREREG4's
trace rule via puffer6, the days and window counts of WEEKS), plays the candidate's 5 seeds (with their own
abandonment rule) and the frozen comparators (rule A1) on every window (r9.play; rows resumable after a crash, never
inspected before the result), scores ml8.target with bootstrap seed 9900 (the result) and 9901 (reported), and appends
the result to TEST_LOOKS.jsonl.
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
CANDIDATE = PIPE / "p9_specs" / "final9.json"
WEEKS = {"confirm9": (dt.date(2023, 5, 1), 1500), "test9": (dt.date(2024, 6, 1), 3000)}   # draw9.py; PREREG9 section 2
SEEDS = (9900, 9901)
PREREG = "PREREG9"
LOCKS = ("lock6.py", "lock7.py", "lock8.py", "lock8d.py", "lock9.py")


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
    test9, a passed confirm9 of the same candidate)."""
    if kind not in WEEKS:
        raise SystemExit(f"unknown look {kind!r}")
    if not any(e["event"] == "logged" and e["kind"] == kind and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit(f"no committed {kind} look logged for this candidate: refusing")
    if any(e["event"] == "result" and e["kind"] == kind for e in looks):
        raise SystemExit(f"a {PREREG} {kind} result already exists: one run only")
    if kind == "test9" and not any(e["event"] == "result" and e["kind"] == "confirm9" and e["PASS"]
                                   and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit("test9 runs only after a committed confirm9 PASS of the same candidate: refusing")


def cmd_log(kind: str) -> None:
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "logged", "kind": kind, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": _sha(CANDIDATE), "lock_sha256": _sha(PIPE / "PREREG9.lock"),
                             "utc": _now()}) + "\n")
    print(f"logged the {kind} look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def candidate_specs() -> dict[str, Any]:
    """The frozen candidate as r9 specs (each seed with its abandonment rule and trigger network)."""
    import specs8
    c = json.loads(CANDIDATE.read_text())
    rule = (c["abandon"]["rule"], tuple(c["abandon"]["args"]))
    nets = c["abandon"]["nets"]
    spec = {k: v for k, v in c.items() if k != "abandon"}
    return {k: {**v, "abandon": rule, "abandon_net": nets[int(k.rsplit("_s", 1)[1])]}
            for k, v in specs8.ml(spec).items()}


def cmd_run(kind: str) -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    for lock in LOCKS:
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    h = _sha(CANDIDATE)
    check_looks(_committed_looks(), kind, h)
    import ml8
    import puffer6
    import r9
    import specs8
    from puffer4 import CACHE
    r9.SEALED[kind] = WEEKS[kind]                             # after every check; forked workers inherit it
    if not (CACHE / f"windows6_{kind}.npz").exists():
        puffer6.FIRST_DAY[kind], puffer6.KEEP6[kind] = WEEKS[kind]
        puffer6.SEALED_OK = True
        puffer6.build(kind)
    n = WEEKS[kind][1]
    comps = specs8.comparators()
    ml = candidate_specs()
    out = PIPE / "p9_runs" / "sealed9"
    rows = r9.play(kind, list(range(n)), {**comps, **ml}, out / f"{kind}_rows.jsonl")
    rows = [{"name": r["name"], "m": {k: r["m"][k] for k in [*comps, *ml]}} for r in rows]
    res = {s: ml8.target(rows, seed=s) for s in SEEDS}
    main, second = res[SEEDS[0]], res[SEEDS[1]]
    passed, of = r9.count(main)
    result = {"kind": kind, "candidate_file_sha256": h, "n_windows": len(rows), "target": main, "passed": passed,
              "of": of, "second_seed_PASS": second["PASS"]}
    (out / f"{kind}_result.json").write_text(json.dumps(result, indent=1))
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "result", "kind": kind, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": h, "PASS": bool(main["PASS"]), "passed": passed, "of": of,
                             "second_seed_PASS": bool(second["PASS"]), "n_windows": len(rows), "utc": _now()}) + "\n")
    print(json.dumps({"kind": kind, "PASS": main["PASS"], "passed": passed, "of": of,
                      "second_seed_PASS": second["PASS"]}))


def main() -> None:
    if len(sys.argv) == 3 and sys.argv[1] in ("log", "run") and sys.argv[2] in WEEKS:
        (cmd_log if sys.argv[1] == "log" else cmd_run)(sys.argv[2])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
