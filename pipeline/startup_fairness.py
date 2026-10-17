#!/usr/bin/env python3
"""Does the PREREG4 ML still win when the comparators get its startup rule? (dev-select only; never dev-confirm or test)

    cd abr_v2 && python ../pipeline/startup_fairness.py

The ML (c2) plays the lowest rung until playback starts (`startup_lowest`); BOLA and Pensieve do the same, but MPC and
TTP-MPC (Fugu approximation) plan during the startup fill like in the rest of the session, which prices their
startup at 1.1 to 1.5 s against the ML's 0.4 s. On the sealed test, startup priced in QoE (16 x seconds / 49) accounts
for more than the whole QoE gain over TTP-MPC (+0.361 of +0.158) and over MPC (+0.246 of +0.232). Here MPC and
TTP-MPC get the SAME rule (a wrapper: the lowest rung while the player has not started playback, otherwise the
unchanged controller), scored on dev-select windows (hash positions 0 to 1499) under the confirmatory physics
(physics v4 plus abandonment rule A1) at their tuned settings. The ML and the unwrapped baselines are read from the
committed dev-select rows (p4_runs/ml_c2_ab, p4_runs/p0ab). Writes p4_runs/startup_fairness/{rows.jsonl, summary.json}.
"""
from __future__ import annotations

import gzip
import json
import os
from pathlib import Path
from typing import Any

import numpy as np

from common import clustered_bootstrap, recording_of
from p4 import OUT, PIPE, metrics4, one_baseline, sim_config

WRAPPED = ("mpc", "ttp_mpc")
COMPONENTS = ["qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "startup_s"]
_S: dict[str, Any] = {}


class StartupLowest:
    """The lowest rung while the player has not started playback; the wrapped controller afterwards."""

    def __init__(self, inner: Any) -> None:
        self.inner = inner
        self.name = f"{inner.name}+startup_lowest"

    def reset(self) -> None:
        self.inner.reset()

    def decide(self, state: Any) -> int:
        if not state.playing:
            self.inner.decide(state)          # keep the controller's own per-session bookkeeping in step
            return 0
        return int(self.inner.decide(state))


def _init(wins: list[Any], params: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _S["wins"], _S["params"] = wins, params


def _one(i: int) -> dict[str, Any]:
    from abr.config import Config
    from abr.eval.simulator import simulate
    cfg, sc = Config(), sim_config(True)
    return {"name": _S["wins"][i].name,
            "m": {b: metrics4(simulate(StartupLowest(one_baseline(b, _S["params"].get(b, {}))), _S["wins"][i], cfg.ladder, sc))
                  for b in WRAPPED}}


def _load_gz(p: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for line in gzip.open(p, "rt"):
        e = json.loads(line)
        out[e["row"]["name"]] = e["row"]["m"]
    return out


def main() -> None:
    from concurrent.futures import ProcessPoolExecutor
    import puffer4
    wins = puffer4.load("dev", range(0, 1500))
    params = json.loads((OUT / "tune_ab" / "baseline_params.json").read_text())["baseline_params"]
    dest = OUT / "startup_fairness"
    dest.mkdir(exist_ok=True)
    f = dest / "rows.jsonl"
    done: dict[int, Any] = {}
    if f.exists():
        done = {json.loads(x)["i"]: json.loads(x)["row"] for x in f.read_text().splitlines() if x.strip()}
    todo = [i for i in range(len(wins)) if i not in done]
    if todo:
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init, initargs=(wins, params)) as ex, \
                f.open("a") as fh:
            for i, r in zip(todo, ex.map(_one, todo, chunksize=4), strict=True):
                fh.write(json.dumps({"i": i, "row": r}) + "\n")
                done[i] = r
    wrapped = {r["name"]: r["m"] for r in done.values()}
    ml = _load_gz(OUT / "ml_c2_ab" / "ml.jsonl.gz")
    base = _load_gz(OUT / "p0ab" / "baselines.jsonl.gz")
    names = sorted(set(wrapped) & set(ml) & set(base))
    seeds = sorted({k for r in ml.values() for k in r if k.startswith("ml_s")})
    cl = [recording_of(n) for n in names]
    mlm = {m: np.array([np.mean([ml[n][s][m] for s in seeds]) for n in names]) for m in COMPONENTS}
    out: dict[str, Any] = {"windows": len(names), "ml_seeds": seeds}
    print(f"{len(names)} dev-select windows. Means (QoE, rebuffer s, stalled share, startup s):")
    print(f"  {'ML (c2)':28s} " + " ".join(f"{mlm[m].mean():8.4f}" for m in ("qoe_lin", "rebuffer_s", "stalled", "startup_s")))
    k = 0
    for b in WRAPPED:
        for label, get in ((b, lambda n, b=b: base[n][b]), (b + "+startup_lowest", lambda n, b=b: wrapped[n][b])):
            cm = {m: np.array([get(n)[m] for n in names]) for m in COMPONENTS}
            print(f"  {label:28s} " + " ".join(f"{cm[m].mean():8.4f}" for m in ("qoe_lin", "rebuffer_s", "stalled", "startup_s")))
            res = {}
            for m in COMPONENTS:
                diff = (mlm[m] - cm[m]) if m == "qoe_lin" else (cm[m] - mlm[m])
                k += 1
                t = clustered_bootstrap(diff, cl, 0.0, 0.1, 6000 + k)
                res[m] = {"diff": float(diff.mean()), "ci": [float(t.ci_low), float(t.ci_high)], "p": float(t.p_sup)}
            out[label] = res
            print(f"     ML better by (CI, p): " + "; ".join(f"{m} {r['diff']:+.4f} [{r['ci'][0]:+.4f}, {r['ci'][1]:+.4f}] p {r['p']:.4f}"
                                                              for m, r in res.items()))
    (dest / "summary.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
