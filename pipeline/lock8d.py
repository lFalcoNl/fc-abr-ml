#!/usr/bin/env python3
"""Write or check PREREG8D.lock: sha256 of PREREG8D.md and every file the test8 look depends on.

    python pipeline/lock8d.py write <reason>    # (re)lock; the reason and changed files go to LEDGER.jsonl
    python pipeline/lock8d.py check             # exit 1 if any locked file differs (gate8d calls it)

PREREG8C's locked set is included unchanged (the same candidate, comparators, checkpoints and scoring code), so
test8 is scored exactly as confirm8 was. PREREG8D adds only its protocol, claim (claim8d) and gate.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock8

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "PREREG8D.lock"
LEDGER = REPO / "pipeline" / "LEDGER.jsonl"
NEW = ["pipeline/PREREG8D.md", "pipeline/PREREG8C.lock", "pipeline/lock8d.py", "pipeline/gate8d.py",
       "pipeline/test_gate8d.py", "pipeline/claim8d.py"]


def files() -> list[str]:
    base = lock8.files()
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
            entry = {"event": "lock", "prereg": "PREREG8D", "utc": new["utc"], "reason": " ".join(sys.argv[2:]),
                     "lock_sha256": lock_hash, "changed": changed}
            fh.write(json.dumps(entry) + "\n")
        print(f"PREREG8D.lock written ({lock_hash[:12]}); {len(new['sha256'])} files; changed: {len(changed)}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("PREREG8D.lock MISMATCH:", bad)
            sys.exit(1)
        print("PREREG8D.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
