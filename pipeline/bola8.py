#!/usr/bin/env python3
"""The user's post-Part-B goal on open data: the ML beats BOLA on QoE and on all five stall metrics.

    cd abr_v2 && python ../pipeline/bola8.py <candidate> [--splits dev6,devcheck]

For the 5-seed mean and for each seed alone: one-sided recording-clustered paired bootstrap (10,000 resamples,
alpha 0.05, ml8's statistic) of the ML against BOLA on QoE and the five stall metrics; PASS if all six pass in every
unit on every split. Also prints the 5-seed mean against every comparator of the final roster as win / tie / loss
with the percentage difference (positive = the ML is better), so the cost of the goal elsewhere is visible.
Writes p8_runs/iter8/<candidate>/bola_<split>.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import ml8  # noqa: E402

COMPS = ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer")


def load(path: Path) -> dict[int, dict]:
    d: dict[int, dict] = {}
    for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
        d.setdefault(e["i"], {"name": e["row"]["name"], "m": {}})["m"].update(e["row"]["m"])
    return d


def test(ml: np.ndarray, comp: np.ndarray, metric: str, cl: list[str]) -> dict:
    from common import clustered_bootstrap
    diff = (ml - comp) if ml8.HIGHER.get(metric) else (comp - ml)
    p = float(clustered_bootstrap(diff, cl, 0.0, 0.05, 1).p_sup)
    return {"pct": float(100 * diff.mean() / abs(comp.mean())), "p": p, "win": bool(p < 0.05 and diff.mean() > 0)}


def main() -> None:
    from common import recording_of
    ap = argparse.ArgumentParser()
    ap.add_argument("cand")
    ap.add_argument("--splits", default="dev6,devcheck")
    a = ap.parse_args()
    ok_all = True
    for split in a.splits.split(","):
        b = load(ml8.RUNS / "final8" / f"{split}_0_1500.jsonl")
        c = load(ml8.RUNS / "iter8" / a.cand / f"{split}_0_1500.jsonl")
        cl = [recording_of(b[i]["name"]) for i in range(1500)]

        def ml(m: str, seeds: list[int]) -> np.ndarray:
            return np.mean([[c[i]["m"][f"ml_s{k}"][m] for i in range(1500)] for k in seeds], axis=0)

        def cp(comp: str, m: str) -> np.ndarray:
            return np.array([b[i]["m"][comp][m] for i in range(1500)])

        out: dict = {"bola_units": {}, "mean_vs_all": {}}
        print(f"== {a.cand} {split}")
        for unit, seeds in [("mean", list(range(5)))] + [(f"s{k}", [k]) for k in range(5)]:
            res = {m: test(ml(m, seeds), cp("bola", m), m, cl) for m in ml8.SUPERIOR}
            out["bola_units"][unit] = res
            ok = all(r["win"] for r in res.values())
            ok_all &= ok
            print(f"  {unit:4s} vs BOLA {'PASS' if ok else 'FAIL'}: "
                  + " | ".join(f"{m[:8]} {'W' if r['win'] else 'x'}{r['pct']:+.1f}% p{r['p']:.3f}" for m, r in res.items()))
        for comp in COMPS:
            res = {m: test(ml(m, list(range(5))), cp(comp, m), m, cl) for m in ml8.SUPERIOR}
            out["mean_vs_all"][comp] = res
            print(f"  mean vs {comp:16s} " + " | ".join(
                f"{m[:8]} {'W' if r['win'] else ('t' if r['pct'] > 0 else 'L')}{r['pct']:+.1f}%" for m, r in res.items()))
        (ml8.RUNS / "iter8" / a.cand / f"bola_{split}.json").write_text(json.dumps(out, indent=1))
    print(f"[bola8 {a.cand}] BOLA row (QoE + five stall metrics, mean and every seed, {a.splits}): "
          f"{'PASS' if ok_all else 'FAIL'}")


if __name__ == "__main__":
    main()
