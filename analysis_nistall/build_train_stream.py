#!/usr/bin/env python3
"""Disk-light build of the first N PREREG3 TRAIN windows in hash order (N = 2000, AMENDMENT_FUGU.md).

pipeline/puffer.py build train keeps every raw day on disk (served decompressed, 0.5 to 0.9 GB per day; the
14 train days do not fit here). This builder uses the SAME locked trace-rule functions of puffer.py
(chunks_of_day, session_windows, _order_key, SPLITS3) unchanged, downloads one day at a time gzip-encoded,
streams it, keeps only the N windows with the smallest hash keys over all 14 days (equal to the first N of
puffer.build's hash order), and deletes the day before the next. Writes datasets/puffer/windows_train_first2000.npz.
"""
import csv, gzip, heapq, io, sys, urllib.request
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import puffer  # noqa: E402

N = 2000


def stream_rows(url: str, tmp: Path):
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=900) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)
    with open(tmp, "rb") as f:
        gz = f.read(2) == b"\x1f\x8b"
    fh = gzip.open(tmp, "rt", newline="") if gz else open(tmp, "rt", newline="")
    rd = csv.reader(fh)
    head = next(rd)
    for row in rd:
        yield dict(zip(head, row))
    fh.close()


def main():
    tmpdir = puffer.CACHE / "_stream"
    tmpdir.mkdir(parents=True, exist_ok=True)
    heap: list = []                       # max-heap via negated key order: keep the N smallest keys
    total = 0
    for day in puffer.SPLITS3["train"]:
        ts, ta = tmpdir / "sent", tmpdir / "acked"
        acked = list(stream_rows(f"{puffer.BUCKET}/{day}/video_acked_{day}.csv", ta))
        ch = puffer.chunks_of_day(stream_rows(f"{puffer.BUCKET}/{day}/video_sent_{day}.csv", ts), acked)
        del acked
        for sid, c in ch.items():
            for nm, cap, rtt in puffer.session_windows(sid, c):
                total += 1
                key = puffer._order_key(nm)
                item = (tuple(-ord(x) for x in key), nm, cap.astype(np.float32), rtt.astype(np.float32))
                if len(heap) < N:
                    heapq.heappush(heap, item)
                elif item[0] > heap[0][0]:
                    heapq.heapreplace(heap, item)
        for p in (ts, ta):
            p.unlink(missing_ok=True)
        print(f"[train stream] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    kept = sorted(heap, key=lambda it: puffer._order_key(it[1]))
    out = puffer.CACHE / "windows_train_first2000.npz"
    np.savez_compressed(out, names=np.array([k[1] for k in kept]), cap=np.array([k[2] for k in kept], dtype=np.float64),
                        rtt=np.array([k[3] for k in kept], dtype=np.float64), total_train_windows=np.array(total))
    print(f"[train stream] wrote {out}: first {len(kept)} of {total} TRAIN windows in hash order", flush=True)


main()
