#!/usr/bin/env python3
"""Draw RP9's sealed week from the never-read Puffer months of 2022-2024 (PREREG_RP9.md section 2).

    python pipeline/draw_rp9.py      # writes p9_runs/draw_rp9.json; reads file metadata only (HTTP HEAD), never data

draw9.py's rule with draw9's never-read set minus the two months PREREG9 then read (2023-05 confirm9, 2024-06
test9): the remaining months are shuffled with random.Random(SEED); the week is days 1-7 of the first month in
that order whose seven day files of video_sent and video_acked are all non-empty.
"""
from __future__ import annotations

import json
import random
from pathlib import Path

import draw9

SEED = 20261024
READ = draw9.READ | {"2023-05", "2024-06"}
OUT = Path(__file__).resolve().parent / "p9_runs" / "draw_rp9.json"


def months() -> list[str]:
    return [f"{y}-{m:02d}" for y in (2022, 2023, 2024) for m in range(1, 13) if f"{y}-{m:02d}" not in READ]


def main() -> None:
    order = months()
    random.Random(SEED).shuffle(order)
    skipped = []
    for m in order:
        if draw9.complete(m):
            chosen = m
            break
        skipped.append(m)
    else:
        raise SystemExit("no complete never-read month")
    out = {"seed": SEED, "never_read": months(), "order": order, "skipped_incomplete": skipped, "rp9": f"{chosen}-01"}
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("rp9", "skipped_incomplete")}))


if __name__ == "__main__":
    main()
