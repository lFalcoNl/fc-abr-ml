"""DAgger collection on train6 (imit15/lists/train_windows.json: 2240 windows, 1120 slow / 1120 normal by W4b, 1701 recordings, disjoint by recording from
SEL / CONF / reserve_fresh).  ML instance = pos % 5.  fold = sha256(recording) % 2.

Round 0: roll-in = the pick.  Round r >= 1: roll-in = the student of round r-1 trained on the OTHER fold (models/r{r-1}_f{1-fold}.npz), variant (a).
Every visited state is labelled with the clairvoyant values Jt (harness.Probe).  Records -> $X2_DATA/r{r}/s{k}of{n}.npz (one file per shard, rewritten
every 20 windows; resumable: finished windows are skipped).
  python3 -I collect.py ROUND K/N
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harness as H  # noqa: E402
import student as ST  # noqa: E402

DATA = Path(os.environ.get("X2_DATA", "/home/user/x2_data"))
LIST = HERE.parent / "w3" / "imit15" / "lists" / "train_windows.json"


def fold_of(rec: str) -> int:
    return int(hashlib.sha256(rec.encode()).hexdigest(), 16) % 2


def windows() -> list[dict]:
    ws = json.loads(LIST.read_text())["windows"]
    for w in ws:
        assert w["set"] == "train6"
        w["fold"] = fold_of(w["rec"])
    return ws


def pack(recs: list[dict], w: dict, sess: Any) -> dict:
    X = np.stack([ST.features(r) for r in recs]).astype(np.float32)
    return {"X": X, "Jt": np.stack([r["Jt"] for r in recs]).astype(np.float32), "comb": np.stack([r["comb"] for r in recs]).astype(np.float32),
            "r_pick": np.array([r["r_pick"] for r in recs], np.int8), "r": np.array([r["r"] for r in recs], np.int8),
            "k": np.array([r["k"] for r in recs], np.int16), "win": np.full(len(recs), w["i"], np.int32),
            "slow": np.full(len(recs), w["stratum"] == "slow", bool), "fold": np.full(len(recs), w["fold"], np.int8),
            "rec": np.full(len(recs), int(hashlib.sha256(w["rec"].encode()).hexdigest()[:12], 16), np.int64),
            "stall": np.full(len(recs), float(sum(sess.rebuffer_s)), np.float32), "startup": np.full(len(recs), float(sess.startup_s), np.float32)}


def save(f: Path, parts: list[dict]) -> None:
    tmp = f.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, **{k: np.concatenate([p[k] for p in parts]) for k in parts[0]})
    os.replace(tmp, f)


def main() -> None:
    rnd = int(sys.argv[1])
    k, n = map(int, sys.argv[2].split("/"))
    H.init()
    mk = H.train6_loader()
    out = DATA / f"r{rnd}"
    out.mkdir(parents=True, exist_ok=True)
    f = out / f"s{k}of{n}.npz"
    parts: list[dict] = []
    if f.exists():
        z = dict(np.load(f))
        for wi in np.unique(z["win"]):
            m = z["win"] == wi
            parts.append({kk: v[m] for kk, v in z.items()})
    done = {int(p["win"][0]) for p in parts}
    deciders = {}
    if rnd >= 1:
        for fo in (0, 1):
            deciders[fo] = ST.Decider([HERE / "models" / f"r{rnd - 1}_f{1 - fo}.npz"], "a")
    t0 = time.perf_counter()
    for j, w in enumerate(x for x in windows() if x["i"] % n == k):
        if w["i"] in done:
            continue
        tr = mk(w["pos"])
        assert tr.name == w["name"]
        dec = deciders[w["fold"]] if rnd >= 1 else "pick"
        recs, sess = H.run(tr, w["pos"] % 5, dec, label=True)
        parts.append(pack(recs, w, sess))
        if len(parts) % 20 == 0:
            save(f, parts)
            print(time.strftime("%H:%M:%S"), "round", rnd, "shard", k, "windows", len(parts), f"{time.perf_counter() - t0:.0f}s", flush=True)
    save(f, parts)
    print("DONE", rnd, k, n, len(parts), flush=True)


if __name__ == "__main__":
    main()
