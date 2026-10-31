#!/usr/bin/env python3
"""Draw R13's two sealed weeks from the never-read Puffer months of 2022-2024 (PREREG_R13.md section 4).

    python pipeline/draw_r13.py      # writes p13_runs/draw_r13.json; reads file metadata only (HTTP HEAD), never data

draw_s11.py's rule with S11's week removed from the never-read set (2024-08, burned when its look was stopped; 2024-04
(RP10) and 2024-07 (RP9) were already out): the remaining 17 months are shuffled with random.Random(SEED); the first
month in that order whose days 1-7 all have non-empty video_sent and video_acked files gives the simulator's week
(``s13``), the second the real browser's (``rp13``). Two weeks, so that the browser's week is read by no look before
its own. Run once, after PREREG_R13.md, the gates and the lock are committed.
"""
from __future__ import annotations

import json
import random
from pathlib import Path

import draw9
import draw_s11

SEED = 20261113
READ = draw_s11.READ | {"2024-08"}
OUT = Path(__file__).resolve().parent / "p13_runs" / "draw_r13.json"


def months() -> list[str]:
    return [f"{y}-{m:02d}" for y in (2022, 2023, 2024) for m in range(1, 13) if f"{y}-{m:02d}" not in READ]


def main() -> None:
    if OUT.exists():
        raise SystemExit(f"{OUT.name} exists: the weeks are drawn once")
    assert not {"2024-04", "2024-07", "2024-08"} & set(months())
    order = months()
    random.Random(SEED).shuffle(order)
    chosen, skipped = [], []
    for m in order:
        if draw9.complete(m):
            chosen.append(m)
        else:
            skipped.append(m)
        if len(chosen) == 2:
            break
    else:
        raise SystemExit("fewer than two complete never-read months")
    out = {"seed": SEED, "never_read": months(), "order": order, "skipped_incomplete": skipped,
           "s13": f"{chosen[0]}-01", "rp13": f"{chosen[1]}-01"}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("s13", "rp13", "skipped_incomplete")}))


if __name__ == "__main__":
    main()
