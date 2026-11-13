#!/usr/bin/env python3
"""R20 pilot kit, step 2 (plan 5.1): offline replay of logged R19 browser ML decision histories through the decider (no browser).

Each logged ML session (R19 browser, arm ml = R19n, seed = window id % 5) is rebuilt call by call exactly as realdash14/arms.js builds its
/decide calls, and fed OPEN LOOP (the logged downloads are kept; the arm's own choice does not change them):
  done[k-1] = first completed download of segment k-1 (the logged request list; a replacement download of the same index is not a new decision point);
  last      = {rung, bytes, fetch_s = (end - firstStart[index]) / 1000, final_s = (end - start) / 1000, ttfb_s = (first_byte - start) / 1000, abandoned: false}
              (firstStart = start of the earliest logged request of that index);
  buffer_s  = decisions[k].buffer_s (the page logs bufLen() right after the synchronous call; not the exact value sent);
  playing   = decisions[k].check when the logged rung > 0 (the decider's `check` reply is rung > 0 and playing), else the first native
              'playing' event at or before the end of done[k-1] (k = 1: false).
Modes:
  --mode decider : the kit's own browser path: realdash14/decider14.make_session(policy) + realplayer13/decider.answer(ms, body), policy
                   ml_s<seed> (RD14_FCABR_CONFIG=r19n) for --arm ml, ml_r20b_s<seed> (RD14_ML_CONFIGS={"r20b": "r20b_5"}) for --arm r20b.
                   The R20 blend factor a (BufRisk.a_last) is read after every /decide (None = rule not in force).
  --mode module  : a bare fcabr tree (--tree ROOT, e.g. the simulator tree /home/user/r20_work/cand20/tree, read-only): DeciderSession(named.build_named(seed, CONFIG))
                   with record + decide. Same rebuilt inputs. Used to check the kit's r20b decisions against the simulator module.
Output JSON: {"meta": {...}, "sessions": {window_id: {"seed", "k": [...], "logged": [...], "rung": [...], "a": [...], "ms": [...]}}}
    python3 pipeline/r20/pilot/replay_identity.py --calls ml_calls.json --mode decider --arm ml --shard 0/4 --out OUT.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

KIT = Path(__file__).resolve().parents[3]


def rebuild(ex: dict, kmax: int) -> list[dict]:
    """-> list of /decide bodies (k = 1..), each with the logged rung under "_logged"."""
    reqs = ex.get("requests") or []
    decs = {int(d["k"]): d for d in ex.get("decisions") or []}
    first_start: dict[int, float] = {}
    done, seen = [], set()
    for r in reqs:
        idx = int(r["index"])
        first_start.setdefault(idx, r["start"])
        first_start[idx] = min(first_start[idx], r["start"])
        if idx in seen:
            continue
        seen.add(idx)
        done.append(r)
    if not all(int(d["index"]) == j for j, d in enumerate(done)):
        return []
    tplay = next((x["t"] for x in ex.get("native") or [] if x.get("e") == "playing"), None)
    out = []
    for k in range(1, kmax + 1):
        if k not in decs or k > len(done):
            break
        d, dec = done[k - 1], decs[k]
        last = {"rung": int(d["rung"]), "bytes": d["bytes"], "fetch_s": (d["end"] - first_start[int(d["index"])]) / 1000,
                "final_s": (d["end"] - d["start"]) / 1000, "ttfb_s": (d["first_byte"] - d["start"]) / 1000, "abandoned": False}
        if int(dec["rung"]) > 0 and dec.get("check") is not None:
            playing = bool(dec["check"])
        else:
            playing = bool(k > 1 and tplay is not None and tplay <= d["t_end"])
        out.append({"path": "/decide", "k": k, "buffer_s": float(dec["buffer_s"]), "playing": playing, "last": last, "_logged": int(dec["rung"])})
    return out


def runner_decider(arm: str):
    os.environ["RD14_ML"] = "fcabr"
    os.environ["RD14_FCABR_CONFIG"] = "r19n"
    os.environ["RD14_ML_CONFIGS"] = json.dumps({"r20b": "r20b_5"})
    for p in (KIT / "abr_v2" / "src", KIT / "pipeline", KIT / "realdash14"):
        sys.path.insert(0, str(p))
    import decider14  # noqa: E402  (the kit's browser decider; inserts realplayer13 and pipeline/r14 itself)
    if os.environ.get("RD14_FCABR_ACCEL") == "1":                   # R20 latency fix: replay with the compiled batch-search transfer kernel
        sys.path.insert(0, str(KIT / "pipeline" / "r14" / "fcabr"))
        import fcabr_accel  # noqa: E402
        fcabr_accel.install()
    cache: dict[int, object] = {}

    def run(seed: int, bodies: list[dict]):
        pol = f"ml_s{seed}" if arm == "ml" else f"ml_r20b_s{seed}"
        if seed not in cache:
            cache[seed] = decider14.make_session(pol, "")
        ms = cache[seed]
        ms.session.reset()
        risk = ms.policy.risk
        out = []
        for b in bodies:
            body = {k: v for k, v in b.items() if k != "_logged"}
            if hasattr(risk, "a_last"):
                risk.a_last = None
            t0 = time.perf_counter()
            rep = decider14.answer(ms, body)
            dt = (time.perf_counter() - t0) * 1000
            out.append((int(rep["rung"]), getattr(risk, "a_last", "n/a"), dt))
        return out
    meta = {"mode": "decider", "arm": arm, "tree_sha256": None}
    sys.path.insert(0, str(KIT / "pipeline" / "r14" / "fcabr"))
    from fcabr.variants import named
    meta["tree_sha256"] = named.tree_sha256("r19n" if arm == "ml" else "r20b_5")
    return run, meta


def runner_module(tree: Path, config: str):
    sys.path.insert(0, str(tree / "pipeline" / "r14" / "fcabr"))
    from fcabr.adapters import DeciderSession
    from fcabr.variants import named
    cache: dict[int, object] = {}

    def run(seed: int, bodies: list[dict]):
        if seed not in cache:
            cache[seed] = DeciderSession(named.build_named(seed, config))
        ds = cache[seed]
        ds.session.reset()
        risk = ds.policy.risk
        out = []
        for b in bodies:
            x = b["last"]
            if hasattr(risk, "a_last"):
                risk.a_last = None
            t0 = time.perf_counter()
            ds.session.record(int(x["rung"]), x["bytes"] * 8 / 1000.0, float(x["fetch_s"]), float(x["final_s"]), float(x["ttfb_s"]))   # = answer(): Download(..., ttfb*1000) -> record(rtt_ms/1000)
            rung = ds.session.decide(float(b["buffer_s"]), bool(b["playing"]))
            dt = (time.perf_counter() - t0) * 1000
            out.append((int(rung), getattr(risk, "a_last", "n/a"), dt))
        return out
    return run, {"mode": "module", "tree": str(tree), "config": config, "tree_sha256": named.tree_sha256(config)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--calls", required=True, help="ml_calls.json: {window_id: {requests, decisions, native, ...}} of the R19 browser ML sessions")
    ap.add_argument("--mode", choices=("decider", "module"), required=True)
    ap.add_argument("--arm", choices=("ml", "r20b"), default="ml")
    ap.add_argument("--tree", default="", help="--mode module: root of the fcabr tree")
    ap.add_argument("--config", default="r20b_5", help="--mode module: config / variant name")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--ids", default="all", help="all | even | odd | FILE (json list)")
    ap.add_argument("--kmax", type=int, default=64)
    ap.add_argument("--limit", type=int, default=0, help="stop after this many sessions (timing)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    import torch
    torch.set_num_threads(1)
    s, n = (int(x) for x in a.shard.split("/"))
    calls = json.loads(Path(a.calls).read_text())
    ids = sorted(int(i) for i in calls)
    if a.ids == "even":
        ids = [i for i in ids if i % 2 == 0]
    elif a.ids == "odd":
        ids = [i for i in ids if i % 2 == 1]
    elif a.ids != "all":
        keep = {int(x) for x in json.loads(Path(a.ids).read_text())}
        ids = [i for i in ids if i in keep]
    ids = [i for j, i in enumerate(ids) if j % n == s]
    if a.limit:
        ids = ids[: a.limit]
    run, meta = runner_decider(a.arm) if a.mode == "decider" else runner_module(Path(a.tree), a.config)
    meta.update(shard=a.shard, ids=a.ids, kmax=a.kmax, torch=torch.__version__, calls=str(a.calls))
    out: dict[str, dict] = {}
    t0 = time.time()
    for i in ids:
        bodies = rebuild(calls[str(i)], a.kmax)
        if not bodies:
            out[str(i)] = {"status": "no_history"}
            continue
        seed = i % 5
        res = run(seed, bodies)
        out[str(i)] = {"seed": seed, "k": [b["k"] for b in bodies], "logged": [b["_logged"] for b in bodies], "rung": [r[0] for r in res],
                       "a": [r[1] for r in res], "ms": [round(r[2], 3) for r in res]}
    meta["wall_s"] = round(time.time() - t0, 1)
    Path(a.out).write_text(json.dumps({"meta": meta, "sessions": out}))
    print("done", a.mode, a.arm, a.shard, len(out), meta["wall_s"], flush=True)


if __name__ == "__main__":
    main()
