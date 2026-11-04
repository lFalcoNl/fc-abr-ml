#!/usr/bin/env python3
"""Score the event logs of a play14 run with W2's score_session.py -> window rows for W4's analysis14.py.

    python realdash14/score_rows.py RUN.jsonl [--vmaf pipeline/r14/media/vmaf_table.json] [--out RUN.scored.jsonl]

RUN.jsonl.logs.jsonl.gz holds, per window, per slot, the event log (``events``). Output rows: {"i", "name", "arms": {slot: score}} where
score is score_session.score() (primary + secondary + worst-case). A session whose log cannot be scored is reported and the
window is left out (analysis14 refuses incomplete windows unless told to drop them).
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "metrics"))
sys.path.insert(0, str(ROOT / "third_party" / "itu_p1203"))
import score_session as S  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--vmaf", default=str(ROOT / "pipeline" / "r14" / "media" / "vmaf_table.json"))
    ap.add_argument("--out")
    a = ap.parse_args()
    run = Path(a.run)
    names = {}
    for line in run.read_text().splitlines():
        r = json.loads(line)
        names[r["i"]] = r["name"]
    vmaf = json.loads(Path(a.vmaf).read_text())
    out = Path(a.out or str(run).replace(".jsonl", ".scored.jsonl"))
    n = bad = 0
    with gzip.open(str(run) + ".logs.jsonl.gz", "rt") as lg, out.open("w") as fh:
        it = iter(lg)
        while True:
            try:
                line = next(it)
            except StopIteration:
                break
            except (zlib.error, EOFError, OSError) as e:                 # gz tail damaged (container restart during an append): keep what is readable
                print(f"log unreadable after {n} windows ({type(e).__name__}); rows without logs are not scored", file=sys.stderr)
                break
            w = json.loads(line)
            arms = {}
            for slot, L in w["logs"].items():
                try:
                    ev = [e for e in L["events"] if not (e["type"] == "quality_change" and (e.get("from_rung") is None or e.get("to_rung") is None))]   # first rendered quality: no "from" (logs of before the player fix)
                    last = {}
                    for e in ev:                                   # dash.js fast switch (default) re-downloads buffered segments: the
                        if e["type"] == "segment_loaded":           # last download of an index is the one played; the rest is waste
                            last[e["index"]] = e["t"]
                    waste = sum(e["bytes"] for e in ev if e["type"] == "segment_loaded" and e["t"] != last[e["index"]])
                    ev = [e for e in ev if e["type"] != "segment_loaded" or e["t"] == last[e["index"]]]
                    arms[slot] = S.score(ev, vmaf)
                    arms[slot]["redownload_bytes"] = waste
                except Exception as e:                       # reported, never swallowed
                    print(f"window {w['i']} {slot}: cannot score ({type(e).__name__}: {e})", file=sys.stderr)
                    bad += 1
            if len(arms) == len(w["logs"]):
                fh.write(json.dumps({"i": w["i"], "name": names.get(w["i"], str(w["i"])), "arms": arms}) + "\n")
                n += 1
    print(f"{n} windows scored, {bad} sessions failed -> {out}")


if __name__ == "__main__":
    main()
