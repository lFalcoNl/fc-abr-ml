#!/usr/bin/env python3
"""R12: score the graded refetch (abr.eval.abandon12) on whole real downloads, from R11's observe-only real run.

    cd abr_v2 && python ../pipeline/r12_refetcheval.py r10b_obs [--jobs 4]   # -> r12_runs/refetcheval_<tag>.json

As ``r11_obseval.py``: each observed session (r10b's rule evaluated every second, never abandoning) is replayed through
the real player's controller code (rungs must match), and every second's state of R10's rule is computed from the
logged real progress. Added here: the segment's sizes, the queue estimate and the session's median throughput at each
checked download, so that the refetch rung ``abandon12.refetch_rung`` would choose at a fire is known exactly.

First-order outcome of a fire at second k with refetch rung r: the link's rate after k is read from the same real
download, which went on (observe mode): the kbit it delivered from k to its end over that time (or, if it ended
within a second, its last second's rate). The refetch then takes 2 round trips plus (stale + size_r) at that rate,
and stalls by max(0, k + that - buffer at the request). Per variant (threshold scale x refetch options): fires,
first-order stalled fires and stall seconds, and the mean refetched bitrate (kbit per segment) over fires. Only a
real run decides: after a refetch the session differs.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "realplayer11"))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))

import r11_obseval  # noqa: E402

_S = r11_obseval._S


def one(item: tuple[int, list[dict[str, Any]]]) -> dict[str, Any]:
    from control import Download, MeasuredSession

    from abr.eval.abandon9 import progress_features2, session_context
    from abr.eval.abandon10 import queue_estimate, steady_fires, worth_it
    from abr.eval.abandon12 import median_tput
    pos, log = item
    i = _S["idx"][pos]
    ms = MeasuredSession(f"r10b_s{i % 5}")
    rule = ms.abandon
    out: dict[str, Any] = {"pos": pos, "i": i, "rung_mismatch": 0, "downloads": []}
    for j, x in enumerate(log):
        if j > 0:
            p = log[j - 1]
            ms.record(Download(int(p["rung"]), p["bytes"] * 8 / 1000.0, float(p["fetch_s"]), float(p["final_s"]),
                               float(p["ttfb_s"]) * 1000.0, bool(p["abandoned"])))
        d = _S["decides"][f"w{pos}-ml"][j]
        rung = ms.decide(float(d["buffer_s"]), bool(d["playing"]))
        out["rung_mismatch"] += int(rung != x["rung"])
        cs = _S["checks"].get((f"w{pos}-ml", j), [])
        if not ms.checking or not cs or rung != x["rung"]:
            continue
        r0, sizes, playing = ms._request
        ctx, lvl, rtt_ms = session_context(ms.policy)
        q = rule.fill * queue_estimate(ms.policy)
        buf, seg = float(cs[0]["buffer_s"]), ms.ladder.segment_duration_s
        prev, rates, secs = 0.0, [], []
        for c in cs:
            k, got = float(c["sec"]), float(c["got_kbit"])
            rtt_s = c["ttfb_s"] if c["ttfb_s"] is not None else k
            rates.append(got - prev)
            xf = progress_features2(k, got, rates, sizes[r0], sizes[0], buf, seg, r0, len(sizes), ctx, lvl, rtt_ms)
            prev = got
            rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))
            stale = min(q, max(0.0, sizes[r0] - got))
            useful = worth_it(sizes[r0], got, sizes[0], rate, rtt_s, stale)
            steady = useful and len(rates) >= 2 and min(rates[-2:]) >= 0.8 * max(rates[-2:]) > 0.0 and \
                steady_fires(sizes[r0], got, sizes[0], rate, rtt_s, stale, buf - k, rule.margin_s)
            prob = float(rule.net.prob(xf[None, :])[0]) if useful else 0.0
            secs.append((k, got, rtt_s, bool(useful), bool(steady), round(prob, 5)))
        out["downloads"].append({"j": j, "threshold": rule.threshold, "secs": secs, "sizes": list(sizes), "r0": r0,
                                 "q": q, "med": median_tput(ms.policy), "buf": buf, "fetch_s": float(x["fetch_s"]),
                                 "stall_s": round(max(0.0, float(x["fetch_s"]) - float(x["buffer_before_s"])), 3)
                                 if bool(d["playing"]) else 0.0})
    return out


def outcome(dl: dict[str, Any], thr_scale: float, keep_s: float, hist: float, up_max: int) -> dict[str, Any] | None:
    from abr.eval.abandon12 import refetch_rung
    rates = []
    prev = 0.0
    secs = dl["secs"]
    for n, (k, got, rtt_s, useful, steady, prob) in enumerate(secs):
        rates.append(got - prev)
        prev = got
        if useful and (steady or prob > dl["threshold"] * thr_scale):
            sizes, r0 = dl["sizes"], dl["r0"]
            r = refetch_rung(sizes, r0, got, rates, k, rtt_s, dl["buf"] - k, dl["q"], dl["med"], keep_s, hist, up_max)
            left_t = dl["fetch_s"] - k                              # the real download went on for this long
            rest = sizes[r0] - got
            after = rest / left_t if left_t > 1.0 and rest > 0.1 * sizes[r0] else max(rates[-1], rest / max(left_t, 1e-3))
            stale = min(dl["q"], max(0.0, sizes[r0] - got))
            t = 2.0 * rtt_s + (stale + sizes[r]) / max(after, 1e-3)
            return {"k": k, "r": r, "kbit": sizes[r], "stall": max(0.0, k + t - dl["buf"]),
                    "false_alarm": dl["stall_s"] == 0}
    return None


GRID = {"thr_scale": (1.0, 1.5), "keep_s": (0.0, 1.0, 2.0, 3.0, 4.0), "hist": (0.6, 0.8, 1.0, math.inf),
        "up_max": (0, 2, 99)}


def main() -> None:
    import gate_rp9 as g
    ap = argparse.ArgumentParser()
    ap.add_argument("tag")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    run = REPO / "realplayer11" / "runs"
    logs = {e["i"]: e["logs"]["ml"]["log"] for e in g.log_lines(run / f"{a.tag}.jsonl.logs.jsonl.gz")}
    with ProcessPoolExecutor(a.jobs, initializer=r11_obseval._init, initargs=(a.tag,)) as ex:
        res = list(ex.map(one, sorted(logs.items()), chunksize=2))
    dls = [d for r in res for d in r["downloads"]]
    import gzip
    with gzip.open(REPO / "_work" / "r12" / f"refetcheval_{a.tag}_downloads.json.gz", "wt") as fh:   # not committed
        json.dump(dls, fh)
    summary: dict[str, Any] = {"sessions": len(res), "rung_mismatch": sum(r["rung_mismatch"] for r in res),
                               "checked_downloads": len(dls), "variants": {}}
    for ts, ks, h, um in itertools.product(*GRID.values()):
        if um == 0 and (ks, h) != (0.0, 0.6):
            continue
        o = [x for x in (outcome(d, ts, ks, h, um) for d in dls) if x is not None]
        fa = [x for x in o if x["false_alarm"]]
        summary["variants"][f"t{ts}_k{ks}_h{h}_u{um}"] = {
            "fires": len(o), "false_alarms": len(fa), "refetch_above_0": sum(x["r"] > 0 for x in o),
            "stalled_fires": sum(x["stall"] > 0.05 for x in o), "stall_s": round(sum(x["stall"] for x in o), 1),
            "fa_stalled": sum(x["stall"] > 0.05 for x in fa), "fa_stall_s": round(sum(x["stall"] for x in fa), 1),
            "mean_refetch_kbit": round(sum(x["kbit"] for x in o) / max(1, len(o)), 0)}
    dest = PIPE / "r12_runs" / f"refetcheval_{a.tag}.json"
    dest.write_text(json.dumps({"summary": summary}, indent=1) + "\n")
    print(json.dumps({k: summary[k] for k in summary if k != "variants"}))
    for name, v in summary["variants"].items():
        print(name, v)


if __name__ == "__main__":
    main()
