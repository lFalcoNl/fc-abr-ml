#!/usr/bin/env python3
"""R15 extended training windows "train15x" (DECISIONS 2026-11-05 15:36Z), one month at a time.

    cd abr_v2 && python ../pipeline/r15/train15x.py build 2021-07 OUTDIR     # one month -> OUTDIR/train15x_2021-07_c*.npz
    cd abr_v2 && python ../pipeline/r15/train15x.py days                     # the day list

Days: 2021-07-01..2021-12-31 and 2022-01-15..2022-01-31 (Puffer day files <d>T11_<d+1>T11). Nothing in the
2022-2024 draw universe outside 2022-01 (already EXCLUDED, TRAIN month) is read.
Trace rule, windowing (240 s), hash order and RTT filling are puffer4/puffer6's locked functions
(chunks_of_day, session_windows4, _order_key, _stream_rows); per month the first CAP windows in hash order are kept.
Difference from puffer6.build: a day whose files are missing (404) or empty is skipped and recorded, not fatal.
Windows of protected recordings (W3 lists, names only) are dropped before the cap; the drop count is recorded.
Output per month: chunks of CHUNK windows (hash order), keys as windows6_*.npz (names, cap, rtt, rtt_filled_s,
total_windows) plus month.json with counts and sha256.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import heapq
import json
import sys
import urllib.error
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "r14" / "w4"))
from puffer import _order_key, chunks_of_day  # noqa: E402
from puffer4 import BUCKET, _stream_rows, session_windows4  # noqa: E402

CAP = 15000
CHUNK = 5000
RANGES = ((dt.date(2021, 7, 1), dt.date(2021, 12, 31)), (dt.date(2022, 1, 15), dt.date(2022, 1, 31)))


def days(month: str | None = None) -> list[str]:
    out = []
    for a, b in RANGES:
        d = a
        while d <= b:
            if month is None or f"{d:%Y-%m}" == month:
                out.append(f"{d}T11_{d + dt.timedelta(days=1)}T11")
            d += dt.timedelta(days=1)
    return out


def protected_recs() -> set[str]:
    p = HERE / "protected_recs.json"
    return set(json.loads(p.read_text())["recordings"]) if p.exists() else set()


def build(month: str, outdir: Path) -> dict:
    from draw14 import is_slow
    ds = days(month)
    if not ds:
        raise SystemExit(f"{month} is not a train15x month")
    prot = protected_recs()
    outdir.mkdir(parents=True, exist_ok=True)
    tmp = outdir / "_stream"
    tmp.mkdir(exist_ok=True)
    heap, total, dropped, skipped, per_day = [], 0, 0, {}, {}
    for day in ds:
        ts, ta = tmp / "sent", tmp / "acked"
        try:
            ch = chunks_of_day(_stream_rows(f"{BUCKET}/{day}/video_sent_{day}.csv", ts),
                               _stream_rows(f"{BUCKET}/{day}/video_acked_{day}.csv", ta))
        except urllib.error.HTTPError as e:
            skipped[day] = f"HTTP {e.code}"
            ch = {}
        n0 = total
        for sid, c in ch.items():
            for nm, cap, rtt, filled in session_windows4(sid, c):
                if nm.split("#")[0] in prot:
                    dropped += 1
                    continue
                total += 1
                item = (tuple(-ord(x) for x in _order_key(nm)), nm, cap.astype(np.float32), rtt.astype(np.float32), filled)
                if len(heap) < CAP:
                    heapq.heappush(heap, item)
                elif item[0] > heap[0][0]:
                    heapq.heapreplace(heap, item)
        if not ch and day not in skipped:
            skipped[day] = "no chunks (empty day file)"
        per_day[day] = total - n0
        del ch
        for p in (ts, ta):
            p.unlink(missing_ok=True)
        print(f"[train15x {month}] {day}: {total - n0} windows ({total} seen, keeping {len(heap)})", flush=True)
    tmp.rmdir()
    kept = sorted(heap, key=lambda it: _order_key(it[1]))
    names = [k[1] for k in kept]
    cap = np.array([k[2] for k in kept], dtype=np.float64)
    chunks = []
    for ci, a in enumerate(range(0, len(kept), CHUNK)):
        sl = slice(a, a + CHUNK)
        f = outdir / f"train15x_{month}_c{ci}.npz"
        np.savez_compressed(f, names=np.array(names[sl]), cap=cap[sl],
                            rtt=np.array([k[3] for k in kept[sl]], dtype=np.float64),
                            rtt_filled_s=np.array([k[4] for k in kept[sl]]), total_windows=np.array(total))
        chunks.append({"file": f.name, "windows": len(names[sl]), "first": a,
                       "bytes": f.stat().st_size, "sha256": hashlib.sha256(f.read_bytes()).hexdigest()})
    slow = sum(is_slow(c) for c in cap)
    rec = {"split": "train15x", "month": month, "days": ds, "days_skipped": skipped, "windows_per_day": per_day,
           "seen": total, "kept": len(kept), "cap": CAP, "recordings": len({n.split('#')[0] for n in names}),
           "slow": int(slow), "slow_share": round(slow / max(len(kept), 1), 4), "slow_rule": "draw14.is_slow (R14)",
           "protected_recordings_checked": len(prot), "protected_windows_dropped": dropped,
           "names_sha256": hashlib.sha256("\n".join(names).encode()).hexdigest(), "chunks": chunks}
    (outdir / f"train15x_{month}.json").write_text(json.dumps(rec, indent=1))
    print(json.dumps({k: v for k, v in rec.items() if k not in ("days", "windows_per_day", "chunks")}), flush=True)
    return rec


if __name__ == "__main__":
    if sys.argv[1:2] == ["days"]:
        print("\n".join(days()))
    elif len(sys.argv) == 4 and sys.argv[1] == "build":
        build(sys.argv[2], Path(sys.argv[3]))
    else:
        raise SystemExit(__doc__)
