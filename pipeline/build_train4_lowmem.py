#!/usr/bin/env python3
"""Low-memory rebuild of the PREREG4 TRAIN windows (datasets/puffer/windows4_train.npz).

    cd abr_v2 && python ../pipeline/build_train4_lowmem.py

Identical to ``puffer4.build("train")`` (it calls the same locked functions: _stream_rows, chunks_of_day,
session_windows4, _order_key, with the same splits, keep count and output format) except that the day's acknowledgement
rows are passed to chunks_of_day as the stream instead of first being collected into a list of dictionaries, which
needs about 14 GB on the largest days (the original run was killed by the out-of-memory killer on 2022-01-09 on a
15 GB machine). The result is checked against the sha256 in PREREG4_MANIFEST.json; a mismatch is reported, not hidden.
"""
from __future__ import annotations

import hashlib
import heapq
import json

import numpy as np

import puffer4
from puffer import SPLITS3, _order_key, chunks_of_day
from puffer4 import BUCKET, CACHE, KEEP4, _stream_rows, session_windows4


def main() -> None:
    split = "train"
    keep = KEEP4[split]
    tmpdir = CACHE / "_stream4"
    tmpdir.mkdir(parents=True, exist_ok=True)
    heap: list = []
    total = 0
    for day in SPLITS3[split]:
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
        print(f"[build_train4_lowmem] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    kept = sorted(heap, key=lambda it: _order_key(it[1]))
    out = CACHE / f"windows4_{split}.npz"
    np.savez_compressed(out, names=np.array([k[1] for k in kept]), cap=np.array([k[2] for k in kept], dtype=np.float64),
                        rtt=np.array([k[3] for k in kept], dtype=np.float64),
                        rtt_filled_s=np.array([k[4] for k in kept]), total_windows=np.array(total))
    (CACHE / f"windows4_{split}.json").write_text(json.dumps({"split": split, "kept": len(kept), "seen": total,
                                                              "rtt_filled_seconds": int(sum(k[4] for k in kept))}))
    got = hashlib.sha256(out.read_bytes()).hexdigest()
    want = json.loads((puffer4.PIPE / "PREREG4_MANIFEST.json").read_text())["sha256"].get("datasets/puffer/windows4_train.npz")
    print(f"[build_train4_lowmem] wrote {out}: {len(kept)} of {total}; sha256 {got}; manifest {want}; "
          f"{'MATCH' if got == want else 'DIFFERENT (npz byte layout may differ; compare names and arrays)'}", flush=True)


if __name__ == "__main__":
    main()
