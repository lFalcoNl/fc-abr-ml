#!/usr/bin/env python3
"""Write or check PREREG4.lock: sha256 of PREREG4.md and every file its scoring, training and statistics use.

    python pipeline/lock4.py write <reason>     # (re)lock; the reason and old/new hashes go to LEDGER4.jsonl
    python pipeline/lock4.py check              # exit 1 if any locked file differs (gate4 / sealed_eval4 call it)
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "PREREG4.lock"
LEDGER = REPO / "pipeline" / "LEDGER4.jsonl"
FILES = [
    "pipeline/PREREG4.md", "pipeline/puffer4.py", "pipeline/p4.py", "pipeline/metrics3.py", "pipeline/common.py",
    "pipeline/puffer.py", "pipeline/ttp4_train.py", "pipeline/pensieve4_train.py", "pipeline/lock4.py",
    "analysis_nistall/fugu_train.py", "analysis_nistall/AMENDMENT_FUGU.md",
    "abr_v2/src/abr/eval/simulator.py", "abr_v2/src/abr/eval/metrics.py", "abr_v2/src/abr/eval/extra_metrics.py",
    "abr_v2/src/abr/eval/clustered.py", "abr_v2/src/abr/policy/base.py", "abr_v2/src/abr/policy/classics.py",
    "abr_v2/src/abr/policy/realworld.py", "abr_v2/src/abr/policy/ttp_mpc.py", "abr_v2/src/abr/policy/pensieve.py",
    "abr_v2/src/abr/training/pensieve_rl.py", "abr_v2/src/abr/config.py",
    "abr_v2/tests/unit/test_physics_v4.py", "abr_v2/tests/unit/test_clustered.py",
]
EXTRA = REPO / "pipeline" / "PREREG4.lock.extra"     # files added by later phases (one path per line)


def files() -> list[str]:
    extra = [x.strip() for x in EXTRA.read_text().splitlines() if x.strip()] if EXTRA.exists() else []
    return FILES + [x for x in extra if x not in FILES]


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
        print(f"PREREG4.lock written ({lock_hash[:12]}); changed: {changed}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("PREREG4.lock MISMATCH:", bad)
            sys.exit(1)
        print("PREREG4.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
