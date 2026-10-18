#!/usr/bin/env python3
"""Write or check PREREG6.lock: sha256 of PREREG6.md and every file its scoring, training and statistics use.

    python pipeline/lock6.py write <reason>     # (re)lock; the reason and changed files go to LEDGER6.jsonl
    python pipeline/lock6.py check              # exit 1 if any locked file differs (gate6 calls it)

PREREG5's locked set (simulator, metrics, comparators, statistics) is included unchanged, so PREREG6 is scored by
the same evaluation code. PREREG6 adds its protocol, controller, forecaster, runner, window builder and gate.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock5

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "PREREG6.lock"
LEDGER = REPO / "pipeline" / "LEDGER6.jsonl"
NEW = ["pipeline/PREREG6.md", "pipeline/lock6.py", "pipeline/gate6.py", "pipeline/ml6.py", "pipeline/puffer6.py",
       "pipeline/ttp6_train.py", "pipeline/ml6_ttp.py", "pipeline/claim6.py", "pipeline/test_claim6.py",
       "pipeline/test_gate6.py", "abr_v2/src/abr/policy/rcabr6.py",
       "abr_v2/src/abr/training/capacity6.py", "abr_v2/tests/unit/test_rcabr6.py"]
DROP = {"pipeline/PREREG5.md", "pipeline/lock5.py", "pipeline/gate5.py", "pipeline/test_gate5.py"}


def files() -> list[str]:
    base = [f for f in lock5.files() if f not in DROP]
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
        print(f"PREREG6.lock written ({lock_hash[:12]}); changed: {changed}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("PREREG6.lock MISMATCH:", bad)
            sys.exit(1)
        print("PREREG6.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
