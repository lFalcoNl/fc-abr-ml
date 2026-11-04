#!/usr/bin/env python3
"""R14: draw the test week and write the per-machine window lists (PREREG_R14_REALWORLD.md section 6).

    python pipeline/r14/w4/draw14.py excluded           # print the excluded months with reasons (no network)
    python pipeline/r14/w4/draw14.py draw               # called by freeze_draw14.sh only, after the seed commit

Reads file metadata only (HTTP HEAD of Puffer's public bucket, as draw9.complete), never data. The universe is every
month of 2022-2024 (the universe of every earlier draw here); EXCLUDED holds each month any study in this repo has
read, reserved, drawn or burned, with its source; the rest are the never-read months. They are shuffled with
random.Random(SEED), SEED read from the committed seed14.json; the week is days 1-7 of the first month in that order
whose days 1-7 all have non-empty video_sent and video_acked files.

Window lists: windows i = 0..N-1 (the first N of the week in hash order, PREREG4's trace rule via puffer6, built by
the harness after the draw); machine of window i = (i // 5) % 50; segment = 0 if i < N/2 else 1 (each machine pushes
after its segment-0 windows and again at the end); the 5 arms of window i play in arm_order(SEED, i).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import random
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
FREEZE = HERE / "freeze"
SEED_FILE = FREEZE / "seed14.json"
DRAW_FILE = FREEZE / "draw14.json"
WIN_DIR = FREEZE / "windows"
BUCKET = "https://storage.googleapis.com/puffer-data-release"
MACHINES = 50
BLOCK = 5
SEGMENTS = 2

# month -> why it is out. Sources: pipeline/draw9.py READ (+ puffer.py, puffer5/6/8.py, gate7, gate_rp1/rp2),
# p9_runs/draw9.json, p9_runs/draw_rp9.json, p11_runs/draw_rp10.json, p11_runs/draw_s11.json, p13_runs/draw_r13.json,
# LEDGER.jsonl (R11-start: rp9 burned; S11 abandoned: 2024-08 burned; 2026-11-03T20:10Z: RP13's week burned).
EXCLUDED = {
    "2022-01": "TRAIN (puffer.SPLITS3 train, 14 days; train6)",
    "2022-02": "dev6 (puffer6, from 2022-02-15)",
    "2022-03": "PREREG3 dev (puffer.SPLITS3 dev)",
    "2022-04": "PREREG5 dev5 (puffer5)",
    "2022-06": "PREREG3/4 test (puffer.SPLITS3 test)",
    "2022-07": "devcheck (puffer8)",
    "2022-09": "test5 (puffer5)",
    "2022-11": "confirm6 (puffer6)",
    "2023-01": "test6 (puffer6)",
    "2023-02": "test13 (draw_r13.json; R13 simulator test look, read)",
    "2023-03": "test7 (gate7)",
    "2023-05": "confirm9 (draw9.json)",
    "2023-08": "RP1 (gate_rp1)",
    "2023-09": "RP2 (gate_rp2)",
    "2023-10": "confirm8 (puffer8)",
    "2023-11": "confirm13 (draw_r13.json; R13 simulator confirm look, read)",
    "2023-12": "rp13 (draw_r13.json; RP13 browser look; BURNED, R14 dev data)",
    "2024-01": "test8 (puffer8)",
    "2024-04": "rp10 (draw_rp10.json; RP10 browser look)",
    "2024-05": "devweek14 (draw_devweek14.json; R14 dev-holdout + confirm + stage B; BURNED for registered looks)",
    "2024-06": "test9 (draw9.json)",
    "2024-07": "rp9 (draw_rp9.json; BURNED at R11-start, R14 dev data)",
    "2024-08": "s11 (draw_s11.json; look stopped, counts as read: burned)",
}


def never_read() -> list[str]:
    return [f"{y}-{m:02d}" for y in (2022, 2023, 2024) for m in range(1, 13) if f"{y}-{m:02d}" not in EXCLUDED]


def _size(day: str, kind: str) -> int:
    req = urllib.request.Request(f"{BUCKET}/{day}/{kind}_{day}.csv", method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return int(r.headers.get("x-goog-stored-content-length") or r.headers.get("Content-Length") or 0)
    except Exception:                                      # a missing file counts as empty
        return 0


def complete(month: str) -> bool:
    """Days 1-7 all have non-empty video_sent and video_acked files (metadata only). Test hook: DRAW14_FAKE_COMPLETE
    = comma-separated months treated as the only complete ones (no network); used by the tests only."""
    fake = os.environ.get("DRAW14_FAKE_COMPLETE")
    if fake is not None:
        return month in fake.split(",")
    first = dt.date.fromisoformat(f"{month}-01")
    for d in range(7):
        a, b = first + dt.timedelta(days=d), first + dt.timedelta(days=d + 1)
        day = f"{a.isoformat()}T11_{b.isoformat()}T11"
        if not all(_size(day, k) > 0 for k in ("video_sent", "video_acked")):
            return False
    return True


def owner(i: int) -> int:
    return (i // BLOCK) % MACHINES


def segment(i: int, n: int) -> int:
    return 0 if i < n // 2 else 1


ARMS = ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")


def arm_order(seed: int, i: int) -> list[str]:
    """Play order of the 5 arms on window i: random.Random(f"{seed}:{i}") shuffle (str seeds are deterministic)."""
    a = list(ARMS)
    random.Random(f"{seed}:{i}").shuffle(a)
    return a


def window_lists(n: int, seed: int) -> dict[int, list[list[dict]]]:
    out: dict[int, list[list[dict]]] = {k: [[] for _ in range(SEGMENTS)] for k in range(MACHINES)}
    for i in range(n):
        out[owner(i)][segment(i, n)].append({"i": i, "arm_order": arm_order(seed, i)})
    return out


def _git(*a: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True).stdout.strip()


def draw() -> dict:
    if DRAW_FILE.exists():
        raise SystemExit(f"{DRAW_FILE.name} exists: the week is drawn once")
    if _git("status", "--porcelain"):
        raise SystemExit("working tree dirty: refusing to draw")
    rel = str(SEED_FILE.relative_to(REPO))
    if not _git("log", "-1", "--format=%H", "--", rel):
        raise SystemExit("seed14.json is not committed: refusing to draw")
    seed_rec = json.loads(SEED_FILE.read_text())
    seed, n = int(seed_rec["seed"]), int(seed_rec["N"])
    assert not set(EXCLUDED) & set(never_read())
    order = never_read()
    random.Random(seed).shuffle(order)
    skipped = []
    for m in order:
        if complete(m):
            break
        skipped.append(m)
    else:
        raise SystemExit("no complete never-read month")
    rec = {"seed": seed, "seed_commit": _git("log", "-1", "--format=%H", "--", rel), "N": n,
           "excluded": EXCLUDED, "never_read": never_read(), "order": order, "skipped_incomplete": skipped,
           "week": f"{m}-01", "week_days": f"{m}-01..{m}-07", "machines": MACHINES,
           "owner_rule": "(i // 5) % 50", "segment_rule": "0 if i < N/2 else 1",
           "arm_order_rule": "random.Random(f'{seed}:{i}').shuffle(ARMS)",
           "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    WIN_DIR.mkdir(parents=True, exist_ok=True)
    for k, segs in window_lists(n, seed).items():
        (WIN_DIR / f"m{k:02d}.json").write_text(json.dumps(
            {"machine": k, "week": rec["week"], "N": n, "segments": segs}) + "\n")
    DRAW_FILE.write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: rec[k] for k in ("week", "seed", "N", "skipped_incomplete")}))
    return rec


def main() -> None:
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "excluded":
        print(json.dumps({"excluded": EXCLUDED, "never_read": never_read()}, indent=1))
    elif cmd == "draw":
        draw()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
