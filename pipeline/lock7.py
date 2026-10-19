#!/usr/bin/env python3
"""Write or check PREREG7.lock: sha256 of PREREG7.md and every file the replication look depends on.

    python pipeline/lock7.py write <reason>     # (re)lock; the reason and changed files go to LEDGER7.jsonl
    python pipeline/lock7.py check              # exit 1 if any locked file differs (gate7 calls it)

PREREG6's whole locked set, the frozen candidate h1 and the frozen comparator settings are included unchanged, so
the replication is scored by exactly PREREG6's code. PREREG7 adds only its protocol, claim and gate.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock6

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "PREREG7.lock"
LEDGER = REPO / "pipeline" / "LEDGER7.jsonl"
NEW = ["pipeline/PREREG7.md", "pipeline/lock7.py", "pipeline/gate7.py", "pipeline/claim7.py",
       "pipeline/test_gate7.py"]
DROP: set[str] = set()


def files() -> list[str]:
    base = [f for f in lock6.files() if f not in DROP] + ["pipeline/candidates6/h1.json", "pipeline/p6_runs/comparators6.json"]
    return base + [f for f in NEW if f not in base]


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
            fh.write(json.dumps({"utc": new["utc"], "event": "lock", "reason": " ".join(sys.argv[2:]),
                                 "lock_sha256": lock_hash, "changed": changed}) + "\n")
        print(f"PREREG7.lock written ({lock_hash[:12]}); changed: {changed}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("PREREG7.lock MISMATCH:", bad)
            sys.exit(1)
        print("PREREG7.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
