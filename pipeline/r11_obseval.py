#!/usr/bin/env python3
"""R11: score abandonment rules on whole real downloads, from an observe-only real-player run.

    cd abr_v2 && python ../pipeline/r11_obseval.py r10b_obs [--jobs 4]      # -> r11_runs/obseval_<tag>.json

In the observe-only run (``realplayer11/control.Observe``, ML r10b) the ML's rule was evaluated at every second and
never abandoned, so every download's real progress is seen to its end, with its real outcome: the player stalled
during it when the download took longer than the buffer it started with (logged ``fetch_s`` > ``buffer_before_s``).

Each session is replayed through the real player's controller code (``control.MeasuredSession``, r10b's seed) with the
logged measurements and decision states (its rungs must match). At every checked download, every second's state of
R10's rule is computed from the logged real progress: the usefulness test, the steady-rate test and the trigger's
probability (``abandon11.condition11``'s parts). A rule variant (threshold scale, persistence, first second of the
trigger and of the steady test) is then a combination of these, and fires at the first second its condition has
held ``persist`` times in a row. Scored per variant: fires on downloads that did not stall (false alarms), fires on
downloads that stalled (caught) and stalled downloads it misses. First order: in a real session an abandonment
would change what follows.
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

GRID = {"thr_scale": (1.0, 1.25, 1.5, 2.0, 3.0, math.inf), "persist": (1, 2, 3), "min_k": (1.0, 2.0, 3.0),
        "steady_min_k": (1.0, 2.0, 3.0, math.inf)}
_S: dict[str, Any] = {}


def _init(tag: str) -> None:
    import torch
    torch.set_num_threads(1)
    import r11_progress
    run = REPO / "realplayer11" / "runs"
    _S.update(idx=json.loads((run / f"{tag}.indices.json").read_text()), checks=r11_progress.checks_by_download(tag),
              decides=r11_progress.decides_by_session(tag))


def one(item: tuple[int, list[dict[str, Any]]]) -> dict[str, Any]:
    """One observed session: per checked download, every second's (useful, steady, probability), and the outcome."""
    from control import Download, MeasuredSession

    from abr.eval.abandon9 import progress_features2, session_context
    from abr.eval.abandon10 import queue_estimate, steady_fires, worth_it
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
            secs.append((k, bool(useful), bool(steady), round(prob, 5)))
        out["downloads"].append({"j": j, "threshold": rule.threshold, "secs": secs,
                                 "stall_s": round(max(0.0, float(x["fetch_s"]) - float(x["buffer_before_s"])), 3)
                                 if bool(d["playing"]) else 0.0})
    return out


def fires(dl: dict[str, Any], thr_scale: float, persist: int, min_k: float, steady_min_k: float) -> float | None:
    """The second a variant abandons at, on one observed download (None: never)."""
    run = 0
    for k, useful, steady, prob in dl["secs"]:
        held = useful and ((k >= steady_min_k and steady) or (k >= min_k and prob > dl["threshold"] * thr_scale))
        run = run + 1 if held else 0
        if run >= persist:
            return k
    return None


def main() -> None:
    import gate_rp9 as g
    ap = argparse.ArgumentParser()
    ap.add_argument("tag")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    run = REPO / "realplayer11" / "runs"
    logs = {e["i"]: e["logs"]["ml"]["log"] for e in g.log_lines(run / f"{a.tag}.jsonl.logs.jsonl.gz")}
    with ProcessPoolExecutor(a.jobs, initializer=_init, initargs=(a.tag,)) as ex:
        res = list(ex.map(one, sorted(logs.items()), chunksize=2))
    dls = [d for r in res for d in r["downloads"]]
    stalled = [d for d in dls if d["stall_s"] > 0]
    summary: dict[str, Any] = {"sessions": len(res), "rung_mismatch": sum(r["rung_mismatch"] for r in res),
                               "checked_downloads": len(dls), "stalled_downloads": len(stalled),
                               "stall_s_total": round(sum(d["stall_s"] for d in stalled), 1), "variants": {}}
    for ts, pe, mk, smk in itertools.product(*GRID.values()):
        f = [(d, fires(d, ts, pe, mk, smk)) for d in dls]
        fired = [d for d, k in f if k is not None]
        summary["variants"][f"t{ts}_p{pe}_k{mk}_s{smk}"] = {
            "fires": len(fired), "false_alarms": sum(d["stall_s"] == 0 for d in fired),
            "caught": sum(d["stall_s"] > 0 for d in fired), "missed": sum(d["stall_s"] > 0 for d, k in f if k is None),
            "caught_stall_s": round(sum(d["stall_s"] for d in fired if d["stall_s"] > 0), 1)}
    dest = PIPE / "r11_runs" / f"obseval_{a.tag}.json"
    dest.write_text(json.dumps({"summary": summary, "sessions": res}) + "\n")
    base = summary["variants"]["t1.0_p1_k1.0_s1.0"]
    print(json.dumps({k: summary[k] for k in summary if k != "variants"}), "\nR10's rule:", base)
    best = sorted(summary["variants"].items(), key=lambda kv: (-kv[1]["caught_stall_s"], kv[1]["false_alarms"]))
    for name, v in sorted(best, key=lambda kv: kv[1]["false_alarms"]):
        if v["caught"] >= 0.9 * base["caught"]:
            print(name, v)


if __name__ == "__main__":
    main()
