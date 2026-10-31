#!/usr/bin/env python3
"""Research step R13 runner: r11c (or a successor) against R13's pool, physics v5, on development data only.

    python pipeline/r13.py play <split> <group>      # group: pool | ml | ml:<cand spec json> ; rows resumable
    python pipeline/r13.py score <split> [--ml <name>] [--units mean|all]

Splits: development only (``rp9``, RP9's week, burned since LEDGER R11-start, through r11; ``dev6``, ``devcheck``,
``trainsel``). Rows: ``p13_runs/<split>/<label>.jsonl`` (one file per controller, so the pool and every ML
candidate are played once and reused), each row metrics4 + metrics13 (SSIM). Physics v5 (fill 0.5) and rule A1 for
the comparators, as R10/R11/PREREG_S11. Fugu gets the simulator's estimated TCP_INFO (``fugu13.SimTCP``).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))

import r9  # noqa: E402
import r11  # noqa: E402  (registers the rp9 development split)
import specs13  # noqa: E402

RUNS = PIPE / "p13_runs"
DEV_SPLITS = ("rp9", "dev6", "devcheck", "trainsel")
FILL = 0.5
_S: dict[str, Any] = {}


def r11c_specs() -> dict[str, Any]:
    c = json.loads((PIPE / "p11_specs" / "cand_r11c.json").read_text())["abandon11"]
    return r11.ml_specs(float("inf") if c["guard_s"] == "inf" else float(c["guard_s"]), c["min_k"], c["thr_scale"],
                        c["fill"], c["steady_min_k"], c["persist"])


def _init(split: str, n: int, specs: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _S.update(wins=r9.windows(split, list(range(n))), pols={k: specs13.build(v) for k, v in specs.items()},
              tcp=specs13.tcp_stats())


def play_one(pol: Any, w: Any, tcp: dict[str, float], fill: float = FILL) -> dict[str, float]:
    from metrics13 import session_ssim
    from p4 import metrics4, sim_config

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    from abr.policy.fugu13 import SimTCP
    lad = Config().ladder
    f = specs13.needs_tcp(pol)
    if f is not None:
        f.bind(SimTCP(w, lad, tcp["cwnd_over_bdp"], tcp["inflight_over_cwnd"]))
    with use(penalized(getattr(pol, "fetch_rule", None) or abandon.fetch_a1, fill)):
        s = simulate(pol, w, lad, sim_config(True))
    return {**metrics4(s), **session_ssim(s)}


def _one(i: int) -> dict[str, Any]:
    w = _S["wins"][i]
    return {"name": w.name, "m": {k: play_one(p, w, _S["tcp"]) for k, p in _S["pols"].items()}}


def n_windows(split: str) -> int:
    return r9.CAL_N if split == "trainsel" else r9.N_WIN[split]


def play(split: str, specs: dict[str, Any]) -> None:
    if split not in DEV_SPLITS:
        raise SystemExit(f"r13 plays development splits only, not {split!r}")
    n = n_windows(split)
    for label, spec in specs.items():
        path = RUNS / split / f"{label}.jsonl"
        done = set()
        if path.exists():
            done = {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()}
        todo = [i for i in range(n) if i not in done]
        if not todo:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        (RUNS / split / f"{label}.spec.json").write_text(json.dumps(spec, indent=1))
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init,
                                 initargs=(split, n, {label: spec})) as ex, path.open("a") as fh:
            for i, r in zip(todo, ex.map(_one, todo, chunksize=4), strict=True):
                fh.write(json.dumps({"i": i, "name": r["name"], "m": r["m"][label]}) + "\n")
                fh.flush()
        print(f"[r13 {split}] {label}: {n} windows", flush=True)


def rows(split: str, labels: list[str]) -> list[dict[str, Any]]:
    n = n_windows(split)
    out: list[dict[str, Any]] = [{"name": None, "m": {}} for _ in range(n)]
    for lab in labels:
        got = {}
        for e in (json.loads(x) for x in (RUNS / split / f"{lab}.jsonl").read_text().splitlines() if x.strip()):
            got[e["i"]] = e
        if len(got) != n:
            raise SystemExit(f"{split} {lab}: {len(got)} of {n} windows")
        for i in range(n):
            out[i]["name"] = got[i]["name"]
            out[i]["m"][lab] = got[i]["m"]
    return out


SHOW = ("qoe_lin", "rebuffer_s", "stall_count", "longest_stall_s", "stalled", "startup_s", "bitrate_mbps", "ssim_db",
        "ssim_var_db", "ssim_qoe", "p1203", "abandons")


def score(split: str, ml: str, comps: list[str], out: str = "") -> dict[str, Any]:
    """Per-controller means and claim13's simulator target (ML ``ml``'s five seeds against ``comps``)."""
    import numpy as np

    import claim13
    labs = [f"{ml}_ml_s{k}" for k in range(5)]
    rs = rows(split, labs + comps)
    for lab in labs + comps:
        print(f"{lab:22s} " + " ".join(f"{m} {np.mean([r['m'][lab][m] for r in rs]):.4f}" for m in SHOW), flush=True)
    t = claim13.sim_target(rs, labs, {c: c for c in comps}, claim13.SEED_DECIDE)
    print(f"[r13 {split} {ml}] {t['passed']} of {t['of']}", flush=True)
    for c, cc in t["units"]["mean"]["comparators"].items():
        bad = [f"{m} {v['diff']:+.4f} p{v['p']:.3f}" for m, v in cc["tests"].items() if not v["pass"]]
        print(f"  vs {c}: {'all pass' if not bad else 'MISS ' + '; '.join(bad)}", flush=True)
    if out:
        Path(out).write_text(json.dumps(t, indent=1))
    return t


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play", "score"])
    ap.add_argument("split")
    ap.add_argument("group")
    ap.add_argument("--comps", default=",".join(specs13.POOL))
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    if a.cmd == "score":
        score(a.split, a.group, a.comps.split(","), a.out)
        return
    if a.group == "pool":
        specs = specs13.pool()
    elif a.group == "ml":
        specs = {f"r11c_{k}": v for k, v in r11c_specs().items()}
    elif a.group.startswith("cand:"):
        name = a.group[5:]
        import cand13
        specs = {f"{name}_{k}": v for k, v in cand13.specs(name).items()}
    else:
        specs = {a.group: specs13.pool()[a.group]}
    play(a.split, specs)


if __name__ == "__main__":
    main()
