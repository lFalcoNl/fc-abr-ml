"""W3 baseline: released arms (fugu,bba,mpc,robustmpc) on rp9 positions P, physics v5, no abandonment, no port shadow.
  cd /home/user/fc-abr-fable/abr_v2 && python3 -I play_released.py parity|smoke|play --workers N   (resumable)
"""
from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
FABLE = Path("/home/user/fc-abr-fable")
MAIN = Path("/home/user/fc-abr")
HERE = Path(__file__).resolve().parent
ROWS = HERE / "rows"
ARMS = ("fugu", "bba", "mpc", "robustmpc")
for p in (FABLE / "abr_v2" / "src", FABLE / "pipeline", FABLE / "pipeline" / "r14"):
    sys.path.insert(0, str(p))
_S: dict[str, Any] = {}


def positions() -> list[int]:
    ex = set()
    for t in ("r10b_obs", "r11c_pilot"):
        ex |= set(json.loads((MAIN / "realplayer11" / "runs" / f"{t}.indices.json").read_text()))
    return [i for i in range(500, 3000) if i not in ex]


def _init(arms: list[str], ml: bool = False) -> None:
    import logging
    import torch
    torch.set_num_threads(1)
    import r9, r13, specs13, released14 as rel, from_findings14 as ff
    for n in list(logging.root.manager.loggerDict) + ["p1203Pq", "itu_p1203"]:
        if "p1203" in n.lower():
            logging.getLogger(n).setLevel(logging.ERROR)
    _S.update(r9=r9, r13=r13, rel=rel, ff=ff, tcp=specs13.tcp_stats(), arms=arms,
              pols={a: rel.build_released(a) for a in arms if a != "ml_s0"})
    if "ml_s0" in arms:
        import cand13
        _S["pols"]["ml_s0"] = specs13.build(cand13.specs("r11c")["ml_s0"])


def _one(i: int) -> dict[str, Any]:
    w = _S["r9"].windows("rp9", [i])[0]
    out = {}
    for a, p in _S["pols"].items():
        if a == "ml_s0":
            out[a] = _S["ff"].play_one14(p, w, _S["tcp"], _S["rel"].fetch_none, False)[0]
            out[a + "_r13"] = _S["r13"].play_one(_S["pols"][a], w, _S["tcp"])
        else:
            out[a] = _S["rel"].play_released(p, w, _S["tcp"], False)[0]
    return {"i": i, "name": w.name, "m": out}


def parity() -> None:
    ref = {}
    for x in (HERE.parent.parent / "t1" / "d3rows" / "rp9" / "full_ml_s0.jsonl").read_text().splitlines():
        if x.strip():
            e = json.loads(x); ref[e["i"]] = e
    pos = [i for i in positions() if i % 5 == 0][:3]
    _init(["ml_s0"])
    bad = 0
    for i in pos:
        r = _one(i)
        for tag in ("ml_s0", "ml_s0_r13"):
            m = r["m"][tag]; rm = ref[i]["m"]
            d = {k: (m[k], rm[k]) for k in rm if m.get(k) != rm[k]}
            print(f"[parity] i={i} {tag}: keys {sorted(m)==sorted(rm)} name {r['name']==ref[i]['name']} diffs {d}", flush=True)
            bad += len(d) + (sorted(m) != sorted(rm))
    print("[parity] EXACT MATCH" if bad == 0 else f"[parity] MISMATCH {bad}")
    sys.exit(0 if bad == 0 else 1)


def play(workers: int, arms: list[str], pos: list[int], tag: str = "released_") -> None:
    from concurrent.futures import ProcessPoolExecutor
    for a in arms:
        path = ROWS / f"{tag}{a}.jsonl"
        done = {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()} if path.exists() else set()
        todo = [i for i in pos if i not in done]
        if not todo:
            continue
        t0 = time.time()
        with ProcessPoolExecutor(workers, initializer=_init, initargs=([a],)) as ex, path.open("a") as fh:
            for n, r in enumerate(ex.map(_one, todo, chunksize=4)):
                fh.write(json.dumps({"i": r["i"], "name": r["name"], "m": r["m"][a]}) + "\n")
                fh.flush()
                if n % 100 == 0:
                    print(f"[play] {a} {n + 1}/{len(todo)} {time.time() - t0:.0f}s", flush=True)
        print(f"[play] {a} done", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["parity", "smoke", "play"])
    ap.add_argument("--workers", type=int, default=1)
    a = ap.parse_args()
    if a.cmd == "parity":
        parity()
    elif a.cmd == "smoke":
        pos = positions()[:4]
        _init(list(ARMS))
        for i in pos:
            r = _one(i)
            for k, m in r["m"].items():
                print(i, k, {x: round(m[x], 3) for x in ("qoe_lin", "rebuffer_s", "stall_count", "p1203", "startup_s", "bitrate_mbps", "ssim_db", "abandons")})
    else:
        play(a.workers, list(ARMS), positions())
