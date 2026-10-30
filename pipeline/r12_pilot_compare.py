#!/usr/bin/env python3
"""R12: compare two real-player pilot runs of the ML on the same RP9-week windows (development data), paired by window.

    python pipeline/r12_pilot_compare.py realplayer12/runs/r12a_pilot.jsonl realplayer11/runs/r11c_pilot.jsonl \
        [--subset realplayer11/runs/r10b_extra2.jsonl] [--slot ml]

Reads only pilot rows (``real`` and ``sim`` metrics of slot ``ml``); never RP9's sealed rows. Prints, for the real and
the simulated rows, the means of A and B and the paired difference A - B with a 95% bootstrap interval (10000
resamples of windows), on all common windows and, with ``--subset``, on the windows of that run and the rest.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

METRICS = ("qoe_lin", "bitrate_mbps", "rebuffer_s", "stall_count", "longest_stall_s", "stalled", "abandons")


def rows(path: str, slot: str) -> dict[str, dict]:
    out = {}
    for x in Path(path).read_text().splitlines():
        if x.strip():
            r = json.loads(x)
            if slot in r["real"]:
                out[r["name"]] = {"real": r["real"][slot], "sim": r["sim"][slot]}
    return out


def table(a: dict, b: dict, names: list[str], label: str) -> dict:
    rng = np.random.default_rng(12)
    boot = rng.integers(0, len(names), (10000, len(names)))
    res = {"windows": len(names)}
    print(f"-- {label}: {len(names)} windows")
    for kind in ("real", "sim"):
        for m in METRICS:
            x = np.array([a[n][kind][m] for n in names])
            y = np.array([b[n][kind][m] for n in names])
            d = x - y
            lo, hi = np.percentile(d[boot].mean(axis=1), [2.5, 97.5])
            res[f"{kind}_{m}"] = {"a": x.mean(), "b": y.mean(), "diff": d.mean(), "ci": [lo, hi]}
            print(f"  {kind:4} {m:16} A {x.mean():8.4f}  B {y.mean():8.4f}  A-B {d.mean():+8.4f} [{lo:+.4f}, {hi:+.4f}]")
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--subset")
    ap.add_argument("--slot", default="ml")
    ap.add_argument("--out")
    o = ap.parse_args()
    a, b = rows(o.a, o.slot), rows(o.b, o.slot)
    common = sorted(set(a) & set(b))
    out = {"a": o.a, "b": o.b, "all": table(a, b, common, "all common")}
    if o.subset:
        sub = set(rows(o.subset, o.slot))
        inside = [n for n in common if n in sub]
        out["subset"] = table(a, b, inside, f"in {o.subset}")
        out["rest"] = table(a, b, [n for n in common if n not in sub], "the rest")
    if o.out:
        Path(o.out).write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
