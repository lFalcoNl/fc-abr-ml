#!/usr/bin/env python3
"""Fresh Puffer splits for PREREG5 (draft section 2): dev-confirm-5 and test-5, built with the PREREG4 trace rule.

    cd abr_v2 && python ../pipeline/puffer5.py build <dev5|test5>      # called by gate5.py only, after its checks

dev5 = days 2022-04-01 to 07, the first 1500 windows in hash order; test5 = days 2022-09-01 to 07, the first 3000.
The trace rule, windowing, hash order and RTT filling are puffer4's (the same locked functions are called), and the
day's rows are streamed rather than collected, so one day fits in about 5 GB. Days are disjoint from train
(2022-01-01 to 14), dev-select (2022-03-01 to 07) and PREREG4's test (2022-06-01 to 07): nothing here is read by
any development step. ``load`` returns abr Trace objects like puffer4.load.
"""
from __future__ import annotations

import datetime as dt
import heapq
import json
import sys
from typing import Any

import numpy as np

from puffer import _order_key, chunks_of_day
from puffer4 import BUCKET, CACHE, _stream_rows, session_windows4

FIRST_DAY = {"dev5": dt.date(2022, 4, 1), "test5": dt.date(2022, 9, 1)}
KEEP5 = {"dev5": 1500, "test5": 3000}


def days(split: str) -> list[str]:
    d0 = FIRST_DAY[split]
    return [f"{d0 + dt.timedelta(days=k):%Y-%m-%d}T11_{d0 + dt.timedelta(days=k + 1):%Y-%m-%d}T11" for k in range(7)]


def build(split: str) -> Any:
    keep = KEEP5[split]
    tmpdir = CACHE / "_stream5"
    tmpdir.mkdir(parents=True, exist_ok=True)
    heap: list = []
    total = 0
    for day in days(split):
        ts, ta = tmpdir / f"sent_{split}", tmpdir / f"acked_{split}"
        ch = chunks_of_day(_stream_rows(f"{BUCKET}/{day}/video_sent_{day}.csv", ts),
                           _stream_rows(f"{BUCKET}/{day}/video_acked_{day}.csv", ta))
        for sid, c in ch.items():
            for nm, cap, rtt, filled in session_windows4(sid, c):
                total += 1
                item = (tuple(-ord(x) for x in _order_key(nm)), nm, cap.astype(np.float32), rtt.astype(np.float32), filled)
                if len(heap) < keep:
                    heapq.heappush(heap, item)
                elif item[0] > heap[0][0]:
                    heapq.heapreplace(heap, item)
        del ch
        for p in (ts, ta):
            p.unlink(missing_ok=True)
        print(f"[puffer5 {split}] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    kept = sorted(heap, key=lambda it: _order_key(it[1]))
    out = CACHE / f"windows5_{split}.npz"
    np.savez_compressed(out, names=np.array([k[1] for k in kept]), cap=np.array([k[2] for k in kept], dtype=np.float64),
                        rtt=np.array([k[3] for k in kept], dtype=np.float64), rtt_filled_s=np.array([k[4] for k in kept]),
                        total_windows=np.array(total))
    (CACHE / f"windows5_{split}.json").write_text(json.dumps({"split": split, "kept": len(kept), "seen": total,
                                                              "days": days(split)}))
    print(f"[puffer5 {split}] wrote {out}: first {len(kept)} of {total} windows in hash order", flush=True)
    return out


def load(split: str, positions: range | None = None) -> list[Any]:
    from abr.data.traces import Trace, TraceSample
    z = np.load(CACHE / f"windows5_{split}.npz")
    idx = list(positions) if positions is not None else range(len(z["names"]))
    return [Trace(name=str(z["names"][i]), seed=0,
                  samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                                            packet_loss=0.0, cross_traffic=0.0) for b, r in zip(z["cap"][i], z["rtt"][i])))
            for i in idx]


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "build" and sys.argv[2] in KEEP5:
        build(sys.argv[2])
    else:
        raise SystemExit(__doc__)
