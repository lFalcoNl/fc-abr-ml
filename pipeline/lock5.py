#!/usr/bin/env python3
"""Write or check PREREG5.lock: sha256 of PREREG5.md and every file its scoring, training and statistics use.

    python pipeline/lock5.py write <reason>     # (re)lock; the reason and old/new hashes go to LEDGER5.jsonl
    python pipeline/lock5.py check              # exit 1 if any locked file differs (gate5 calls it)

The PREREG4 locked set (simulator, metrics, baselines, controller, statistics) is included unchanged, so PREREG5 is
scored by exactly the code that PREREG4 was; PREREG5 adds its own protocol, claim, split builder, controller and gate.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock4

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "PREREG5.lock"
LEDGER = REPO / "pipeline" / "LEDGER5.jsonl"
NEW = ["pipeline/PREREG5.md", "pipeline/lock5.py", "pipeline/puffer5.py", "pipeline/claim5.py", "pipeline/ml5.py",
       "pipeline/gate5.py", "pipeline/startup_fairness.py", "pipeline/test_claim5.py", "pipeline/test_gate5.py",
       "abr_v2/src/abr/policy/rcabr5.py", "abr_v2/tests/unit/test_rcabr5.py"]
DROP = {"pipeline/PREREG4.md", "pipeline/lock4.py"}          # PREREG4's own protocol text and lock tool are not inputs of PREREG5


def files() -> list[str]:
    base = [f for f in lock4.files() if f not in DROP]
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
        print(f"PREREG5.lock written ({lock_hash[:12]}); changed: {changed}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("PREREG5.lock MISMATCH:", bad)
            sys.exit(1)
        print("PREREG5.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
