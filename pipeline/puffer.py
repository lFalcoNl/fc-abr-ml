#!/usr/bin/env python3
"""Puffer traces for PREREG3 (section 1.1): chunk logs -> per-second capacity -> 240 s windows.

    cd abr_v2 && python ../pipeline/puffer.py build <train|dev>     # download the split's days, build windows
    (the test split is built only by sealed_eval3.py, after the run is logged)

Days are fixed in SPLITS3 below and in PREREG3.md. Raw day files are cached under datasets/puffer/<day>/
(gitignored); built windows under datasets/puffer/windows_<split>.npz.
"""
from __future__ import annotations

import csv
import datetime as dt
import gzip
import hashlib
import io
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np

from common import REPO

BUCKET = "https://storage.googleapis.com/puffer-data-release"
CACHE = REPO / "datasets" / "puffer"
WINDOW_S = 240
GAP_S = 10.0
KEEP = {"train": None, "dev": 1500, "test": 1000}


def _days(first: str, n: int) -> list[str]:
    d0 = dt.date.fromisoformat(first)
    out = []
    for i in range(n):
        a, b = d0 + dt.timedelta(days=i), d0 + dt.timedelta(days=i + 1)
        out.append(f"{a.isoformat()}T11_{b.isoformat()}T11")
    return out


SPLITS3 = {"train": _days("2022-01-01", 14), "dev": _days("2022-03-01", 7), "test": _days("2022-06-01", 7)}


def _fetch(day: str, kind: str) -> Path:
    p = CACHE / day / f"{kind}_{day}.csv"
    if not p.exists() or p.stat().st_size == 0:
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".part")
        with urllib.request.urlopen(f"{BUCKET}/{day}/{kind}_{day}.csv", timeout=600) as r, open(tmp, "wb") as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
        tmp.rename(p)
    return p


def _rows(path: Path):
    raw = path.read_bytes()
    text = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
    rd = csv.reader(io.StringIO(text.decode()))
    head = next(rd)
    for row in rd:
        yield dict(zip(head, row))


def chunks_of_day(sent: Any, acked: Any) -> dict[str, list[tuple[float, float, float, float, float]]]:
    """session_id -> [(send_s, ack_s, size_bytes, rtt_us, delivery_rate_Bps)] sorted by send time.

    sent/acked: iterables of dict rows with the Puffer column names. Chunks with no ack or a non-positive
    duration are dropped (PREREG3 section 1.1)."""
    ack: dict[tuple[str, str, str], float] = {}
    for r in acked:
        ack[(r["session_id"], r["index"], r["video_ts"])] = int(r["time (ns GMT)"]) / 1e9
    out: dict[str, list] = defaultdict(list)
    for r in sent:
        k = (r["session_id"], r["index"], r["video_ts"])
        if k not in ack:
            continue
        t0, t1 = int(r["time (ns GMT)"]) / 1e9, ack[k]
        if t1 - t0 <= 0:
            continue
        out[r["session_id"]].append((t0, t1, float(r["size"]), float(r["rtt"]), float(r["delivery_rate"])))
    for v in out.values():
        v.sort()
    return out


def session_windows(sid: str, ch: list[tuple[float, float, float, float, float]]) -> list[tuple[str, np.ndarray, np.ndarray]]:
    """(name, capacity kbit/s per second, rtt ms per second) for every 240 s window of one session."""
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
            tp = 8.0 * size / (t1 - t0) / 1000.0
            a, b = int(np.floor(t0 - start)), int(np.ceil(t1 - start))
            a, b = max(a, 0), min(b, n)
            cap_sum[a:b] += tp
            cap_cnt[a:b] += 1
            rtt[a:b] = rtt_us / 1000.0
            s = max(int(np.floor(t0 - start)), 0)
            if s < n:
                last_rate[s] = rate * 8.0 / 1000.0
                last_rtt[s] = rtt_us / 1000.0
        # carry the most recent sent chunk's delivery_rate / rtt forward over idle seconds
        for arr in (last_rate, last_rtt):
            for i in range(1, n):
                if np.isnan(arr[i]):
                    arr[i] = arr[i - 1]
        cap = np.where(cap_cnt > 0, cap_sum / np.maximum(cap_cnt, 1), last_rate)
        rtt = np.where(np.isnan(rtt), last_rtt, rtt)
        cap = np.nan_to_num(cap, nan=0.0)
        rtt = np.nan_to_num(rtt, nan=45.0)
        for k in range(n // WINDOW_S):
            sl = slice(k * WINDOW_S, (k + 1) * WINDOW_S)
            out.append((f"puffer/{sid}#{pi}.{k}", cap[sl].copy(), rtt[sl].copy()))
    return out


def _order_key(name: str) -> str:
    sid, rest = name[len("puffer/"):].split("#", 1)
    return hashlib.sha256(f"{sid}#{rest}".encode()).hexdigest()


def build(split: str) -> Path:
    names, caps, rtts = [], [], []
    for day in SPLITS3[split]:
        ch = chunks_of_day(_rows(_fetch(day, "video_sent")), _rows(_fetch(day, "video_acked")))
        for sid, c in ch.items():
            for nm, cap, rtt in session_windows(sid, c):
                names.append(nm)
                caps.append(cap)
                rtts.append(rtt)
        print(f"[puffer {split}] {day}: {len(names)} windows so far", flush=True)
    order = sorted(range(len(names)), key=lambda i: _order_key(names[i]))
    if KEEP[split] is not None:
        order = order[:KEEP[split]]
    out = CACHE / f"windows_{split}.npz"
    np.savez_compressed(out, names=np.array([names[i] for i in order]), cap=np.array([caps[i] for i in order]),
                        rtt=np.array([rtts[i] for i in order]))
    print(f"[puffer {split}] kept {len(order)} windows -> {out}", flush=True)
    return out


def load(split: str) -> list[Any]:
    """The split's windows as abr Trace objects (capacity in kbit/s, rtt in ms)."""
    from abr.data.traces import Trace, TraceSample
    z = np.load(CACHE / f"windows_{split}.npz")
    return [Trace(name=str(n), seed=0, samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0,
                                                                 jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                                                     for b, r in zip(cap, rtt)))
            for n, cap, rtt in zip(z["names"], z["cap"], z["rtt"])]


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "build" and sys.argv[2] in ("train", "dev"):
        build(sys.argv[2])
    else:
        raise SystemExit(__doc__)
