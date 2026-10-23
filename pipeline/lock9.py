#!/usr/bin/env python3
"""Write or check PREREG9.lock: sha256 of PREREG9.md and every file the PREREG9 looks depend on.

    python pipeline/lock9.py write <reason>     # (re)lock; the reason and changed files go to LEDGER.jsonl
    python pipeline/lock9.py check              # exit 1 if any locked file differs (gate9 calls it)

PREREG8D's locked set is included unchanged (simulator, rule A1, metrics, statistics, comparators and their
checkpoints, RC-ABR 9, the stall classifier). PREREG9 adds its protocol, the draw of its weeks and its gate, the
research step's runner, abandonment rules and controller (r9.py, abr.eval.abandon9, abr.policy.rcabr10) with their
tests, the frozen candidate and every checkpoint it loads.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock8d

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "PREREG9.lock"
LEDGER = REPO / "pipeline" / "LEDGER.jsonl"
CANDIDATE = "pipeline/p9_specs/final9.json"
NEW = ["pipeline/PREREG9.md", "pipeline/PREREG8D.lock", "pipeline/lock9.py", "pipeline/gate9.py",
       "pipeline/test_gate9.py", "pipeline/draw9.py", "pipeline/p9_runs/draw9.json", "pipeline/r9.py",
       "pipeline/abandonnet9.py", "abr_v2/src/abr/eval/abandon9.py", "abr_v2/tests/unit/test_abandon9.py",
       "abr_v2/src/abr/policy/rcabr10.py", "abr_v2/tests/unit/test_rcabr10.py", CANDIDATE]


def models() -> list[str]:
    """Every checkpoint the frozen candidate loads (the comparators' are in PREREG8D's set)."""
    cand = json.loads((REPO / CANDIDATE).read_text())
    paths = {s[k] for s in cand["seeds"] for k in ("net_path", "ttp_net", "stall_net")}
    return sorted(paths | set(cand["abandon"]["nets"]))


def files() -> list[str]:
    base = lock8d.files()
    return base + [f for f in NEW + models() if f not in base]


def digest() -> dict[str, str]:
    return {f: hashlib.sha256((REPO / f).read_bytes()).hexdigest() for f in files()}


def main() -> None:
    if sys.argv[1:2] == ["write"] and len(sys.argv) >= 3:
        old = json.loads(LOCK.read_text()) if LOCK.exists() else None
        new = {"utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "sha256": digest()}
        LOCK.write_text(json.dumps(new, indent=1) + "\n")
        lock_hash = hashlib.sha256(LOCK.read_bytes()).hexdigest()
        changed = sorted(k for k in new["sha256"] if not old or old["sha256"].get(k) != new["sha256"][k])
        with LEDGER.open("a") as fh:
            entry = {"event": "lock", "prereg": "PREREG9", "utc": new["utc"], "reason": " ".join(sys.argv[2:]),
                     "lock_sha256": lock_hash, "changed": changed}
            fh.write(json.dumps(entry) + "\n")
        print(f"PREREG9.lock written ({lock_hash[:12]}); {len(new['sha256'])} files; changed: {len(changed)}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("PREREG9.lock MISMATCH:", bad)
            sys.exit(1)
        print("PREREG9.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
