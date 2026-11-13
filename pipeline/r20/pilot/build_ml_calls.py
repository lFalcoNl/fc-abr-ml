#!/usr/bin/env python3
"""Builds ml_calls.json for replay_identity.py from the R19 browser rows (R19 is closed and unsealed; already-used data): for every window of the
first plays (branches claude/r19-K, K = 0..59, realdash14/runs/r19/r19_K.jsonl.logs.jsonl.gz), the logged `extra` of the ml (R19n) session
(requests, decisions, native, ...). Re-plays (r19H) and reassigned slices (r19R) are taken only for windows absent from the first plays.
    python3 pipeline/r20/pilot/build_ml_calls.py --ids even --out /tmp/ml_calls.json"""
import argparse
import gzip
import io
import json
import subprocess
from pathlib import Path

KIT = Path(__file__).resolve().parents[3]
BAD: list = []


def rows(branch: str, rel: str):
    if subprocess.run(["git", "fetch", "-q", "origin", f"refs/heads/{branch}"], cwd=KIT).returncode:
        return
    p = subprocess.run(["git", "show", f"FETCH_HEAD:{rel}"], cwd=KIT, capture_output=True)
    if p.returncode:
        return
    import sys
    import tempfile
    sys.path.insert(0, str(KIT / "realdash14"))
    import score_rows                                  # the R19 scorer's reader: resynchronises at the next gzip header after a torn member
    with tempfile.NamedTemporaryFile(suffix=".gz") as fh:
        fh.write(p.stdout)
        fh.flush()
        yield from score_rows.iter_windows(Path(fh.name))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="even", choices=("all", "even", "odd"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    keep = (lambda i: True) if a.ids == "all" else (lambda i: i % 2 == (0 if a.ids == "even" else 1))
    out, src = {}, {}
    for pre, tag in (("r19", ""), ("r19R", "R"), ("r19H", "H")):
        for k in range(60):
            for r in rows(f"claude/{pre}-{k}", f"realdash14/runs/r19/r19{tag}_{k}.jsonl.logs.jsonl.gz"):
                i = int(r["i"])
                L = (r.get("logs") or {}).get("ml")
                if not keep(i) or str(i) in out or not L or not (L.get("extra") or {}).get("decisions"):
                    continue
                out[str(i)] = L["extra"]
                src[pre] = src.get(pre, 0) + 1
    Path(a.out).write_text(json.dumps(out))
    print(f"ml_calls: {len(out)} sessions ({src})")


if __name__ == "__main__":
    main()
