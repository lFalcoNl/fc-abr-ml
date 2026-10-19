#!/usr/bin/env python3
"""Write or check RP1.lock: sha256 of PREREG_RP1.md, the real-player harness, its media and the locked PREREG7 set.

    python pipeline/lock_rp1.py write <reason>     # (re)lock; the reason and changed files go to LEDGER_RP1.jsonl
    python pipeline/lock_rp1.py check              # exit 1 if any locked file differs (gate_rp1 calls it)

The media (realplayer/media, built by realplayer/media.py, not committed for its size) is locked as one digest
over every file's path and sha256, so the run plays exactly the media that was checked before the freeze.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock7

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "RP1.lock"
LEDGER = REPO / "pipeline" / "LEDGER_RP1.jsonl"
MEDIA = REPO / "realplayer" / "media"
NEW = ["pipeline/PREREG_RP1.md", "pipeline/lock_rp1.py", "pipeline/gate_rp1.py", "pipeline/claim_rp1.py",
       "pipeline/test_gate_rp1.py", "realplayer/control.py", "realplayer/harness.py", "realplayer/server.py",
       "realplayer/session.py", "realplayer/decider.py", "realplayer/player.html", "realplayer/play.py",
       "realplayer/media.py", "realplayer/tests/test_control_parity.py"]


def files() -> list[str]:
    base = lock7.files()
    return base + [f for f in NEW if f not in base]


def media_digest() -> str:
    h = hashlib.sha256()
    for p in sorted(MEDIA.rglob("*")):
        if p.is_file():
            h.update(f"{p.relative_to(MEDIA)} {hashlib.sha256(p.read_bytes()).hexdigest()}\n".encode())
    return h.hexdigest()


def digest() -> dict[str, str]:
    return {**{f: hashlib.sha256((REPO / f).read_bytes()).hexdigest() for f in files()},
            "realplayer/media/*": media_digest()}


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
        print(f"RP1.lock written ({lock_hash[:12]}); changed: {changed}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("RP1.lock MISMATCH:", bad)
            sys.exit(1)
        print("RP1.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
