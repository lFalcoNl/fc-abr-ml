#!/usr/bin/env python3
"""Fresh Puffer splits for PREREG6 (PREREG6_PLAN.md section 2), built with the PREREG4 trace rule.

    cd abr_v2 && python ../pipeline/puffer6.py build dev6      # dev-select-6: development may read it freely
    cd abr_v2 && python ../pipeline/puffer6.py build train6    # 30000 TRAIN windows (superset of PREREG4's 10000)
    cd abr_v2 && python ../pipeline/puffer6.py build train4    # PREREG4's TRAIN windows, low-memory rebuild

The splits:
- dev6 (dev-select-6): 2022-02-15 to 21, the first 1500 windows in hash order (2022-02-01 to 07 is a Puffer
  outage: empty files);
- confirm6 (dev-confirm-6): 2022-11-01 to 07, the first 1500;
- test6: 2023-01-01 to 07, the first 3000;
- train6: TRAIN's days (2022-01-01 to 14), the first 30000 windows in hash order. Positions 0..9999 are PREREG4's
  TRAIN windows (same days, rule and order); 8000..9999 stay the TRAIN-select range and are never trained on.

confirm6 and test6 are built only by the PREREG6 gate, after their look is logged and committed. The command line
refuses them. The trace rule, windowing, hash order and RTT filling are puffer4's locked functions. The days are
disjoint from every split any earlier study used.
"""
from __future__ import annotations

import datetime as dt
import heapq
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

from puffer import _order_key, chunks_of_day
from puffer4 import BUCKET, CACHE, _stream_rows, session_windows4

FIRST_DAY = {"dev6": dt.date(2022, 2, 15), "confirm6": dt.date(2022, 11, 1), "test6": dt.date(2023, 1, 1)}
KEEP6 = {"dev6": 1500, "confirm6": 1500, "test6": 3000, "train6": 30000}
OPEN = ("dev6", "train6")                  # the only split the command line (development) may build or load
SEALED_OK = False                 # set only by gate6.py, after its checks, to build and load confirm6 / test6


def days(split: str) -> list[str]:
    if split == "train6":                     # TRAIN's days (2022-01-01..14), as puffer.SPLITS3["train"]
        from puffer import SPLITS3
        return list(SPLITS3["train"])
    d0 = FIRST_DAY[split]
    return [f"{d0 + dt.timedelta(days=k):%Y-%m-%d}T11_{d0 + dt.timedelta(days=k + 1):%Y-%m-%d}T11" for k in range(7)]


def build(split: str) -> Path:
    """Stream the split's 7 days and keep the first KEEP6[split] windows in hash order."""
    if split not in OPEN and not SEALED_OK:
        raise SystemExit(f"{split} is sealed: only gate6.py may build it")
    keep = KEEP6[split]
    tmpdir = CACHE / "_stream6"
    tmpdir.mkdir(parents=True, exist_ok=True)
    heap: list[Any] = []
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
        if not ch:
            raise SystemExit(f"{day}: no chunks (an empty day file, e.g. a Puffer outage); refusing to build {split}")
        del ch
        for p in (ts, ta):
            p.unlink(missing_ok=True)
        print(f"[puffer6 {split}] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    kept = sorted(heap, key=lambda it: _order_key(it[1]))
    out = CACHE / f"windows6_{split}.npz"
    np.savez_compressed(out, names=np.array([k[1] for k in kept]), cap=np.array([k[2] for k in kept], dtype=np.float64),
                        rtt=np.array([k[3] for k in kept], dtype=np.float64), rtt_filled_s=np.array([k[4] for k in kept]),
                        total_windows=np.array(total))
    (CACHE / f"windows6_{split}.json").write_text(json.dumps({"split": split, "kept": len(kept), "seen": total,
                                                              "days": days(split)}))
    print(f"[puffer6 {split}] wrote {out}: first {len(kept)} of {total} windows in hash order", flush=True)
    return out


def build_train4() -> Path:
    """Rebuild PREREG4's TRAIN windows (windows4_train.npz) with streamed rows, in about 5 GB instead of 14 GB.

    Same days (puffer.SPLITS3["train"]), trace rule (puffer4.session_windows4), hash order and size (the first
    10000) as puffer4.build("train"). Only the memory use differs: the acked rows are streamed into
    chunks_of_day, not first collected in a list. The windows seen are checked against PREREG4's record (429737).
    """
    from puffer import SPLITS3
    from puffer4 import KEEP4
    keep, heap, total = KEEP4["train"], [], 0
    tmpdir = CACHE / "_stream6"
    tmpdir.mkdir(parents=True, exist_ok=True)
    for day in SPLITS3["train"]:
        ts, ta = tmpdir / "sent_train", tmpdir / "acked_train"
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
        print(f"[puffer6 train4] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    record = json.loads((CACHE / "windows4_train.json").read_text())
    if total != record["seen"]:
        raise SystemExit(f"saw {total} windows, PREREG4 recorded {record['seen']}: refusing")
    kept = sorted(heap, key=lambda it: _order_key(it[1]))
    out = CACHE / "windows4_train.npz"
    np.savez_compressed(out, names=np.array([k[1] for k in kept]), cap=np.array([k[2] for k in kept], dtype=np.float64),
                        rtt=np.array([k[3] for k in kept], dtype=np.float64), rtt_filled_s=np.array([k[4] for k in kept]),
                        total_windows=np.array(total))
    print(f"[puffer6 train4] wrote {out}: first {len(kept)} of {total} windows in hash order", flush=True)
    return out


def load(split: str, positions: range | list[int] | None = None) -> list[Any]:
    """The split's windows as abr Trace objects (optionally only the given hash-order positions)."""
    if split not in OPEN and not SEALED_OK:
        raise SystemExit(f"{split} is sealed: only gate6.py may read it")
    from abr.data.traces import Trace, TraceSample
    z = np.load(CACHE / f"windows6_{split}.npz")
    idx = list(positions) if positions is not None else range(len(z["names"]))
    return [Trace(name=str(z["names"][i]), seed=0,
                  samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                                            packet_loss=0.0, cross_traffic=0.0) for b, r in zip(z["cap"][i], z["rtt"][i])))
            for i in idx]


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "build" and sys.argv[2] in OPEN:
        build(sys.argv[2])
    elif sys.argv[1:] == ["build", "train4"]:
        build_train4()
    else:
        raise SystemExit(__doc__)
