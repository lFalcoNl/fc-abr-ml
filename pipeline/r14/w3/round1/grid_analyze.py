"""Step B scoring and selection (rule in grid.json). python3 -I grid_analyze.py [--stage 1|2] -> results/GRID.md, results/grid.json"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
RUNS, RES = HERE / "runs", HERE / "results"
PRIM = {"yin_qoe": +1, "vmaf_mean": +1, "rebuffer_ratio": -1}          # sign: +1 higher is better
KEYS = ["yin_qoe", "rebuffer_ratio", "vmaf_mean", "stall_count", "startup_s", "bitrate_kbps", "switches", "p1203"]
COMP = ["dashjs_throughput", "dashjs_bola"]
B = 4000


def load(arm: str) -> dict[tuple[str, int], dict]:
    p = RUNS / f"{arm}.jsonl"
    return {(e["split"], e["i"]): e["m"] for e in map(json.loads, p.read_text().splitlines()) if e.get("m")} if p.exists() else {}


def boot(d: np.ndarray, rng: np.random.Generator) -> tuple[float, float]:
    n = len(d)
    bm = d[rng.integers(0, n, (B, n))].mean(1)
    return float(np.percentile(bm, 2.5)), float(np.percentile(bm, 97.5))


def table(vid: str, seeds: list[int], smp: dict) -> dict:
    rng = np.random.default_rng(14)
    out = {}
    for st in ("all", "hard"):
        cells = [(s, i) for s, i in smp[st]]
        ml = [load(f"{vid}_s{k}") for k in seeds]
        ok = [c for c in cells if all(c in m for m in ml) and all(c in load(a) for a in COMP)]
        res = {"n": len(ok), "means": {}, "diffs": {}}
        mlv = {k: np.array([np.mean([m[c][k] for m in ml]) for c in ok], float) for k in KEYS}
        for k in KEYS:
            res["means"][k] = float(np.mean(mlv[k]))
        for comp in (*COMP, "robustmpc_vq"):
            cm = load(comp)
            for k in KEYS:
                cc = [c for c in ok if c in cm]
                if not cc:
                    continue
                d = np.array([np.mean([m[c][k] for m in ml]) - cm[c][k] for c in cc], float)
                lo, hi = boot(d, rng)
                res["diffs"][f"{k}|{comp}"] = {"mean": float(d.mean()), "sd": float(d.std(ddof=1)) if len(d) > 1 else 0.0, "lo": lo, "hi": hi}
        out[st] = res
    return out


def score(t: dict) -> tuple[float, list[str]]:
    zs, bad = [], []
    for st in ("all", "hard"):
        for comp in COMP:
            for k, sgn in PRIM.items():
                d = t[st]["diffs"].get(f"{k}|{comp}")
                if d is None:
                    continue
                if d["sd"] > 0:
                    zs.append(sgn * d["mean"] / d["sd"])
                if (sgn > 0 and d["hi"] < 0) or (sgn < 0 and d["lo"] > 0):
                    bad.append(f"{st}/{comp}/{k}")
    return (min(zs) if zs else float("nan")), bad


def main() -> None:
    grid = json.loads((HERE / "grid.json").read_text())
    smp = json.loads((HERE / "devtrain_sample.json").read_text())
    stage = int(sys.argv[sys.argv.index("--stage") + 1]) if "--stage" in sys.argv else 1
    RES.mkdir(exist_ok=True)
    seeds = [0] if stage == 1 else [0, 1, 2, 3, 4]
    vids = [v["id"] for v in grid["variants"]] if stage == 1 else ["g0", json.loads((HERE / "selected.json").read_text())["id"]]
    allres, md = {}, [f"# Step B grid, stage {stage} (dev-train, seeds {seeds})\n"]
    for vid in dict.fromkeys(vids):
        t = table(vid, seeds, smp)
        sc, bad = score(t)
        allres[vid] = {"table": t, "score": sc, "bad_cells": bad}
        md.append(f"\n## {vid}: score (min standardized primary diff) {sc:.3f}; cells with CI wholly on the comparator's side: {bad or 'none'}\n")
        md.append("| stratum | comparator | metric | ML-minus-comp mean [95% CI] |\n|---|---|---|---|")
        for st in ("all", "hard"):
            for comp in COMP:
                for k in PRIM:
                    d = t[st]["diffs"].get(f"{k}|{comp}")
                    if d:
                        md.append(f"| {st} (n {t[st]['n']}) | {comp} | {k} | {d['mean']:.4g} [{d['lo']:.4g}, {d['hi']:.4g}] |")
    feas = [v for v in allres if not allres[v]["bad_cells"]]
    pool = feas or list(allres)
    best = max(pool, key=lambda v: (-1e9 if np.isnan(allres[v]["score"]) else allres[v]["score"]))
    md.append(f"\nSelected (rule: max score among settings with no bad cell; if none, max score overall): {best}; feasible: {feas or 'none'}")
    (RES / f"grid_stage{stage}.json").write_text(json.dumps({"selected": best, "feasible": feas, "res": allres}, indent=1))
    (RES / f"GRID_stage{stage}.md").write_text("\n".join(md) + "\n")
    if stage == 1:
        (HERE / "selected.json").write_text(json.dumps({"id": best}))
    print("\n".join(md))


if __name__ == "__main__":
    main()
