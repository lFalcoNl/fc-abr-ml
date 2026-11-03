"""Round 2 scoring and selection (rule in grid.json). python3 -I grid_analyze2.py [--stage 1|2] -> results/GRID2_stage{N}.md/json, selected2.json (stage 1)."""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
R1 = HERE.parent / "round1"
REL = HERE.parent / "released_l14" / "rows"
RES = HERE / "results"
PRIM = {"yin_qoe": +1, "vmaf_mean": +1, "rebuffer_ratio": -1}          # sign: +1 higher is better
KEYS = ["yin_qoe", "rebuffer_ratio", "vmaf_mean", "stall_count", "startup_s", "bitrate_kbps", "switches", "p1203"]
SCORED = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
DESCR = ["released_bba", "released_mpc"]
B = 4000


def load(arm: str) -> dict[tuple[str, int], dict]:
    for p in (HERE / "runs" / f"{arm}.jsonl.gz", HERE / "runs" / f"{arm}.jsonl", R1 / "runs" / f"{arm}.jsonl.gz", REL / f"{arm}.jsonl.gz"):
        if p.exists():
            op = gzip.open(p, "rt") if p.suffix == ".gz" else p.open()
            with op as f:
                return {(e.get("split", "rp9"), e["i"]): e["m"] for e in map(json.loads, (x for x in f if x.strip())) if e.get("m")}
    return {}


def boot(d: np.ndarray, rng: np.random.Generator) -> tuple[float, float]:
    n = len(d)
    bm = d[rng.integers(0, n, (B, n))].mean(1)
    return float(np.percentile(bm, 2.5)), float(np.percentile(bm, 97.5))


def table(vid: str, seeds: list[int], smp: dict) -> dict:
    rng = np.random.default_rng(14)
    ml = [load(f"{vid}_s{k}") for k in seeds]
    cmp_rows = {c: load(c) for c in SCORED + DESCR}
    out = {}
    for st in ("all", "hard"):
        cells = [(s, i) for s, i in smp[st]]
        ok = [c for c in cells if all(c in m for m in ml) and all(c in cmp_rows[a] for a in SCORED)]
        res = {"n": len(ok), "means": {}, "diffs": {}}
        mlv = {k: np.array([np.mean([m[c][k] for m in ml]) for c in ok], float) for k in KEYS}
        for k in KEYS:
            res["means"][k] = float(np.mean(mlv[k])) if len(ok) else float("nan")
        for comp in SCORED + DESCR:
            cm = cmp_rows[comp]
            for k in KEYS:
                cc = [c for c in ok if c in cm and cm[c].get(k) is not None]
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
        for comp in SCORED:
            for k, sgn in PRIM.items():
                d = t[st]["diffs"].get(f"{k}|{comp}")
                if d is None:
                    continue
                if d["sd"] > 0:
                    zs.append(sgn * d["mean"] / d["sd"])
                if (sgn > 0 and d["hi"] < 0) or (sgn < 0 and d["lo"] > 0):
                    bad.append(f"{st}/{comp}/{k}")
    return (min(zs) if zs else float("nan")), bad


def md_table(md: list[str], t: dict, comps: list[str]) -> None:
    md.append("| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |\n|---|---|---|---|---|")
    for st in ("all", "hard"):
        for comp in comps:
            for k, sgn in PRIM.items():
                d = t[st]["diffs"].get(f"{k}|{comp}")
                if d:
                    z = f"{sgn * d['mean'] / d['sd']:.2f}" if d["sd"] > 0 else "-"
                    md.append(f"| {st} (n {t[st]['n']}) | {comp} | {k} | {d['mean']:.4g} [{d['lo']:.4g}, {d['hi']:.4g}] | {z} |")


def main() -> None:
    grid = json.loads((HERE / "grid.json").read_text())
    smp = json.loads((R1 / "devtrain_sample.json").read_text())
    stage = int(sys.argv[sys.argv.index("--stage") + 1]) if "--stage" in sys.argv else 1
    RES.mkdir(exist_ok=True)
    pool = [v["id"] for v in grid["variants"]]
    if stage == 1:
        seeds, vids = [0], ["g8", *pool]
    else:
        sel = json.loads((HERE / "selected2.json").read_text())["id"]
        seeds, vids = [0, 1, 2, 3, 4], ["g8", sel]
    allres, md = {}, [f"# Round 2 grid, stage {stage} (dev-train, seeds {seeds})\n"]
    for vid in vids:
        t = table(vid, seeds, smp)
        sc, bad = score(t)
        allres[vid] = {"table": t, "score": sc, "bad_cells": bad}
        md.append(f"\n## {vid}{' (reference)' if vid == 'g8' else ''}: score (min z over scored cells) {sc:.3f}; losing cells (CI wholly on the comparator's side): {bad or 'none'}\n")
        md_table(md, t, SCORED)
        md.append("\nDescriptive (not scored):\n")
        md_table(md, t, DESCR)
        md.append("\nOther metrics, ML mean (all / hard): " + "; ".join(f"{k} {t['all']['means'][k]:.4g} / {t['hard']['means'][k]:.4g}" for k in ("stall_count", "startup_s", "switches", "bitrate_kbps", "p1203")) + "\n")
    cand = [v for v in vids if v != "g8"] if stage == 1 else [vids[1]]
    feas = [v for v in cand if not allres[v]["bad_cells"]]
    best = max(feas or cand, key=lambda v: -1e9 if np.isnan(allres[v]["score"]) else allres[v]["score"])
    md.append(f"\nSelected (max score among feasible variants of the pool; if none feasible, max score overall): {best}; feasible: {feas or 'none'}")
    (RES / f"grid2_stage{stage}.json").write_text(json.dumps({"selected": best, "feasible": feas, "res": allres}, indent=1))
    (RES / f"GRID2_stage{stage}.md").write_text("\n".join(md) + "\n")
    if stage == 1:
        (HERE / "selected2.json").write_text(json.dumps({"id": best}))
    print("\n".join(md))


if __name__ == "__main__":
    main()
