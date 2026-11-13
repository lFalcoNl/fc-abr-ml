#!/usr/bin/env python3
"""R20 pilot 2 (coordinator task 2026-11-13; plan sections 5.2 / 5.3 with the 8 confirmatory arms): window lists and worker slices on ALREADY-USED
R19 browser windows (half A = even ids; pipeline/r19/draw/draw19.json + draw19_windows.npz). No outcome of any arm is used for the selection.

Windows: the SAME seeded selection as pipeline/r20/pilot/draw_r20p.py (seed 20051, same categories and order, one window per recording; asserted
equal to pipeline/r20/pilot/R20P_DRAW.json):
  pilot 260 = 120 slow with 3 <= cap < 20 Mbit/s, 50 slow with cap < 1, 30 other slow, 60 normal (30 with cap < 20, 30 with cap >= 20);
  smoke 40 = 25 slow + 15 normal, among the half-A windows not in the pilot.  cap = mean of the first 110 one-second capacity samples.
Arms and replays:
  smoke: all 8 arms (ml, r20, r15, dashjs_throughput, dashjs_bola, robustmpc, fugu, pensieve), 1 replay (rep 0), order = seeded permutation of the
         sorted arms, seed sha256("20s2:<id>");
  pilot: arms [ml, r20] x 2 replays (ABBA: rep 1 plays rep 0's ml/r20 order reversed) + pensieve x 1 replay (in rep 0, at its seeded position:
         rep 0 order = seeded permutation of [ml, pensieve, r20], seed sha256("20p2:<id>")); the Pensieve sessions are the browser check of the port.
Slices: N_SLICES = 19 workers; each window (both pilot replays together) goes to one slice, greedy longest-first on expected duration
(smoke window 8 sessions, pilot window 5 sessions; one session = 100 s + 15 s overhead + 3 s, or + R19 ML start-up and stall time with --scores).
Inside a slice: the smoke jobs first, then all pilot replay-0 jobs, then all pilot replay-1 jobs (the two replays of a window are apart in time).
    python3 pipeline/r20/pilot2/draw_r20p2.py [--scores R19_SCORES.jsonl.gz] [--out pipeline/r20/pilot2]
writes OUT/slices/S.json (S = 0..18) and OUT/R20P2_DRAW.json (ids, categories, sha256 of every slice file).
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
ARMS = ["ml", "r20"]
ARMS8 = ["ml", "r20", "r15", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "pensieve"]
N_SLICES = 19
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


def seeded_order(tag: str, wid: int, arms: list[str] = ARMS) -> list[str]:
    order = sorted(arms)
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
    ap.add_argument("--out", default=str(KIT / "pipeline" / "r20" / "pilot2"))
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

    ref = json.loads((KIT / "pipeline" / "r20" / "pilot" / "R20P_DRAW.json").read_text())
    assert ref["groups"] == chosen and ref["npz_sha256"] == npz_sha, "selection differs from pipeline/r20/pilot/R20P_DRAW.json"
    out = Path(a.out)
    files: dict[str, str] = {}

    def job(wid: int, rep: int, order: list[str], kind: str) -> dict:
        return {"w": wid, "rep": rep, "order": order, "kind": kind, "cat": lab[wid], "stratum": strat[wid], "cap_mbps": round(float(cap[wid]), 4),
                "recording": rec[wid]}

    items = [(i, 5 * dur(i)) for i in pilot_ids] + [(i, 8 * dur(i)) for i in smoke_ids]
    bins = balance(items, N_SLICES)
    (out / "slices").mkdir(parents=True, exist_ok=True)
    sm, pi = set(smoke_ids), set(pilot_ids)
    loads = []
    for s, ids in enumerate(bins):
        ids = sorted(ids)
        jobs = [job(w, 0, seeded_order("20s2", w, ARMS8), "smoke") for w in ids if w in sm]
        r0 = {w: seeded_order("20p2", w, ["ml", "pensieve", "r20"]) for w in ids if w in pi}
        jobs += [job(w, 0, r0[w], "pilot") for w in ids if w in pi]
        jobs += [job(w, 1, [x for x in r0[w] if x != "pensieve"][::-1], "pilot") for w in ids if w in pi]
        exp = sum(len(j["order"]) * dur(j["w"]) for j in jobs)
        loads.append(exp)
        body = {"kind": "pilot2", "slice": s, "seed": SEED, "arms": ARMS8, "n_windows": len(ids), "n_jobs": len(jobs), "n_sessions": sum(len(j["order"]) for j in jobs),
                "expected_s_one_lane": round(exp, 1), "jobs": jobs}
        p = out / "slices" / f"{s}.json"
        p.write_text(json.dumps(body, indent=1) + "\n")
        files[str(p.relative_to(out))] = hashlib.sha256(p.read_bytes()).hexdigest()
    n_sess = 40 * 8 + 260 * 5
    manifest = {"seed": SEED, "source": "pipeline/r19/draw/draw19.json + draw19_windows.npz (R19 browser windows, already used)", "npz_sha256": npz_sha,
                "half": "A (even window ids)", "capacity": "mean of cap[:, :110] / 1000 (Mbit/s)", "selection": "identical to pipeline/r20/pilot/R20P_DRAW.json (asserted)",
                "arms": {"smoke": ARMS8, "pilot": ["ml", "r20", "pensieve (rep 0 only)"]}, "n_slices": N_SLICES, "sessions": n_sess,
                "scores": a.scores or None, "groups": chosen, "pilot_ids": pilot_ids, "smoke_ids": smoke_ids,
                "slice_expected_s_one_lane": {"min": round(min(loads), 1), "max": round(max(loads), 1)},
                "orders": {"smoke": "sha256('20s2:<id>') permutation of the 8 sorted arms", "pilot": "rep 0 sha256('20p2:<id>') permutation of [ml, pensieve, r20]; rep 1 = rep 0's ml/r20 order reversed"},
                "row_branches": "claude/r20p2-S", "files": files}
    (out / "R20P2_DRAW.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print("pilot2:", len(pilot_ids), "pilot +", len(smoke_ids), "smoke windows,", n_sess, "sessions,", N_SLICES, "slices, expected s/slice (one lane)", manifest["slice_expected_s_one_lane"])


if __name__ == "__main__":
    main()
