#!/usr/bin/env python3
"""R11: score a retrained trigger on whole real downloads, against R10's rule, from the observe-only real run.

    cd abr_v2 && python ../pipeline/r11_trigeval.py r10b_obs --nets 'p11_models/abandon11_s{k}.pt' [--jobs 4]

As ``r11_obseval.py`` (same replay through the real player's controller code, same real outcome: the player stalled
during a download when it took longer than the buffer it started with), with R10's rule as the reference and the
learned trigger replaced by the given networks (seed k of window i: i mod 5) at a grid of thresholds; the usefulness
and steady-rate tests are R10's (the steady test optionally from second ``s``). Scored per variant: false alarms
(fires on downloads that did not stall), stalled downloads fired on, and of these how many fire no later than R10's
rule (a later fire can come too late to prevent the stall). First order, as r11_obseval.
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "realplayer11"))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))

THRESHOLDS = (0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5, 0.6)
STEADY_FROM = (1.0, 2.0, 3.0)
_S: dict[str, Any] = {}


def _init(tag: str, nets: str) -> None:
    import torch
    torch.set_num_threads(1)
    import r11_progress

    from abr.policy.stallnet import StallNet
    run = REPO / "realplayer11" / "runs"
    _S.update(idx=json.loads((run / f"{tag}.indices.json").read_text()), checks=r11_progress.checks_by_download(tag),
              decides=r11_progress.decides_by_session(tag),
              nets={k: StallNet(str(PIPE / nets.format(k=k))) for k in range(5)})


def one(item: tuple[int, list[dict[str, Any]]]) -> dict[str, Any]:
    """One observed session: per checked download, every second's (useful, steady, old prob, new prob)."""
    from control import Download, MeasuredSession

    from abr.eval.abandon9 import progress_features2, session_context
    from abr.eval.abandon10 import queue_estimate, steady_fires, worth_it
    pos, log = item
    i = _S["idx"][pos]
    ms = MeasuredSession(f"r10b_s{i % 5}")
    rule, new = ms.abandon, _S["nets"][i % 5]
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
        r0, sizes, _ = ms._request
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
            p_old = float(rule.net.prob(xf[None, :])[0]) if useful else 0.0
            p_new = float(new.prob(xf[None, :])[0]) if useful else 0.0
            secs.append((k, bool(useful), bool(steady), round(p_old, 5), round(p_new, 5)))
        out["downloads"].append({"threshold": rule.threshold, "secs": secs,
                                 "stall_s": round(max(0.0, float(x["fetch_s"]) - float(x["buffer_before_s"])), 3)
                                 if bool(d["playing"]) else 0.0})
    return out


def fire(dl: dict[str, Any], new_thr: float | None, steady_from: float) -> float | None:
    """The second R10's rule (``new_thr`` None) or the retrained trigger at ``new_thr`` abandons at."""
    for k, useful, steady, p_old, p_new in dl["secs"]:
        trig = p_old > dl["threshold"] if new_thr is None else p_new > new_thr
        if useful and ((k >= steady_from and steady) or trig):
            return k
    return None


def main() -> None:
    import gate_rp9 as g
    ap = argparse.ArgumentParser()
    ap.add_argument("tag")
    ap.add_argument("--nets", required=True, help="path under pipeline/ with {k} for the seed")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    run = REPO / "realplayer11" / "runs"
    logs = {e["i"]: e["logs"]["ml"]["log"] for e in g.log_lines(run / f"{a.tag}.jsonl.logs.jsonl.gz")}
    with ProcessPoolExecutor(a.jobs, initializer=_init, initargs=(a.tag, a.nets)) as ex:
        res = list(ex.map(one, sorted(logs.items()), chunksize=2))
    dls = [d for r in res for d in r["downloads"]]
    st = [d for d in dls if d["stall_s"] > 0]
    ref = [fire(d, None, 1.0) for d in st]
    summary: dict[str, Any] = {"nets": a.nets, "sessions": len(res), "rung_mismatch": sum(r["rung_mismatch"] for r in res),
                               "checked_downloads": len(dls), "stalled": len(st), "variants": {}}
    for name, thr, sf in [("R10", None, 1.0)] + [(f"new{t}_s{s}", t, s) for t, s in itertools.product(THRESHOLDS, STEADY_FROM)]:
        f_all = [fire(d, thr, sf) for d in dls]
        f_st = [fire(d, thr, sf) for d in st]
        summary["variants"][name] = {
            "fires": sum(k is not None for k in f_all),
            "false_alarms": sum(k is not None and d["stall_s"] == 0 for d, k in zip(dls, f_all)),
            "stalled_fired": sum(k is not None for k in f_st),
            "no_later_than_R10": sum(k is not None and r is not None and k <= r for k, r in zip(f_st, ref))}
    dest = PIPE / "r11_runs" / f"trigeval_{a.tag}_{Path(a.nets).stem.split('_s')[0]}.json"
    dest.write_text(json.dumps({"summary": summary, "sessions": res}) + "\n")
    print(json.dumps({k: summary[k] for k in summary if k != "variants"}))
    for name, v in summary["variants"].items():
        print(name, v)


if __name__ == "__main__":
    main()
