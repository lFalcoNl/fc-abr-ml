#!/usr/bin/env python3
"""Write or check RP10.lock: sha256 of PREREG_RP10.md, the R11 harness copy, the candidate r11c and RP9's locked set.

    python pipeline/lock_rp10.py write <reason>     # (re)lock; the reason and changed files go to LEDGER.jsonl
    python pipeline/lock_rp10.py check              # exit 1 if any locked file differs (gate_rp10 calls it)

RP9's locked set is included unchanged (with the media digest), and RP9.lock itself is locked. RP10 adds its protocol,
the draw of its week, its claim (RP9's tests at RP10's look sizes), its gate and its tests, the real-player harness copy realplayer11/ (RP9's harness with the
R11 rule port and the check log; the check log stays off in RP10), R11's rule (abr.eval.abandon11) with its parity
tests and runner, and the candidate spec r11c.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock_rp9

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "RP10.lock"
LEDGER = REPO / "pipeline" / "LEDGER.jsonl"
NEW = ["pipeline/PREREG_RP10.md", "pipeline/RP9.lock", "pipeline/lock_rp10.py", "pipeline/gate_rp10.py",
       "pipeline/test_gate_rp10.py", "pipeline/claim_rp10.py", "pipeline/draw_rp10.py", "pipeline/p11_runs/draw_rp10.json",
       "realplayer11/control.py", "realplayer11/harness.py", "realplayer11/server.py", "realplayer11/session.py",
       "realplayer11/decider.py", "realplayer11/player.html", "realplayer11/play.py",
       "realplayer11/tests/test_abandon11_parity.py",
       "pipeline/p11_specs/cand_r11c.json", "pipeline/r11.py", "abr_v2/src/abr/eval/abandon11.py"]


def files() -> list[str]:
    base = lock_rp9.files()
    return base + [f for f in NEW if f not in base]


def digest() -> dict[str, str]:
    return {**{f: hashlib.sha256((REPO / f).read_bytes()).hexdigest() for f in files()},
            "realplayer/media/*": lock_rp9.media_digest()}


def main() -> None:
    if sys.argv[1:2] == ["write"] and len(sys.argv) >= 3:
        old = json.loads(LOCK.read_text()) if LOCK.exists() else None
        new = {"utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "sha256": digest()}
        LOCK.write_text(json.dumps(new, indent=1) + "\n")
        lock_hash = hashlib.sha256(LOCK.read_bytes()).hexdigest()
        changed = sorted(k for k in new["sha256"] if not old or old["sha256"].get(k) != new["sha256"][k])
        with LEDGER.open("a") as fh:
            fh.write(json.dumps({"event": "lock", "prereg": "RP10", "utc": new["utc"], "reason": " ".join(sys.argv[2:]),
                                 "lock_sha256": lock_hash, "changed": changed}) + "\n")
        print(f"RP10.lock written ({lock_hash[:12]}); {len(new['sha256'])} files; changed: {len(changed)}")
    elif sys.argv[1:2] == ["check"]:
        if not LOCK.exists():
            print("RP10.lock missing")
            raise SystemExit(1)
        locked, now = json.loads(LOCK.read_text())["sha256"], digest()
        bad = sorted(k for k in set(locked) | set(now) if locked.get(k) != now.get(k))
        if bad:
            print(f"RP10.lock MISMATCH: {bad}")
            raise SystemExit(1)
        print("RP10.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
