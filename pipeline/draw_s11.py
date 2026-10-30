#!/usr/bin/env python3
"""Draw PREREG_S11's sealed week from the never-read Puffer months of 2022-2024 (PREREG_S11.md).

    python pipeline/draw_s11.py      # writes p11_runs/draw_s11.json; reads file metadata only (HTTP HEAD), never data

draw_rp10.py's rule with RP10's week removed from the never-read set (2024-04, read by RP10): the remaining 18 months
are shuffled with random.Random(SEED); the week is days 1-7 of the first month in that order whose seven day files of
video_sent and video_acked are all non-empty. Run once, after PREREG_S11.md and the gate are committed.
"""
from __future__ import annotations

import json
import random
from pathlib import Path

import draw9
import draw_rp10

SEED = 20261031
READ = draw_rp10.READ | {"2024-04"}
OUT = Path(__file__).resolve().parent / "p11_runs" / "draw_s11.json"


def months() -> list[str]:
    return [f"{y}-{m:02d}" for y in (2022, 2023, 2024) for m in range(1, 13) if f"{y}-{m:02d}" not in READ]


def main() -> None:
    if OUT.exists():
        raise SystemExit(f"{OUT.name} exists: the week is drawn once")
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
    out = {"seed": SEED, "never_read": months(), "order": order, "skipped_incomplete": skipped, "s11": f"{chosen}-01"}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("s11", "skipped_incomplete")}))


if __name__ == "__main__":
    main()
