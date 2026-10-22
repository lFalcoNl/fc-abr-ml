#!/usr/bin/env python3
"""Write or check PREREG8C.lock: sha256 of PREREG8C.md and every file the Part C looks depend on.

    python pipeline/lock8.py write <reason>     # (re)lock; the reason and changed files go to LEDGER.jsonl
    python pipeline/lock8.py check              # exit 1 if any locked file differs (gate8 calls it)

PREREG6's locked set (simulator, rule A1, metrics, statistics, the PREREG4-6 comparators' code) is included
unchanged. Part C adds its protocol, claim, gate and runner, the audit-fixed comparators and the RC-ABR 9 controller,
and every data file the looks read: the frozen candidate spec, the frozen comparator settings, and each model
checkpoint either one references.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock6

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "PREREG8C.lock"
LEDGER = REPO / "pipeline" / "LEDGER.jsonl"
CANDIDATE = "pipeline/p8_specs/final8c.json"
COMPARATORS = "pipeline/p8_runs/comparators8.json"
NEW = ["pipeline/PREREG8C.md", "pipeline/PREREG8_PLAN.md", "pipeline/lock8.py", "pipeline/gate8.py",
       "pipeline/test_gate8.py", "pipeline/claim8c.py", "pipeline/ml8.py", "pipeline/specs8.py", "pipeline/roster8.py",
       "pipeline/puffer8.py", "abr_v2/src/abr/policy/rcabr9.py", "abr_v2/src/abr/policy/stallnet.py",
       "abr_v2/src/abr/policy/comparators8.py", "abr_v2/tests/unit/test_rcabr9.py",
       "abr_v2/tests/unit/test_comparators8.py", CANDIDATE, COMPARATORS]
DROP = {"pipeline/PREREG6.md", "pipeline/lock6.py", "pipeline/gate6.py", "pipeline/test_gate6.py"}


def models() -> list[str]:
    """Every checkpoint the frozen candidate and the frozen comparators load."""
    sys.path.insert(0, str(REPO / "pipeline"))
    import specs8
    cand = json.loads((REPO / CANDIDATE).read_text())
    paths = {s[k] for s in cand["seeds"] for k in ("net_path", "ttp_net", "stall_net")}
    paths |= {c["net"] for c in specs8.comparators().values() if "net" in c}
    return sorted(paths)


def files() -> list[str]:
    base = [f for f in lock6.files() if f not in DROP]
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
            entry = {"event": "lock", "prereg": "PREREG8C", "utc": new["utc"], "reason": " ".join(sys.argv[2:]),
                     "lock_sha256": lock_hash, "changed": changed}
            fh.write(json.dumps(entry) + "\n")
        print(f"PREREG8C.lock written ({lock_hash[:12]}); {len(new['sha256'])} files; changed: {len(changed)}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("PREREG8C.lock MISMATCH:", bad)
            sys.exit(1)
        print("PREREG8C.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
