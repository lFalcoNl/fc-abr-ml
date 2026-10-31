#!/usr/bin/env python3
"""Write or check R13.lock: sha256 of PREREG_R13.md, R13_DESIGN.md, the R13 code, models and tables (Fugu's TTP, the
SSIM table, the TCP statistics), the candidate, the real-player harness realplayer13, the draw and the gate, on top of
S11's locked set (which holds RP10's: r11c, the r9/r10/r11 runners, ml8, specs8, physics v5, puffer6, the media).

    python pipeline/lock_r13.py write <reason>
    python pipeline/lock_r13.py check              # exit 1 if any locked file differs (gate_r13 calls it)
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock_s11

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "R13.lock"
LEDGER = REPO / "pipeline" / "LEDGER.jsonl"
NEW = ["pipeline/PREREG_R13.md", "pipeline/R13_DESIGN.md", "pipeline/S11.lock", "pipeline/lock_r13.py",
       "pipeline/gate_r13.py", "pipeline/draw_r13.py", "pipeline/claim13.py", "pipeline/specs13.py",
       "pipeline/cand13.py", "pipeline/metrics13.py", "pipeline/r13.py", "pipeline/puffer13.py",
       "pipeline/fugu13_train.py", "pipeline/ssim13.py", "pipeline/p13/fugu_ttp.json", "pipeline/p13/ssim_ladder.json",
       "pipeline/p13/tcp_stats.json", "abr_v2/src/abr/policy/fugu13.py", "pipeline/tests13/test_fugu13.py"]
CAND_SPECS = "pipeline/p13_specs"
HARNESS = "realplayer13"


def files() -> list[str]:
    base = lock_s11.files()
    extra = list(NEW)
    extra += sorted(str(p.relative_to(REPO)) for p in (REPO / CAND_SPECS).glob("*.json"))
    extra += sorted(str(p.relative_to(REPO)) for p in (REPO / HARNESS).rglob("*")
                    if p.is_file() and "__pycache__" not in p.parts and "runs" not in p.parts)
    return base + [f for f in extra if f not in base]


def digest() -> dict[str, str]:
    return {**{f: hashlib.sha256((REPO / f).read_bytes()).hexdigest() for f in files()},
            "realplayer/media/*": lock_s11.lock_rp10.lock_rp9.media_digest()}


def main() -> None:
    if sys.argv[1:2] == ["write"] and len(sys.argv) >= 3:
        old = json.loads(LOCK.read_text()) if LOCK.exists() else None
        new = {"utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "sha256": digest()}
        LOCK.write_text(json.dumps(new, indent=1) + "\n")
        h = hashlib.sha256(LOCK.read_bytes()).hexdigest()
        changed = sorted(k for k in new["sha256"] if not old or old["sha256"].get(k) != new["sha256"][k])
        with LEDGER.open("a") as fh:
            fh.write(json.dumps({"event": "lock", "prereg": "PREREG_R13", "utc": new["utc"],
                                 "reason": " ".join(sys.argv[2:]), "lock_sha256": h, "changed": changed}) + "\n")
        print(f"R13.lock written ({h[:12]}); {len(new['sha256'])} files; changed: {len(changed)}")
    elif sys.argv[1:2] == ["check"]:
        if not LOCK.exists():
            print("R13.lock missing")
            raise SystemExit(1)
        locked, now = json.loads(LOCK.read_text())["sha256"], digest()
        bad = sorted(k for k in set(locked) | set(now) if locked.get(k) != now.get(k))
        if bad:
            print(f"R13.lock MISMATCH: {bad}")
            raise SystemExit(1)
        print("R13.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
