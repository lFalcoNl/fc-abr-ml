#!/usr/bin/env python3
"""Write or check S11.lock: sha256 of PREREG_S11.md, its draw and gate, and RP10's locked set (which already holds
the candidate r11c, r9/r10/r11 runners, ml8, specs8, physics v5 and puffer6).

    python pipeline/lock_s11.py write <reason>
    python pipeline/lock_s11.py check              # exit 1 if any locked file differs (gate_s11 calls it)
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock_rp10

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "S11.lock"
LEDGER = REPO / "pipeline" / "LEDGER.jsonl"
NEW = ["pipeline/PREREG_S11.md", "pipeline/RP10.lock", "pipeline/lock_s11.py", "pipeline/gate_s11.py",
       "pipeline/draw_s11.py", "pipeline/p11_runs/draw_s11.json"]


def files() -> list[str]:
    base = lock_rp10.files()
    return base + [f for f in NEW if f not in base]


def digest() -> dict[str, str]:
    return {**{f: hashlib.sha256((REPO / f).read_bytes()).hexdigest() for f in files()},
            "realplayer/media/*": lock_rp10.lock_rp9.media_digest()}


def main() -> None:
    if sys.argv[1:2] == ["write"] and len(sys.argv) >= 3:
        old = json.loads(LOCK.read_text()) if LOCK.exists() else None
        new = {"utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "sha256": digest()}
        LOCK.write_text(json.dumps(new, indent=1) + "\n")
        h = hashlib.sha256(LOCK.read_bytes()).hexdigest()
        changed = sorted(k for k in new["sha256"] if not old or old["sha256"].get(k) != new["sha256"][k])
        with LEDGER.open("a") as fh:
            fh.write(json.dumps({"event": "lock", "prereg": "PREREG_S11", "utc": new["utc"],
                                 "reason": " ".join(sys.argv[2:]), "lock_sha256": h, "changed": changed}) + "\n")
        print(f"S11.lock written ({h[:12]}); {len(new['sha256'])} files; changed: {len(changed)}")
    elif sys.argv[1:2] == ["check"]:
        if not LOCK.exists():
            print("S11.lock missing")
            raise SystemExit(1)
        locked, now = json.loads(LOCK.read_text())["sha256"], digest()
        bad = sorted(k for k in set(locked) | set(now) if locked.get(k) != now.get(k))
        if bad:
            print(f"S11.lock MISMATCH: {bad}")
            raise SystemExit(1)
        print("S11.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
