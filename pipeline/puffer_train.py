#!/usr/bin/env python3
"""Memory-bounded builder for the Puffer TRAIN split only (PREREG3 section 1.1 rule, unchanged).

    cd abr_v2 && python ../pipeline/puffer_train.py

puffer.build("train") keeps every window of 14 days in memory and was killed for memory on 2026-10-14. This
uses the same locked functions (puffer._fetch, puffer.chunks_of_day, puffer.session_windows) but streams
each gzip CSV and writes one file per day, datasets/puffer/train_<day>.npz (float32), so the windows are
exactly those of the rule. Never used for dev or test (those keep puffer.build / sealed_eval3.py).
"""
from __future__ import annotations

import csv
import gzip
import io
from pathlib import Path
from typing import Any

import numpy as np

import puffer


def _stream(path: Path):  # type: ignore[no-untyped-def]
    with open(path, "rb") as fb:
        gz = fb.read(2) == b"\x1f\x8b"
    fh: Any = gzip.open(path, "rt") if gz else open(path)
    with fh:
        rd = csv.reader(fh)
        head = next(rd)
        for row in rd:
            yield dict(zip(head, row))


def main() -> None:
    for day in puffer.SPLITS3["train"]:
        out = puffer.CACHE / f"train_{day}.npz"
        if out.exists():
            continue
        ch = puffer.chunks_of_day(_stream(puffer._fetch(day, "video_sent")), _stream(puffer._fetch(day, "video_acked")))
        names, caps, rtts = [], [], []
        for sid in list(ch):
            for nm, cap, rtt in puffer.session_windows(sid, ch.pop(sid)):
                names.append(nm)
                caps.append(cap.astype(np.float32))
                rtts.append(rtt.astype(np.float32))
        np.savez_compressed(out, names=np.array(names), cap=np.array(caps), rtt=np.array(rtts))
        print(f"[puffer train] {day}: {len(names)} windows -> {out.name}", flush=True)


def load_sample(n: int) -> list[Any]:
    """A fixed sample of n train windows: all days, ordered by the PREREG3 hash key, first n."""
    from abr.data.traces import Trace, TraceSample
    names, caps, rtts = [], [], []
    for day in puffer.SPLITS3["train"]:
        z = np.load(puffer.CACHE / f"train_{day}.npz")
        names += [str(x) for x in z["names"]]
        caps += list(z["cap"])
        rtts += list(z["rtt"])
    order = sorted(range(len(names)), key=lambda i: puffer._order_key(names[i]))[:n]
    return [Trace(name=names[i], seed=0, samples=tuple(
        TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0,
                    cross_traffic=0.0) for b, r in zip(caps[i], rtts[i]))) for i in order]


if __name__ == "__main__":
    main()
