#!/usr/bin/env python3
"""R11: replay RP9's real ML sessions offline through the real player's own controller code (development data).

    cd abr_v2 && python ../pipeline/r11_replay.py --windows extra --out ../pipeline/r11_runs/replay_extra.jsonl [--jobs 4]

For each ML session in RP9's pushed player logs (windows 1024..2999), a ``realplayer9.control.MeasuredSession`` (the
code the real player ran, imported, not changed) is fed the logged measurements in order: each finished download is
recorded and the next rung decided, as ``decider.answer`` does. For each download under the ML's rule, the bytes
received by each whole second are rebuilt from the window's trace (RP9's downloads match the trace replay: median real
over trace time 1.02) and checked each second as the browser did, until the download finished or was abandoned.

Per download it writes: the logged and the replayed rung, the logged abandonment (second) and the replayed one, the
trigger's probability at every check, whether the steady-rate test fired, and the hindsight label (would finishing the
original download on the trace have left the buffer below zero, and with how much slack).
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "realplayer9"))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))

_S: dict[str, Any] = {}


def _week() -> Any:
    import gate_rp9 as g
    import puffer6
    puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS    # burned since R11-start
    puffer6.SEALED_OK = True
    return puffer6


def _init(sizes: list[list[int]]) -> None:
    import torch
    torch.set_num_threads(1)
    _S["sizes"] = sizes


def replay(item: tuple[int, dict[str, Any]]) -> list[dict[str, Any]]:
    """One ML session: per download, the replayed decisions and the trigger's probabilities."""
    from control import Download, MeasuredSession

    from abr.eval.abandon import _deliver
    i, lg = item
    w = _week().load("rp9", [i])[0]
    ms = MeasuredSession(f"r10b_s{i % 5}")
    probs: list[float] = []
    net = ms.abandon.net
    orig = net.prob

    def prob(x: Any) -> Any:
        p = orig(x)
        probs.append(float(p[0]))
        return p
    net.prob = prob
    log, out, sizes = lg["log"], [], _S["sizes"]
    for j, x in enumerate(log):
        if j == 0:
            rung = ms.decide(0.0, False)
        else:
            p = log[j - 1]
            ms.record(Download(int(p["rung"]), p["bytes"] * 8 / 1000.0, float(p["fetch_s"]), float(p["final_s"]),
                               float(p["ttfb_s"]) * 1000.0, bool(p["abandoned"])))
            idle = max(0.0, x["request_t"] - p["end_t"] - x.get("decide_s", 0.0))
            buf = x["buffer_before_s"] + idle
            rung = ms.decide(buf, buf > 0.0)
        logged_rung = x["abandoned_info"]["from"] if x["abandoned"] else x["rung"]
        rec: dict[str, Any] = {"i": i, "k": j, "decided": x["decided"], "replayed": rung, "checked": ms.checking,
                               "abandoned_at": x["abandoned_info"]["at_s"] if x["abandoned"] else None}
        if ms.checking and rung == logged_rung:
            size = sizes[rung][x["k"]] * 8 / 1000.0
            prev_ttfb = log[j - 1]["ttfb_s"] if j > 0 and not log[j - 1]["abandoned"] else 0.07
            rtt = x["ttfb_s"] if not x["abandoned"] else prev_ttfb          # the aborted request's own is not logged
            last = float(x["abandoned_info"]["at_s"]) if x["abandoned"] else x["final_s"] - 1e-9
            fired, k = None, 1.0
            probs.clear()
            pk: list[float] = []
            while k <= last:                        # checks at whole seconds while the download is in progress
                _, got, _ = _deliver(w, x["request_t"], size, rtt, True, stop_at=x["request_t"] + k)
                n0 = len(probs)
                ab = ms.check(k, got, rtt if got > 0 else None, x["buffer_before_s"])
                pk.append(probs[-1] if len(probs) > n0 else -1.0)
                if ab:
                    fired = k
                    break
                k += 1.0
            end, _, _ = _deliver(w, x["request_t"], size, rtt, True)
            rec.update({"probs": [round(v, 4) for v in pk], "replay_abandon_at": fired,
                        "slack_s": round(x["buffer_before_s"] - (end - x["request_t"]), 3)})
        out.append(rec)
    return out


def main() -> None:
    import gate_rp9 as g
    ap = argparse.ArgumentParser()
    ap.add_argument("--windows", default="extra", help="extra (RP9's extra-abandon windows), all, or a step N")
    ap.add_argument("--out", required=True)
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    rows = {r["i"]: r for r in g.read_rows(g.OUT / "rows_look3.jsonl")}
    if a.windows == "extra":
        want = {i for i, r in rows.items() if i >= 1024 and r["real"]["ml"]["abandons"] > r["sim"]["ml"]["abandons"]}
    elif a.windows == "all":
        want = set(range(1024, 3000))
    else:
        want = set(range(1024, 3000, int(a.windows)))
    items = []
    for f in sorted(g.SHARD_DIR.glob("m*.logs.jsonl.gz")):
        for e in g.log_lines(f):
            if e["i"] in want:
                items.append((e["i"], e["logs"]["ml"]))
    sizes = json.loads((REPO / "realplayer" / "media" / "manifest.json").read_text())["sizes_bytes"]
    dest = Path(a.out)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(a.jobs, initializer=_init, initargs=(sizes,)) as ex, dest.open("w") as fh:
        for recs in ex.map(replay, sorted(items), chunksize=2):
            fh.write("".join(json.dumps(r) + "\n" for r in recs))
    print(f"{len(items)} sessions -> {dest}")


if __name__ == "__main__":
    main()
