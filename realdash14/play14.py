#!/usr/bin/env python3
"""Play trace windows through the dash.js harness; one JSON row per window, resumable (modeled on realplayer13/play.py).

    cd abr_v2 && python ../realdash14/play14.py --week rp9|rp13 --windows step15|<json file> --tag NAME [--lanes 8]
                  [--arms dashjs_throughput,dashjs_bola,robustmpc,fugu,ml] [--slice k/N]

A job is one window: every arm plays it once, in a per-window order drawn from a fixed seed (``order_seed``), on one lane
(so the arms of a window share a lane and run back to back). Rows go to ``<out>.jsonl`` (arms' event-log summaries) and the
full event logs (the format of pipeline/r14/metrics/EVENT_LOG_FORMAT.md) plus the harness extras to ``<out>.logs.jsonl.gz``.
The ML slot plays seed ``window_index mod 5`` of the candidate (``RP13_ML``, default r11c), as in RP13.
"""
from __future__ import annotations

import argparse
import gzip
import json
import multiprocessing as mp
import os
import random
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "realplayer13"))
sys.path.insert(0, str(REPO / "third_party" / "itu_p1203"))        # vendored P.1203 (p4.py, imported by the window loaders, needs it)
sys.path.insert(0, str(REPO / "pipeline"))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))

DEFAULT_ARMS = ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "ml")


def arm_name(slot: str, i: int) -> str:
    """The harness arm string of a slot: native dash.js arms as they are, decision-service arms behind ``svc:``."""
    if slot.startswith("dashjs_"):
        return slot
    if slot == "ml":
        return f"svc:ml_s{i % 5}"
    return f"svc:{slot}"


def _lane(n: int, jobs: Any, results: Any) -> None:
    import harness14 as h
    import torch
    torch.set_num_threads(1)
    decider = h.Decider14(n)
    try:
        while (job := jobs.get()) is not None:
            out: dict[str, Any] = {"i": job["i"], "name": job["name"], "lane": n, "order": job["order"], "arms": {}, "logs": {}}
            for slot in job["order"]:
                res = h.run_session(decider, f"w{job['i']}-{slot}", arm_name(slot, job["i"]), job["bw"], job["rtt"], job["n_segments"])
                ev = res["events"]
                out["arms"][slot] = {"arm": res["arm"], "summary": h.summary(res), "cpu_busy": res["cpu_busy"], "dropped": res.get("dropped")}
                out["logs"][slot] = {k: res[k] for k in ("events", "extra", "server", "link", "played_s")}
            results.put(out)
    finally:
        decider.close()


def play(wins: list[Any], idx: list[int], arms: tuple[str, ...], n_lanes: int, out: Path, order_seed: int = 14,
         n_segments: int | None = None, slice_: tuple[int, int] | None = None) -> None:
    import harness14 as h
    done: set[int] = set()
    if out.exists():
        done = {json.loads(x)["i"] for x in out.read_text().splitlines() if x.strip()}
    todo = [j for j in range(len(wins)) if idx[j] not in done and (slice_ is None or j % slice_[1] == slice_[0])]
    if not todo:
        return
    h.stage()
    server = h.SegmentServer()
    ctx = mp.get_context("spawn")
    jobs, results = ctx.Queue(), ctx.Queue()
    for j in todo:
        w = wins[j]
        order = list(arms)
        random.Random(order_seed * 1_000_003 + idx[j]).shuffle(order)
        jobs.put({"i": idx[j], "name": w.name, "order": order, "n_segments": n_segments,
                  "bw": [x.bandwidth_kbps for x in w.samples], "rtt": [x.rtt_ms for x in w.samples]})
    lanes = [ctx.Process(target=_lane, args=(n, jobs, results)) for n in range(n_lanes)]
    for _ in lanes:
        jobs.put(None)
    for p in lanes:
        p.start()
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a") as fh, gzip.open(str(out) + ".logs.jsonl.gz", "at") as lg:
        import queue
        for _ in todo:
            while True:
                try:
                    r = results.get(timeout=30)
                    break
                except queue.Empty:
                    dead = [p for p in lanes if p.exitcode not in (None, 0)]
                    if dead:
                        raise RuntimeError(f"a lane process exited with {dead[0].exitcode}") from None
            lg.write(json.dumps({"i": r["i"], "logs": r.pop("logs")}) + "\n")
            lg.flush()
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            print(f"window {r['i']} lane {r['lane']}: " + " | ".join(f"{s}: {a['summary']}" for s, a in r["arms"].items()), flush=True)
    for p in lanes:
        p.join()
    server.close()


def load_windows(week: str, idx: list[int]) -> list[Any]:
    import puffer6
    if week == "rp9":
        import gate_rp9 as g
        puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS      # burned since R11-start
    elif week == "rp13":
        import datetime as dt
        puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000   # burned (LEDGER burn event)
    else:
        raise SystemExit("--week must be rp9 or rp13 (development data only)")
    puffer6.SEALED_OK = True
    return puffer6.load(week, idx)


def indices(spec: str, n_max: int) -> list[int]:
    if spec.startswith("step"):
        return list(range(0, n_max, int(spec[4:])))
    return [int(x) for x in json.loads(Path(spec).read_text())]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", required=True, choices=["rp9", "rp13"])
    ap.add_argument("--windows", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--lanes", type=int, default=8)
    ap.add_argument("--arms", default=",".join(DEFAULT_ARMS))
    ap.add_argument("--slice", default="")
    ap.add_argument("--outdir", default=str(HERE / "runs"))
    a = ap.parse_args()
    idx = indices(a.windows, 3000 if a.week == "rp9" else 6000)
    wins = load_windows(a.week, idx)
    sl = tuple(int(x) for x in a.slice.split("/")) if a.slice else None
    t0 = time.time()
    try:
        play(wins, idx, tuple(a.arms.split(",")), a.lanes, Path(a.outdir) / f"{a.tag}.jsonl", slice_=sl)  # type: ignore[arg-type]
    except RuntimeError as e:
        print(f"lane failure: {e}", flush=True)
        os._exit(3)
    print(f"{len(wins)} windows, {time.time() - t0:.0f} s this run", flush=True)


if __name__ == "__main__":
    main()
