#!/usr/bin/env python3
"""R11: a real download's progress, second by second, against the trace replay of the same interval.

    cd abr_v2 && python ../pipeline/r11_progress.py r10b_extra      # realplayer11/runs/<tag>.* -> r11_runs/progress_<tag>.json

For every ML progress check logged by the R11 harness (``realplayer11``, RP11_CHECKLOG), the kbit received by second
k of the download is set against the kbit the window's trace delivers from the request plus the measured time to first
byte to the same second (``abandon._deliver``, as the simulator and RP9's replay use). Checks are matched to downloads
by order within each session: the checks between a session's j-th and (j+1)-th decision belong to its j-th download.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))


def decides_by_session(tag: str) -> dict[str, list[dict]]:
    """{sid: [its /decide records in order]} from the attempt that completed the session."""
    out: dict[str, list[dict]] = defaultdict(list)
    for r in _records(tag):
        if r["path"] == "/decide":
            out[r["sid"]].append(r)
    return out


def _records(tag: str) -> list[dict]:
    by_attempt: dict[str, list[dict]] = {}
    for d in sorted((REPO / "realplayer11" / "runs" / f"{tag}_checks").iterdir(), key=lambda d: int(d.name[1:])):
        for f in sorted(d.glob("*.jsonl")):
            for r in (json.loads(x) for x in f.read_text().splitlines() if x.strip()):
                by_attempt.setdefault(d.name, []).append(r)
    last: dict[str, str] = {}                    # a session's checks come from the last attempt that played it
    for att, rs in by_attempt.items():
        for r in rs:
            last[r["sid"]] = att
    return sorted((r for att, rs in by_attempt.items() for r in rs if last[r["sid"]] == att), key=lambda r: r["t"])


def checks_by_download(tag: str) -> dict[tuple[str, int], list[dict]]:
    """{(sid, download j): [progress checks in order]}."""
    out: dict[tuple[str, int], list[dict]] = defaultdict(list)
    n_dec: dict[str, int] = defaultdict(int)
    by_attempt: dict[str, list[dict]] = {}
    for d in sorted((REPO / "realplayer11" / "runs" / f"{tag}_checks").iterdir(), key=lambda d: int(d.name[1:])):
        for f in sorted(d.glob("*.jsonl")):
            for r in (json.loads(x) for x in f.read_text().splitlines() if x.strip()):
                by_attempt.setdefault(d.name, []).append(r)
    last: dict[str, str] = {}                    # a session's checks come from the last attempt that played it
    for att, rs in by_attempt.items():
        for r in rs:
            last[r["sid"]] = att
    recs = sorted((r for att, rs in by_attempt.items() for r in rs if last[r["sid"]] == att), key=lambda r: r["t"])
    for r in recs:
        if r["path"] == "/decide":
            n_dec[r["sid"]] += 1
        else:
            out[(r["sid"], n_dec[r["sid"]] - 1)].append(r)
    return out


def main() -> None:
    import gate_rp9 as g
    import puffer6

    from abr.eval.abandon import _deliver
    tag = sys.argv[1]
    run = REPO / "realplayer11" / "runs"
    idx = json.loads((run / f"{tag}.indices.json").read_text())
    puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS      # burned since R11-start
    puffer6.SEALED_OK = True
    import gate_rp9
    logs = {e["i"]: e["logs"]["ml"]["log"] for e in gate_rp9.log_lines(run / f"{tag}.jsonl.logs.jsonl.gz")}   # killed runs leave unfinished gzip members
    wins = dict(zip(sorted(logs), puffer6.load("rp9", [idx[j] for j in sorted(logs)])))
    sizes = json.loads((REPO / "realplayer" / "media" / "manifest.json").read_text())["sizes_bytes"]
    chk = checks_by_download(tag)
    by_k: dict[int, list[tuple[float, float]]] = defaultdict(list)
    n = 0
    for (sid, j), cs in chk.items():
        pos = int(sid.split("-")[0][1:])
        if pos not in logs or j >= len(logs[pos]):
            continue
        x, w = logs[pos][j], wins[pos]
        rung = x["abandoned_info"]["from"] if x["abandoned"] else x["rung"]
        size = sizes[rung][x["k"]] * 8 / 1000.0
        for c in cs:
            if c["ttfb_s"] is None:
                continue
            _, tr, _ = _deliver(w, x["request_t"], size, c["ttfb_s"], True, stop_at=x["request_t"] + c["sec"])
            by_k[int(c["sec"])].append((c["got_kbit"], tr))
            n += 1
    res = {"checks": n, "by_second": {}}
    for k in sorted(by_k):
        a = np.array(by_k[k])
        ok = a[:, 1] > 0
        ratio = a[ok, 0] / a[ok, 1]
        res["by_second"][k] = {"n": int(len(a)), "real_over_trace_q10_25_50_75_90":
                               [round(float(v), 3) for v in np.quantile(ratio, [.1, .25, .5, .75, .9])]}
    dest = PIPE / "r11_runs" / f"progress_{tag}.json"
    dest.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
