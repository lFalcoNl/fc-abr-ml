#!/usr/bin/env python3
"""R20 harness record: for each of the 27 R19 harness files (pipeline/r19/HARNESS_IDENTITY.json, byte-identical R18 = R19), the sha256 in the R20 kit
tree and whether it still equals R19. R20 changes ONLY the files in ALLOWED_DIFF (warm-up of every arm before the page opens; R20 pilot diagnostics
reply field r20_a for controllers that have it). Writes pipeline/r20/HARNESS_R20.json; --check compares with the committed file.
    python3 -I realdash14/r20_harness_check.py [--check]"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R19 = json.loads((ROOT / "pipeline/r19/HARNESS_IDENTITY.json").read_text())
OUT = ROOT / "pipeline/r20/HARNESS_R20.json"
ALLOWED_DIFF = {
    "realdash14/decider14.py": "R20 warm-up (RD14_WARMUP=1: throwaway session + one dummy decision before the page opens; released arms: adapter handed over); "
                               "latency fix: RD14_FCABR_ACCEL=1 installs realdash14/fcabr_accel.py (compiled bit-identical batch-search transfer kernel, every ML arm), opt-in RD14_DECIDER_NICE; Pensieve arm (PensieveSession, merged from claude/r20-pensieve; its own warm-up forward pass before the clock); R20 pilot reply field r20_a (only controllers with fcabr.variants.r20.BufRisk; R19n's reply unchanged)",
    "realdash14/session.py": "reads the decider's handshake reply and stores the warm-up timings as harness_warmup in the result (no change when the reply is {})",
}


def build():
    files, bad = {}, []
    for f, v in sorted(R19["files"].items()):
        p = ROOT / f
        h = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
        eq = h == v["r19_kit"]
        files[f] = {"r19_kit": v["r19_kit"], "r20_kit": h, "equal": eq, **({"change": ALLOWED_DIFF[f]} if f in ALLOWED_DIFF and not eq else {})}
        if not eq and f not in ALLOWED_DIFF:
            bad.append(f)
    return {"r19_harness_files": len(files), "changed": sorted(f for f, v in files.items() if not v["equal"]), "unexpected_changes": bad, "files": files}


def main():
    m = build()
    txt = json.dumps(m, indent=1, sort_keys=True) + "\n"
    if "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text() == txt and not m["unexpected_changes"]
        print("HARNESS_R20 MATCH" if ok else f"HARNESS_R20 DIFFERS {m['unexpected_changes']}")
        sys.exit(0 if ok else 1)
    OUT.write_text(txt)
    print(f"changed {m['changed']}; unexpected {m['unexpected_changes']}")
    sys.exit(1 if m["unexpected_changes"] else 0)


if __name__ == "__main__":
    main()
