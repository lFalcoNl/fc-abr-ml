#!/usr/bin/env python3
"""Write or check RP9.lock: sha256 of PREREG_RP9.md, the RP9 harness, the media and PREREG9's locked set.

    python pipeline/lock_rp9.py write <reason>     # (re)lock; the reason and changed files go to LEDGER.jsonl
    python pipeline/lock_rp9.py check              # exit 1 if any locked file differs (gate_rp9 calls it)

PREREG9's locked set is included unchanged (the frozen candidate, its checkpoints and rules, the comparators, the
simulator, the metrics and the statistics). RP9 adds its protocol, the draw of its week, its claim and gate, the
step-function ports of the ML's abandonment rules (abr.eval.abandon_rt), the real-player harness realplayer9/ with
its parity tests, and the candidate r10b (R10) with everything it loads (its trigger networks abandon9c are in
PREREG9's set). The media (realplayer/media, RP1's, not committed for its size) are locked as one digest over every
file's path and sha256, as RP1 locked them.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import lock9

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "pipeline" / "RP9.lock"
LEDGER = REPO / "pipeline" / "LEDGER.jsonl"
MEDIA = REPO / "realplayer" / "media"
NEW = ["pipeline/PREREG_RP9.md", "pipeline/PREREG9.lock", "pipeline/lock_rp9.py", "pipeline/gate_rp9.py",
       "pipeline/claim_rp9.py", "pipeline/test_gate_rp9.py", "pipeline/draw_rp9.py", "pipeline/p9_runs/draw_rp9.json",
       "abr_v2/src/abr/eval/abandon_rt.py", "realplayer9/control.py", "realplayer9/harness.py",
       "realplayer9/server.py", "realplayer9/session.py", "realplayer9/decider.py", "realplayer9/player.html",
       "realplayer9/play.py", "realplayer9/tests/test_control_parity.py", "realplayer9/tests/test_abandon_parity.py",
       "realplayer/media.py",
       # the candidate r10b (R10): spec, runner, drain-aware rule, its port's test, v5 physics and stall classifier
       "pipeline/p10_specs/cand_r10b.json", "pipeline/r10.py", "abr_v2/src/abr/eval/abandon10.py",
       "abr_v2/src/abr/eval/physics5.py", "realplayer9/tests/test_abandon10_parity.py",
       "pipeline/stallnet10.py"] + [f"pipeline/p10_models/stall10_s{k}.pt" for k in range(5)]


def files() -> list[str]:
    base = lock9.files()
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
            entry = {"event": "lock", "prereg": "RP9", "utc": new["utc"], "reason": " ".join(sys.argv[2:]),
                     "lock_sha256": lock_hash, "changed": changed}
            fh.write(json.dumps(entry) + "\n")
        print(f"RP9.lock written ({lock_hash[:12]}); {len(new['sha256'])} files; changed: {len(changed)}")
    elif sys.argv[1:2] == ["check"]:
        want = json.loads(LOCK.read_text())["sha256"]
        got = digest()
        bad = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
        if bad:
            print("RP9.lock MISMATCH:", bad)
            sys.exit(1)
        print("RP9.lock OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
