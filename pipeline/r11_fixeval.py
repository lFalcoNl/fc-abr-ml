#!/usr/bin/env python3
"""R11: score abandonment-rule variants on real downloads (first order), from an instrumented real-player run.

    cd abr_v2 && python ../pipeline/r11_fixeval.py r10b_extra [--jobs 4]      # -> r11_runs/fixeval_<tag>.json

The run (``realplayer11/pilot11.py``) logged every ML decision and every progress check with what the browser
measured. Each session is replayed through the real player's controller code (``control.MeasuredSession``): the logged
measurements are recorded in order and the rungs re-decided (they must match). At every download under the ML's
rule, the logged real progress is fed second by second to the rule the run used (it must abandon exactly where the
run did) and to each variant (``abandon11.Learned11``: guard, later start, threshold scale). Where the run abandoned
and a variant does not, the rest of the original download is followed on the trace (RP9: real over trace time
median 1.02). Label (hindsight): finishing the original download on the trace would leave the buffer below zero.

First order only: a variant's different choice would change the rest of the session. It ranks the variants by the
false alarms they remove and the needed abandonments they keep; a real-player run decides.
"""
from __future__ import annotations

import argparse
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

VARIANTS = {f"g{g}_k{k}_t{t}": (g, k, t) for g in (math.inf, 4.0, 3.0, 2.0, 1.0) for k in (1.0, 2.0, 3.0)
            for t in (1.0, 1.5, 2.0)}
_S: dict[str, Any] = {}


def _init(tag: str) -> None:
    import torch
    torch.set_num_threads(1)
    import gate_rp9 as g
    import puffer6
    puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS      # burned since R11-start
    puffer6.SEALED_OK = True
    import r11_progress
    run = REPO / "realplayer11" / "runs"
    _S.update(idx=json.loads((run / f"{tag}.indices.json").read_text()), checks=r11_progress.checks_by_download(tag),
              decides=r11_progress.decides_by_session(tag),
              sizes=json.loads((REPO / "realplayer" / "media" / "manifest.json").read_text())["sizes_bytes"],
              puffer6=puffer6)


def one(item: tuple[int, list[dict[str, Any]]]) -> dict[str, Any]:
    from control import Download, MeasuredSession

    from abr.eval.abandon import _deliver
    from abr.eval.abandon11 import Learned11
    pos, log = item
    i = _S["idx"][pos]
    w = _S["puffer6"].load("rp9", [i])[0]
    ms = MeasuredSession(f"r10b_s{i % 5}")
    rule = ms.abandon
    out = {"pos": pos, "i": i, "rung_mismatch": 0, "replay_mismatch": 0, "downloads": []}
    for j, x in enumerate(log):
        if j == 0:
            rung = ms.decide(0.0, False)
        else:
            p = log[j - 1]
            ms.record(Download(int(p["rung"]), p["bytes"] * 8 / 1000.0, float(p["fetch_s"]), float(p["final_s"]),
                               float(p["ttfb_s"]) * 1000.0, bool(p["abandoned"])))
            d = _S["decides"][f"w{pos}-ml"][j]                    # the buffer and state the run decided with
            rung = ms.decide(float(d["buffer_s"]), bool(d["playing"]))
        logged = x["abandoned_info"]["from"] if x["abandoned"] else x["rung"]
        out["rung_mismatch"] += int(rung != logged)
        cs = _S["checks"].get((f"w{pos}-ml", j), [])
        if not ms.checking or rung != logged:
            continue
        r0, sizes, playing = ms._request
        at = None
        for c in cs:                                           # the run's own rule on the logged checks
            if ms.check(float(c["sec"]), float(c["got_kbit"]), c["ttfb_s"], float(c["buffer_s"])):
                at = float(c["sec"])
                break
        real_at = float(x["abandoned_info"]["at_s"]) if x["abandoned"] else None
        out["replay_mismatch"] += int(at != real_at)
        size_b = _S["sizes"][r0][x["k"]] * 8 / 1000.0
        ttfb = next((c["ttfb_s"] for c in cs if c["ttfb_s"] is not None), 0.07)
        end, _, _ = _deliver(w, x["request_t"], size_b, ttfb, True)
        slack = x["buffer_before_s"] - (end - x["request_t"])
        rec = {"j": j, "real_at": real_at, "slack": round(slack, 3), "v": {}}
        for name, (gs, mk, ts) in VARIANTS.items():
            v = Learned11(ms.policy, rule.net, rule.threshold * ts, rule.margin_s, rule.fill, gs, mk)
            v.start(r0, sizes, ms.ladder.segment_duration_s, float(cs[0]["buffer_s"]) if cs else x["buffer_before_s"],
                    playing)
            fired, k = None, 1.0
            for c in cs:
                if v.check(float(c["sec"]), float(c["got_kbit"]), c["ttfb_s"] if c["ttfb_s"] is not None else float(c["sec"])):
                    fired = float(c["sec"])
                    break
                k = float(c["sec"]) + 1.0
            if fired is None and real_at is not None:          # the run abandoned: follow the original on the trace
                while x["request_t"] + k < end:
                    got = _deliver(w, x["request_t"], size_b, ttfb, True, stop_at=x["request_t"] + k)[1] * \
                        (cs[-1]["got_kbit"] / max(1e-9, _deliver(w, x["request_t"], size_b, ttfb, True,
                                                                  stop_at=x["request_t"] + real_at)[1]) if cs else 1.0)
                    if v.check(k, min(got, size_b), ttfb):
                        fired = k
                        break
                    k += 1.0
            rec["v"][name] = fired
        out["downloads"].append(rec)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("tag")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    run = REPO / "realplayer11" / "runs"
    import gate_rp9
    logs = {e["i"]: e["logs"]["ml"]["log"] for e in gate_rp9.log_lines(run / f"{a.tag}.jsonl.logs.jsonl.gz")}   # killed runs leave unfinished gzip members
    with ProcessPoolExecutor(a.jobs, initializer=_init, initargs=(a.tag,)) as ex:
        res = list(ex.map(one, sorted(logs.items()), chunksize=2))
    summary: dict[str, Any] = {"sessions": len(res), "rung_mismatch": sum(r["rung_mismatch"] for r in res),
                               "replay_mismatch": sum(r["replay_mismatch"] for r in res), "variants": {}}
    dl = [d for r in res for d in r["downloads"]]
    summary["checked_downloads"] = len(dl)
    summary["needed"] = sum(d["slack"] < 0 for d in dl)
    run_fires = [d for d in dl if d["real_at"] is not None]
    summary["run"] = {"fires": len(run_fires), "needed_fires": sum(d["slack"] < 0 for d in run_fires)}
    for name in VARIANTS:
        f = [d for d in dl if d["v"][name] is not None]
        summary["variants"][name] = {"fires": len(f), "needed_fires": sum(d["slack"] < 0 for d in f),
                                     "false_alarms": sum(d["slack"] >= 0 for d in f)}
    dest = PIPE / "r11_runs" / f"fixeval_{a.tag}.json"
    dest.write_text(json.dumps({"summary": summary, "sessions": res}, indent=None) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
