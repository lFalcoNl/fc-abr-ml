#!/usr/bin/env python3
"""R20 browser smoke + pilot window lists (plan 5.2 / 5.3), seeded draw, seed 20051. Already-used data only: the R19 browser windows
(pipeline/r19/draw/draw19.json + draw19_windows.npz), HALF A = even window ids. No outcome of any arm is used for the selection.

Window capacity = mean of the first 110 one-second capacity samples (the same statistic as the R20 simulator's capacity bins, tools/tails.py
via headroom trace_features.json "mean"). Stratum = draw19.json "stratum" (draw14.is_slow, re-checked by r19_tier_convert at run time).

Pilot, 260 windows (plan 5.3):  120 slow with 3 <= cap < 20 Mbit/s ("slow_3_20"); 50 slow with cap < 1 ("slow_lt1"); 30 other slow
                                ("slow_other": 1-3 or >= 20); 60 normal, 30 with cap < 20 ("normal_lt20") and 30 with cap >= 20 ("normal_ge20").
Smoke, 40 windows (plan 5.2):   25 slow + 15 normal, uniform among the half-A windows not in the pilot.
Every window comes from a different recording (one window per recording across pilot and smoke), so the recording-clustered bootstrap
has one cluster per window. Draw order: pilot groups in the order above, then smoke slow, smoke normal; within a group the candidate ids are sorted and
sampled with random.Random(20051) (one stream for the whole draw), skipping recordings already used.

Arms per window: ["ml", "r20b"]. Pilot: every window is played twice (replay index 0 and 1); the arm order of replay 0 is a seeded permutation
(seed sha256("20p:<window id>")), replay 1 plays the reverse order (counterbalanced, ABBA over the two replays). Smoke: 1 replay, order seeded by
sha256("20s:<window id>").
Slices: 20 pilot slices (both replays of a window in the same slice; inside a slice all replay-0 jobs come first, then all replay-1 jobs, so the
two replays of a window are apart in time) balanced by expected duration (greedy longest-first); 20 smoke slices of 2 windows (1 slow + 1 normal
where possible, also by expected duration). Expected duration of one session = 100 s of media + 15 s harness overhead + R19 browser ML
start-up + stall time of that window (--scores, already-used R19 browser scores) or 100 + 15 + 3 s when no score is given.

    python3 pipeline/r20/pilot/draw_r20p.py [--scores /home/user/desc_work/work/scores.jsonl.gz] [--out pipeline/r20/pilot]
writes OUT/pilot/slices/S.json, OUT/smoke/slices/S.json (S = 0..19) and OUT/R20P_DRAW.json (manifest with all ids, categories and sha256s).
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import random
from pathlib import Path

import numpy as np

KIT = Path(__file__).resolve().parents[3]
SEED = 20051
ARMS = ["ml", "r20b"]
N_SLICES = 20
PILOT = [("slow_3_20", 120), ("slow_lt1", 50), ("slow_other", 30), ("normal_lt20", 30), ("normal_ge20", 30)]
SMOKE = [("smoke_slow", 25), ("smoke_normal", 15)]
PLAY_S, OVERHEAD_S, DEFAULT_EXTRA_S = 100.0, 15.0, 3.0


def category(stratum: str, cap_mbps: float) -> str:
    if stratum == "slow":
        if cap_mbps < 1.0:
            return "slow_lt1"
        if 3.0 <= cap_mbps < 20.0:
            return "slow_3_20"
        return "slow_other"
    return "normal_lt20" if cap_mbps < 20.0 else "normal_ge20"


def seeded_order(tag: str, wid: int) -> list[str]:
    order = sorted(ARMS)
    random.Random(int(hashlib.sha256(f"{tag}:{wid}".encode()).hexdigest(), 16)).shuffle(order)
    return order


def balance(items: list[tuple[int, float]], n: int) -> list[list[int]]:
    """Greedy longest-first: items (id, cost) -> n bins of ids with near-equal total cost (ties by bin index)."""
    bins: list[list[int]] = [[] for _ in range(n)]
    load = [0.0] * n
    for wid, cost in sorted(items, key=lambda x: (-x[1], x[0])):
        b = min(range(n), key=lambda j: (load[j], len(bins[j]), j))
        bins[b].append(wid)
        load[b] += cost
    return bins


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--draw-dir", default=str(KIT / "pipeline" / "r19" / "draw"))
    ap.add_argument("--scores", default="", help="R19 browser scores (jsonl.gz, already used) for the expected session duration; optional")
    ap.add_argument("--out", default=str(KIT / "pipeline" / "r20" / "pilot"))
    a = ap.parse_args()
    d = Path(a.draw_dir)
    man = json.loads((d / "draw19.json").read_text())
    npz_path = d / "draw19_windows.npz"
    npz_sha = hashlib.sha256(npz_path.read_bytes()).hexdigest()
    assert npz_sha == man["npz_sha256"], "draw19_windows.npz differs from draw19.json npz_sha256"
    z = np.load(npz_path, allow_pickle=False)
    cap = np.asarray(z["cap"], float)[:, :110].mean(1) / 1000.0
    wins = man["windows"]
    assert [int(w["i"]) for w in wins] == list(range(len(wins)))
    rec = {int(w["i"]): w["name"].rsplit("#", 1)[0] for w in wins}
    strat = {int(w["i"]): w["stratum"] for w in wins}
    extra = {}
    if a.scores:
        with gzip.open(a.scores, "rt") as fh:
            for line in fh:
                r = json.loads(line)
                m = (r.get("arms") or {}).get("ml") or {}
                if "startup_time_s" in m:
                    extra[int(r["i"])] = float(m.get("startup_time_s") or 0.0) + float(m.get("stall_duration_s") or 0.0)

    def dur(wid: int) -> float:
        return PLAY_S + OVERHEAD_S + extra.get(wid, DEFAULT_EXTRA_S)

    half_a = [i for i in range(len(wins)) if i % 2 == 0]
    cat = {i: category(strat[i], float(cap[i])) for i in half_a}
    rng = random.Random(SEED)
    used_rec: set[str] = set()
    chosen: dict[str, list[int]] = {}

    def pick(pool: list[int], n: int, label: str) -> None:
        pool = sorted(pool)
        out: list[int] = []
        while len(out) < n:
            cand = [i for i in pool if rec[i] not in used_rec and i not in out]
            if not cand:
                raise SystemExit(f"{label}: only {len(out)} of {n} windows available")
            i = cand[rng.randrange(len(cand))]
            out.append(i)
            used_rec.add(rec[i])
        chosen[label] = sorted(out)

    for label, n in PILOT:
        pick([i for i in half_a if cat[i] == label], n, label)
    pilot_ids = sorted(i for label, _ in PILOT for i in chosen[label])
    rest = [i for i in half_a if i not in set(pilot_ids)]
    pick([i for i in rest if strat[i] == "slow"], SMOKE[0][1], "smoke_slow")
    pick([i for i in rest if strat[i] == "normal"], SMOKE[1][1], "smoke_normal")
    smoke_ids = sorted(chosen["smoke_slow"] + chosen["smoke_normal"])
    assert not set(pilot_ids) & set(smoke_ids) and len(pilot_ids) == 260 and len(smoke_ids) == 40
    lab = {i: label for label, ids in chosen.items() for i in ids}

    out = Path(a.out)
    files: dict[str, str] = {}

    def job(wid: int, rep: int, order: list[str]) -> dict:
        return {"w": wid, "rep": rep, "order": order, "cat": lab[wid], "stratum": strat[wid], "cap_mbps": round(float(cap[wid]), 4), "recording": rec[wid]}

    # pilot
    bins = balance([(i, 2 * len(ARMS) * dur(i)) for i in pilot_ids], N_SLICES)
    (out / "pilot" / "slices").mkdir(parents=True, exist_ok=True)
    for s, ids in enumerate(bins):
        ids = sorted(ids)
        jobs = []
        for rep in (0, 1):
            for wid in ids:
                o = seeded_order("20p", wid)
                jobs.append(job(wid, rep, o if rep == 0 else o[::-1]))
        body = {"kind": "pilot", "slice": s, "seed": SEED, "arms": ARMS, "n_windows": len(ids), "n_jobs": len(jobs),
                "expected_s_one_lane": round(sum(len(ARMS) * dur(j["w"]) for j in jobs), 1), "jobs": jobs}
        p = out / "pilot" / "slices" / f"{s}.json"
        p.write_text(json.dumps(body, indent=1) + "\n")
        files[str(p.relative_to(out))] = hashlib.sha256(p.read_bytes()).hexdigest()
    # smoke: 20 slices x 2 windows (slow paired with normal first, then slow + slow), balanced by duration
    slow_s = sorted(chosen["smoke_slow"], key=lambda i: (-dur(i), i))
    norm_s = sorted(chosen["smoke_normal"], key=lambda i: (dur(i), i))
    pairs = [[slow_s[j], norm_s[j]] for j in range(len(norm_s))]
    rest_slow = slow_s[len(norm_s):]
    pairs += [[rest_slow[j], rest_slow[-1 - j]] for j in range(len(rest_slow) // 2)]
    assert len(pairs) == N_SLICES and sorted(x for p_ in pairs for x in p_) == smoke_ids
    (out / "smoke" / "slices").mkdir(parents=True, exist_ok=True)
    for s, ids in enumerate(pairs):
        jobs = [job(wid, 0, seeded_order("20s", wid)) for wid in sorted(ids)]
        body = {"kind": "smoke", "slice": s, "seed": SEED, "arms": ARMS, "n_windows": len(ids), "n_jobs": len(jobs),
                "expected_s_one_lane": round(sum(len(ARMS) * dur(j["w"]) for j in jobs), 1), "jobs": jobs}
        p = out / "smoke" / "slices" / f"{s}.json"
        p.write_text(json.dumps(body, indent=1) + "\n")
        files[str(p.relative_to(out))] = hashlib.sha256(p.read_bytes()).hexdigest()
    loads = [sum(2 * len(ARMS) * dur(i) for i in b) for b in bins]
    manifest = {"seed": SEED, "source": "pipeline/r19/draw/draw19.json + draw19_windows.npz (R19 browser windows, already used)", "npz_sha256": npz_sha,
                "half": "A (even window ids)", "capacity": "mean of cap[:, :110] / 1000 (Mbit/s)", "arms": ARMS,
                "scores": a.scores or None, "scores_sha256": hashlib.sha256(Path(a.scores).read_bytes()).hexdigest() if a.scores else None,
                "groups": {k: v for k, v in chosen.items()}, "pilot_ids": pilot_ids, "smoke_ids": smoke_ids,
                "pilot_slice_expected_s_one_lane": {"min": round(min(loads), 1), "max": round(max(loads), 1)},
                "replays": {"pilot": "rep 0 seeded order sha256('20p:<id>'), rep 1 reversed", "smoke": "1 replay, order sha256('20s:<id>')"},
                "files": files}
    (out / "R20P_DRAW.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print("pilot", len(pilot_ids), {k: len(v) for k, v in chosen.items()}, "slice load (s, one lane)", manifest["pilot_slice_expected_s_one_lane"])


if __name__ == "__main__":
    main()
