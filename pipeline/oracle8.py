#!/usr/bin/env python3
"""Bound for the Part B analysis (never a candidate): the ML with a perfect one-step stall oracle.

    cd abr_v2 && python ../pipeline/oracle8.py <name> --spec cand.json [--split dev6] [--seed 0] [--recall R --fpr F]

At every decision the oracle replays the next download on the true trace (rule A1, from an exact copy of the player
state) for the rungs in the ML's order of preference (RC-ABR 8's DP values, constraints applied) and plays the ML's
most preferred rung that does not stall; if every rung stalls, the one with the least stall. Everything else is the
ML's own. It bounds what any predictor of the next download's stall could add to this planner: if even the oracle
cannot be superior to the comparators on QoE and stalls at once, better stall prediction alone cannot reach the
Part B target. Rows go to p8_runs/oracle8/<name>/<split>_0_1500.jsonl.

With ``--recall R --fpr F`` the oracle is an imperfect stall predictor of known quality: a rung whose download would
stall is flagged with probability R, one that would not with probability F (seeded per window); the ML's most
preferred unflagged rung is played (the lowest rung if every rung is flagged). It shows how good a next-download
stall predictor would have to be for this planner to reach the target.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))

import ml8  # noqa: E402
import specs8  # noqa: E402

_S: dict[str, Any] = {}


class StallOracle:
    """Wraps an RC-ABR 8 policy; mirrors the simulator's player state to look one download ahead."""

    def __init__(self, pol: Any, trace: Any, ladder: Any, recall: float = 1.0, fpr: float = 0.0, seed: int = 0) -> None:
        self.pol, self.trace, self.lad = pol, trace, ladder
        self.recall, self.fpr, self.seed = recall, fpr, seed
        self.name = f"oracle_{pol.name}"

    def reset(self) -> None:
        from abr.config import Config
        from abr.eval.simulator import PlayerState, player_step
        from abr.policy.lcb import ConformalLCB
        self.pol.reset()
        self.rng = np.random.default_rng(self.seed)
        self.ps = PlayerState(lcb=ConformalLCB(Config().policy.step_delta))
        player_step(self.ps, self.trace, self.lad, 0, abandon=True)          # the unconsulted first segment

    def decide(self, state: Any) -> int:
        from abr.eval.simulator import player_step
        scores = self.pol.scores(state)
        if scores is None:
            rung = 0
        else:
            order = [int(r) for r in np.argsort(-scores, kind="stable")]
            if self.recall >= 1.0 and self.fpr <= 0.0:
                stalls = {}
                for r in order:
                    c = self.ps.clone()
                    stalls[r] = player_step(c, self.trace, self.lad, r, abandon=True).rebuffer_s
                    if stalls[r] <= 1e-6:
                        break
                rung = next((r for r in order if r in stalls and stalls[r] <= 1e-6), min(stalls, key=stalls.get))
            else:
                rung = 0
                for r in order:
                    if not np.isfinite(scores[r]):
                        continue
                    stalls_r = player_step(self.ps.clone(), self.trace, self.lad, r, abandon=True).rebuffer_s > 1e-6
                    flagged = self.rng.random() < (self.recall if stalls_r else self.fpr)
                    if not flagged:
                        rung = r
                        break
        player_step(self.ps, self.trace, self.lad, rung, abandon=True)
        return rung


def _init(split: str, spec: dict[str, Any], recall: float, fpr: float) -> None:
    import torch
    torch.set_num_threads(1)
    import roster8
    _S.update(wins=ml8.windows(split, list(range(1500))), pol=roster8.build(spec), recall=recall, fpr=fpr)


def _one(i: int) -> dict[str, Any]:
    from abr.config import Config
    from abr.eval.simulator import simulate
    from p4 import metrics4, sim_config
    w, lad = _S["wins"][i], Config().ladder
    o = StallOracle(_S["pol"], w, lad, _S["recall"], _S["fpr"], seed=i)
    return {"name": w.name, "m": {"oracle": metrics4(simulate(o, w, lad, sim_config(True)))}}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--split", default="dev6", choices=ml8.OPEN_SPLITS)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--recall", type=float, default=1.0)
    ap.add_argument("--fpr", type=float, default=0.0)
    a = ap.parse_args()
    spec = specs8.ml(json.loads(Path(a.spec).read_text()))[f"ml_s{a.seed}"]
    if spec["kind"] != "ml8":
        raise SystemExit("the oracle wraps an ml8 spec (RC-ABR 8 exposes its scores)")
    path = ml8.RUNS / "oracle8" / a.name / f"{a.split}_0_1500.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    done = {json.loads(x)["i"] for x in path.read_text().splitlines()} if path.exists() else set()
    todo = [i for i in range(1500) if i not in done]
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "2")), initializer=_init,
                             initargs=(a.split, spec, a.recall, a.fpr)) as ex, \
            path.open("a") as fh:
        for i, r in zip(todo, ex.map(_one, todo, chunksize=2), strict=True):
            fh.write(json.dumps({"i": i, "row": r}) + "\n")
            fh.flush()
    rows = [json.loads(x)["row"] for x in path.read_text().splitlines()]
    m = {k: float(np.mean([r["m"]["oracle"][k] for r in rows])) for k in ml8.SUPERIOR + ("bitrate_mbps", "startup_s")}
    print(f"[oracle8 {a.name} {a.split} s{a.seed}] " + " ".join(f"{k} {v:.4f}" for k, v in m.items()), flush=True)


if __name__ == "__main__":
    main()
