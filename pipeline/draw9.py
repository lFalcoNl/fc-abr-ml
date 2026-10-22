#!/usr/bin/env python3
"""Draw PREREG9's sealed weeks (confirm9, test9) from the never-read Puffer months of 2022-2024 (PREREG9 section 2).

    python pipeline/draw9.py        # writes p9_runs/draw9.json; reads file metadata only (HTTP HEAD), never data

The never-read months are every month of 2022-2024 except those any study here has read or reserved: 2022-01 (TRAIN),
02 (dev6), 03 (PREREG3 dev), 04 (PREREG5 dev5), 06 (PREREG3/4 test), 07 (devcheck), 09 (test5), 11 (confirm6);
2023-01 (test6), 03 (test7), 08 (RP1), 09 (RP2), 10 (confirm8); 2024-01 (test8). They are shuffled with
random.Random(SEED); confirm9 is the first month in that order whose days 1-7 all have non-empty video_sent and
video_acked files, test9 the next one. A week is days 1-7 (Puffer's day files run 11:00 to 11:00 UTC).
"""
from __future__ import annotations

import json
import random
import urllib.request
from pathlib import Path

SEED = 20261022
READ = {"2022-01", "2022-02", "2022-03", "2022-04", "2022-06", "2022-07", "2022-09", "2022-11",
        "2023-01", "2023-03", "2023-08", "2023-09", "2023-10", "2024-01"}
BUCKET = "https://storage.googleapis.com/puffer-data-release"
OUT = Path(__file__).resolve().parent / "p9_runs" / "draw9.json"


def months() -> list[str]:
    return [f"{y}-{m:02d}" for y in (2022, 2023, 2024) for m in range(1, 13) if f"{y}-{m:02d}" not in READ]


def size(day: str, kind: str) -> int:
    req = urllib.request.Request(f"{BUCKET}/{day}/{kind}_{day}.csv", method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return int(r.headers.get("x-goog-stored-content-length") or r.headers.get("Content-Length") or 0)
    except Exception:                                      # a missing file counts as empty
        return 0


def complete(month: str) -> bool:
    import datetime as dt
    first = dt.date.fromisoformat(f"{month}-01")
    for d in range(7):
        a, b = first + dt.timedelta(days=d), first + dt.timedelta(days=d + 1)
        day = f"{a.isoformat()}T11_{b.isoformat()}T11"
        if not all(size(day, k) > 0 for k in ("video_sent", "video_acked")):
            return False
    return True


def main() -> None:
    order = months()
    random.Random(SEED).shuffle(order)
    chosen, skipped = [], []
    for m in order:
        if complete(m):
            chosen.append(m)
        else:
            skipped.append(m)
        if len(chosen) == 2:
            break
    out = {"seed": SEED, "never_read": months(), "order": order, "skipped_incomplete": skipped,
           "confirm9": f"{chosen[0]}-01", "test9": f"{chosen[1]}-01"}
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("confirm9", "test9", "skipped_incomplete")}))


if __name__ == "__main__":
    main()
