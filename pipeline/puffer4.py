#!/usr/bin/env python3
"""Puffer traces for PREREG4 (section 2): chunk logs -> per-second capacity -> 240 s windows.

    cd abr_v2 && python ../pipeline/puffer4.py build <train|dev>   # stream the split's days, build windows
    (the test split is built only by the PREREG4 sealed runner, after its look is logged)

Differences from PREREG3's puffer.py (which stays unchanged for provenance):
* transfer time = max(ack - send - rtt, 0.5 x (ack - send)): the request round trip is removed from the
  capacity, because the simulator charges one RTT per request (physics v4, PREREG4 section 3.1);
* a second with no RTT takes the session's first observed RTT, counted (PREREG3 used a constant 45 ms);
* days are streamed gzip-encoded one at a time and deleted (disk-light), keeping only the windows the split
  needs: train the first KEEP4["train"] in hash order, dev the first KEEP4["dev"] (dev-select = positions
  0..1499, dev-confirm = 1500..2999).
Window identity (session pieces, 240 s cuts, hash order) is exactly PREREG3's, so dev-select positions
0..1499 are the PREREG3 dev windows (asserted against windows_dev.npz when present).
"""
from __future__ import annotations

import csv
import gzip
import heapq
import json
import sys
import urllib.request
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import numpy as np
from puffer import BUCKET, CACHE, GAP_S, SPLITS3, WINDOW_S, _order_key, chunks_of_day

KEEP4 = {"train": 10000, "dev": 3000, "test": 3000}
DEV_SELECT = range(0, 1500)
DEV_CONFIRM = range(1500, 3000)
TRANSFER_FLOOR = 0.5


def session_windows4(sid: str, ch: list[tuple[float, float, float, float, float]]
                     ) -> list[tuple[str, np.ndarray, np.ndarray, int]]:
    """(name, capacity kbit/s per second, rtt ms per second, seconds whose RTT was filled) per 240 s window."""
    pieces, cur = [], [ch[0]]
    for c in ch[1:]:
        if c[0] - cur[-1][0] > GAP_S:
            pieces.append(cur)
            cur = []
        cur.append(c)
    pieces.append(cur)
    out = []
    for pi, pc in enumerate(pieces):
        start = pc[0][0]
        n = int(np.floor(max(c[1] for c in pc) - start))
        if n < WINDOW_S:
            continue
        cap_sum, cap_cnt, rtt = np.zeros(n), np.zeros(n), np.full(n, np.nan)
        last_rate, last_rtt = np.full(n, np.nan), np.full(n, np.nan)
        for t0, t1, size, rtt_us, rate in pc:
            dur = t1 - t0
            transfer = max(dur - rtt_us / 1e6, TRANSFER_FLOOR * dur)
            tp = 8.0 * size / transfer / 1000.0
            a, b = max(int(np.floor(t0 - start)), 0), min(int(np.ceil(t1 - start)), n)
            cap_sum[a:b] += tp
            cap_cnt[a:b] += 1
            rtt[a:b] = rtt_us / 1000.0
            s = max(int(np.floor(t0 - start)), 0)
            if s < n:
                last_rate[s] = rate * 8.0 / 1000.0
                last_rtt[s] = rtt_us / 1000.0
        for arr in (last_rate, last_rtt):
            for i in range(1, n):
                if np.isnan(arr[i]):
                    arr[i] = arr[i - 1]
        cap = np.where(cap_cnt > 0, cap_sum / np.maximum(cap_cnt, 1), last_rate)
        rtt = np.where(np.isnan(rtt), last_rtt, rtt)
        if np.isnan(cap).any():
            raise ValueError(f"{sid} piece {pi}: a second has neither a transfer nor an earlier delivery_rate")
        first_rtt = pc[0][3] / 1000.0
        filled = np.isnan(rtt)
        rtt = np.where(filled, first_rtt, rtt)
        for k in range(n // WINDOW_S):
            sl = slice(k * WINDOW_S, (k + 1) * WINDOW_S)
            out.append((f"puffer/{sid}#{pi}.{k}", cap[sl].copy(), rtt[sl].copy(), int(filled[sl].sum())))
    return out


def _stream_rows(url: str, tmp: Path) -> Iterator[dict[str, str]]:
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=900) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)
    with open(tmp, "rb") as f:
        gz = f.read(2) == b"\x1f\x8b"
    fh = gzip.open(tmp, "rt", newline="") if gz else open(tmp, newline="")
    rd = csv.reader(fh)
    head = next(rd)
    for row in rd:
        yield dict(zip(head, row))
    fh.close()


def build(split: str) -> Path:
    """Stream the split's days and keep the first KEEP4[split] windows in hash order."""
    keep = KEEP4[split]
    tmpdir = CACHE / "_stream4"
    tmpdir.mkdir(parents=True, exist_ok=True)
    heap: list[Any] = []
    total = 0
    for day in SPLITS3[split]:
        ts, ta = tmpdir / f"sent_{split}", tmpdir / f"acked_{split}"
        acked = list(_stream_rows(f"{BUCKET}/{day}/video_acked_{day}.csv", ta))
        ch = chunks_of_day(_stream_rows(f"{BUCKET}/{day}/video_sent_{day}.csv", ts), acked)
        del acked
        for sid, c in ch.items():
            for nm, cap, rtt, filled in session_windows4(sid, c):
                total += 1
                item = (tuple(-ord(x) for x in _order_key(nm)), nm, cap.astype(np.float32), rtt.astype(np.float32),
                        filled)
                if len(heap) < keep:
                    heapq.heappush(heap, item)
                elif item[0] > heap[0][0]:
                    heapq.heapreplace(heap, item)
        for p in (ts, ta):
            p.unlink(missing_ok=True)
        print(f"[puffer4 {split}] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    kept = sorted(heap, key=lambda it: _order_key(it[1]))
    names = [k[1] for k in kept]
    old = CACHE / "windows_dev.npz"
    if split == "dev" and old.exists():
        prev = [str(x) for x in np.load(old)["names"]]
        if names[:len(prev)] != prev:
            raise SystemExit("dev-select positions differ from the PREREG3 dev windows; refusing")
    out = CACHE / f"windows4_{split}.npz"
    np.savez_compressed(out, names=np.array(names), cap=np.array([k[2] for k in kept], dtype=np.float64),
                        rtt=np.array([k[3] for k in kept], dtype=np.float64),
                        rtt_filled_s=np.array([k[4] for k in kept]), total_windows=np.array(total))
    (CACHE / f"windows4_{split}.json").write_text(json.dumps({"split": split, "kept": len(kept), "seen": total,
                                                              "rtt_filled_seconds": int(sum(k[4] for k in kept))}))
    print(f"[puffer4 {split}] wrote {out}: first {len(kept)} of {total} windows in hash order", flush=True)
    return out


def load(split: str, positions: range | None = None) -> list[Any]:
    """The split's PREREG4 windows as abr Trace objects (optionally only the given hash-order positions)."""
    from abr.data.traces import Trace, TraceSample
    z = np.load(CACHE / f"windows4_{split}.npz")
    idx = list(positions) if positions is not None else range(len(z["names"]))
    return [Trace(name=str(z["names"][i]), seed=0,
                  samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                                            packet_loss=0.0, cross_traffic=0.0) for b, r in zip(z["cap"][i], z["rtt"][i])))
            for i in idx]


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "build" and sys.argv[2] in ("train", "dev"):
        build(sys.argv[2])
    else:
        raise SystemExit(__doc__)
