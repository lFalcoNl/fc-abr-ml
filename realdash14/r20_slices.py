#!/usr/bin/env python3
"""R20 browser slices: deterministic split of the browser windows of draw20 into W slices balanced by EXPECTED duration, and the per-window arm
order (seeded permutation of the sorted arm slots, seed sha256("20:" + list id), the R17-R19 rule with prefix 20:). Every worker computes the same
split from the same inputs; nothing here reads an outcome.

Expected duration of a window (seconds, inputs only): n_arms * (OVERHEAD_S + play_s + extra), extra = max(0, play_s * R0 / mean_cap - play_s): the
time the lowest rung (R0 kbps of media_spec.json) would need beyond play_s at the window's mean capacity (a proxy for stall time on slow links).
Split: longest-processing-time greedy (windows by expected duration descending, ties by list id; each to the slice with the smallest load, ties by
the lowest slice number).  A replay list (R20_REPLAY_LIST, whole windows) bypasses the split: all listed windows, replay index rep.

    python3 -I realdash14/r20_slices.py --tier-json DRAW.json --windows-npz PREFIX --arms a,b,... --W 44 --K 3 --out JOBS.json
    python3 -I realdash14/r20_slices.py ... --plan                 # loads and counts of all W slices (for the freeze manifest / worker map)
Options: --replay-list FILE (json list of window ids or of {"w": id}), --rep N (default 0, replays 1), --exclude-ids FILE (reassigned slice: leave
out the windows already rowed on claude/r20-K), --ids FILE (local test: only these ids,
browser flag ignored), --play-s (default 100)."""
from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OVERHEAD_S = 25.0
PREFIX = "20:"


def hash_order(arms, wid: int, prefix: str = PREFIX) -> list[str]:
    order = sorted(arms)
    random.Random(int(hashlib.sha256(f"{prefix}{wid}".encode()).hexdigest(), 16)).shuffle(order)
    return order


def lowest_rung_kbps() -> float:
    return float(json.loads((HERE / "media14" / "media_spec.json").read_text())["bitrates_kbps"][0])


def browser_ids(tier: dict, ids_file: str | None) -> list[int]:
    if ids_file:
        return sorted({int(x) for x in json.loads(Path(ids_file).read_text())})
    ws = tier["windows"]
    if not all("browser" in w for w in ws):
        raise SystemExit("tier json has no browser flags (not a draw20.json): give --ids for a local test")
    return sorted(int(w["i"]) for w in ws if w["browser"])


def expected(ids: list[int], npz: Path, n_arms: int, play_s: float) -> dict[int, float]:
    z = np.load(npz)
    pos = {int(i): k for k, i in enumerate(z["ids"])}
    r0 = lowest_rung_kbps()
    out = {}
    for i in ids:
        c = float(np.mean(z["cap"][pos[i]]))
        extra = max(0.0, play_s * r0 / max(c, 1e-6) - play_s)
        out[i] = round(n_arms * (OVERHEAD_S + play_s + extra), 3)
    return out


def split(est: dict[int, float], W: int) -> list[list[int]]:
    loads = [0.0] * W
    sl: list[list[int]] = [[] for _ in range(W)]
    for i in sorted(est, key=lambda i: (-est[i], i)):
        k = min(range(W), key=lambda k: (loads[k], k))
        sl[k].append(i)
        loads[k] += est[i]
    return [sorted(s) for s in sl]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier-json", required=True)
    ap.add_argument("--windows-npz", required=True, help="selwin prefix (r19_tier_convert output): PREFIX.npz")
    ap.add_argument("--arms", required=True)
    ap.add_argument("--W", type=int, default=44)
    ap.add_argument("--K", type=int, default=-1)
    ap.add_argument("--out", default="")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--replay-list", default="")
    ap.add_argument("--exclude-ids", default="", help="json list of window ids to leave out of slice K (a reassigned slice: the windows its first worker already rowed)")
    ap.add_argument("--rep", type=int, default=0)
    ap.add_argument("--ids", default="")
    ap.add_argument("--play-s", type=float, default=100.0)
    a = ap.parse_args()
    arms = a.arms.split(",")
    tier = json.loads(Path(a.tier_json).read_text())
    ids = browser_ids(tier, a.ids or None)
    npz = Path(a.windows_npz).with_suffix(".npz")
    est = expected(ids, npz, len(arms), a.play_s)
    names = {int(w["i"]): w["name"] for w in tier["windows"]}
    if a.replay_list:
        raw = json.loads(Path(a.replay_list).read_text())
        mine = sorted({int(x["w"] if isinstance(x, dict) else x) for x in raw})
        bad = [i for i in mine if i not in est]
        if bad:
            raise SystemExit(f"replay list names windows outside the browser tier: {bad[:5]}")
        K, rep = "replay", max(1, a.rep)
    else:
        if not 0 < a.W <= len(ids):
            raise SystemExit(f"W must be in 1..{len(ids)}")
        slices = split(est, a.W)
        if a.plan:
            loads = [sum(est[i] for i in s) for s in slices]
            print(json.dumps({"W": a.W, "n_windows": len(ids), "arms": arms, "order_rule": f"sha256('{PREFIX}' + list id) permutation of the sorted arms",
                              "max_load_h": round(max(loads) / 3600, 2), "min_load_h": round(min(loads) / 3600, 2),
                              "slices": {str(k): {"n": len(s), "expected_h_one_lane": round(loads[k] / 3600, 2), "first_ids": s[:3]} for k, s in enumerate(slices)}}))
            return
        if not 0 <= a.K < a.W:
            raise SystemExit(f"K must be in 0..{a.W - 1}")
        mine, K, rep = slices[a.K], a.K, a.rep
        if a.exclude_ids:                                        # slice membership is unchanged; only already-rowed windows are left out
            ex = {int(x) for x in json.loads(Path(a.exclude_ids).read_text())}
            mine = [i for i in mine if i not in ex]
    jobs = [{"w": i, "rep": rep, "order": hash_order(arms, i), "name": names[i], "est_s": est[i]} for i in mine]
    body = {"kind": "r20", "slice": K, "W": a.W, "arms": arms, "tier_json_sha256": hashlib.sha256(Path(a.tier_json).read_bytes()).hexdigest(), "jobs": jobs}
    Path(a.out).write_text(json.dumps(body, indent=0) + "\n")
    print(f"R20_SLICE {K}: {len(jobs)} windows, expected {sum(j['est_s'] for j in jobs) / 3600:.2f} h on one lane")


if __name__ == "__main__":
    main()
