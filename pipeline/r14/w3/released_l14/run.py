"""Play the released arms on the round-1 dev-train sample (one process). Rows {"i","split","name","m"} -> rows/<arm>.jsonl.gz (resumable).
    nice -n 19 python3 -I run.py play [--arms a,b]      python3 -I run.py summary
"""
from __future__ import annotations

import argparse
import gzip
import json
import statistics as S
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round1"))
sys.path.insert(0, str(HERE))
import r1common as C  # noqa: E402
import released_l14 as R  # noqa: E402

ROWS = HERE / "rows"
KEYS = ["yin_qoe", "rebuffer_ratio", "vmaf_mean", "stall_count", "startup_s", "bitrate_kbps", "switches"]


def sample() -> dict[str, list[tuple[str, int]]]:
    d = json.loads(C.SAMPLE.read_text())
    return {k: [(s, int(i)) for s, i in d[k]] for k in ("all", "hard")}


def read(arm: str) -> list[dict]:
    p = ROWS / f"{arm}.jsonl.gz"
    if not p.exists():
        return []
    with gzip.open(p, "rt") as f:
        return [json.loads(x) for x in f if x.strip()]


def play(arms: list[str]) -> None:
    C.init()
    ROWS.mkdir(exist_ok=True)
    sm = sample()
    pos = list(dict.fromkeys(sm["all"] + sm["hard"]))
    for arm in arms:
        done = {(r["split"], r["i"]) for r in read(arm)}
        todo = [p for p in pos if p not in done]
        print(f"[{arm}] {len(todo)} to play of {len(pos)}", flush=True)
        pol, rule = R.build_released_l14(arm)
        t0 = time.time()
        for n, (split, i) in enumerate(todo):
            w = C.window(split, i)
            m = R.play_window(pol, rule, w, C._W["tcp"])["m"]
            with gzip.open(ROWS / f"{arm}.jsonl.gz", "ab") as f:
                f.write((json.dumps({"i": i, "split": split, "name": arm, "m": m}) + "\n").encode())
            if n % 25 == 0:
                print(f"[{arm}] {n + 1}/{len(todo)} {time.time() - t0:.0f}s", flush=True)
        pol.close()


def summary() -> str:
    sm = sample()
    out = []
    for strat in ("all", "hard"):
        keys = set(sm[strat])
        out.append(f"\n{strat} (n={len(keys)})\n| arm | n | " + " | ".join(KEYS) + " |\n|---|---|" + "---|" * len(KEYS))
        for arm in R.ARMS:
            rs = [r["m"] for r in read(arm) if (r["split"], r["i"]) in keys]
            if rs:
                out.append(f"| {arm} | {len(rs)} | " + " | ".join(f"{S.fmean(m[k] for m in rs):.4g}" for k in KEYS) + " |")
    return "\n".join(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play", "summary"])
    ap.add_argument("--arms", default=",".join(R.ARMS))
    a = ap.parse_args()
    play(a.arms.split(",")) if a.cmd == "play" else print(summary())
