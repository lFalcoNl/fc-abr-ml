"""Round 4 startup diagnosis (hard windows, seed 0): first 3 segments (the 6-s fill) of n1 vs released_bba / robustmpc / mpc, and a hybrid
'h0' = n1's spec with rung 0 forced for the fill and dp0's planner from segment 4 (the startup fix off; the policy's playing-phase scores unchanged).

    nice -n 19 python3 -I diag_startup.py run [--workers 3]  -> diag/startup.jsonl.gz-to-be; python3 -I diag_startup.py report -> diag/STARTUP.md
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "released_l14"))
import r4common as R  # noqa: E402

C = R.C
OUT = HERE / "diag"
_S: dict[str, Any] = {}
REL = ["released_bba", "released_robustmpc", "released_mpc"]


def _init() -> None:
    C.init()
    import pilot
    pilot._S.update(r9=C._W["r9"], tcp=C._W["tcp"], pols={})
    import released_l14 as RL
    _S["RL"] = RL
    g = json.loads((HERE / "grid_v2.json").read_text())
    _S["n1"] = next(v for v in g["variants"] if v["id"] == "n1")


def ml_play(w: Any, variant: dict[str, Any]) -> Any:
    from p4 import sim_config

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    v = _S["n1"]
    spec = C.ml_specs(v["overrides"], seeds=(0,))["ml_s0"]
    spec["stall_price"] = spec["stall_price"] * v["price_scale"]
    pol = R.build_ml(spec, variant)
    with use(penalized(pol.fetch_rule or abandon.fetch_a1, 0.5)):
        return simulate(pol, w, Config().ladder, sim_config(True))


def rec(s: Any) -> dict[str, Any]:
    from real_metrics import metrics14
    m = metrics14(s, with_p1203=False)
    return {"rungs": list(s.rungs[:6]), "dl": [float(x) for x in s.download_s[:6]], "startup": float(s.startup_s), "m": {k: m[k] for k in ("vmaf_mean", "rebuffer_ratio", "stall_count", "yin_qoe")}}


def _one(task: tuple[str, int]) -> dict[str, Any]:
    split, i = task
    w = C.window(split, i)
    n1v = _S["n1"]["variant"]
    out = {"split": split, "i": i, "n1": rec(ml_play(w, n1v)), "h0": rec(ml_play(w, {k: v for k, v in n1v.items() if k != "startup"}))}
    RL = _S["RL"]
    for a in REL:
        pol, rule = RL.build_released_l14(a)
        out[a] = rec(RL.play_window(pol, rule, w, C._W["tcp"])["session"])
    out["cap"] = float(np.median([x.bandwidth_kbps for x in w.samples[:10]]))
    return out


def run(workers: int) -> None:
    from concurrent.futures import ProcessPoolExecutor
    OUT.mkdir(exist_ok=True)
    smp = json.loads(C.SAMPLE.read_text())
    cells = [(s, i) for st in ("hard", "all") for s, i in smp[st]]
    with ProcessPoolExecutor(workers, initializer=_init) as ex, gzip.open(OUT / "startup.jsonl.gz", "wt") as fh:
        for j, r in enumerate(ex.map(_one, cells, chunksize=1)):
            r["stratum"] = "hard" if j < len(smp["hard"]) else "all"
            fh.write(json.dumps(r) + "\n")
            if j % 20 == 0:
                print(f"[startup] {j + 1}/{len(cells)}", flush=True)


def report() -> None:
    import grid_analyze4  # noqa: F401
    import grid_analyze2 as A
    import ladder14 as L
    rows = [json.loads(x) for x in gzip.open(OUT / "startup.jsonl.gz", "rt")]
    rng = np.random.default_rng(14)
    arms = ["n1", "h0", *REL]
    md = ["# Startup diagnosis (seed 0; first 3 segments = the 6-s fill)\n"]
    for st in ("hard", "all"):
        rr = [r for r in rows if r["stratum"] == st]
        md += [f"## {st} (n {len(rr)})\n", "| arm | startup s | rung seg1 / seg2 / seg3 (mean) | dl s seg1 / seg2 / seg3 | kbit fetched in fill | effective kb/s in fill | hard-window VMAF | rebuffer ratio | stalls |", "|---|---|---|---|---|---|---|---|---|"]
        for a in arms:
            su = np.mean([r[a]["startup"] for r in rr])
            ru = np.mean([r[a]["rungs"][:3] for r in rr], 0)
            dl = np.mean([r[a]["dl"][:3] for r in rr], 0)
            kb = np.mean([sum(L.SIZES_KBIT[x][k % L.N_SEG] for k, x in enumerate(r[a]["rungs"][:3])) for r in rr])
            ef = kb / max(np.mean([sum(r[a]["dl"][:3]) for r in rr]), 1e-9)
            md.append(f"| {a} | {su:.2f} | {ru[0]:.2f} / {ru[1]:.2f} / {ru[2]:.2f} | {dl[0]:.2f} / {dl[1]:.2f} / {dl[2]:.2f} | {kb:.0f} | {ef:.0f} | {np.mean([r[a]['m']['vmaf_mean'] for r in rr]):.2f} | {np.mean([r[a]['m']['rebuffer_ratio'] for r in rr]):.5f} | {np.mean([r[a]['m']['stall_count'] for r in rr]):.2f} |")
        md.append("\nStartup diff, ML minus comparator [95% CI] (s):\n")
        md.append("| ML arm | " + " | ".join(REL) + " | n1 |\n|---|" + "---|" * (len(REL) + 1))
        for a in ("n1", "h0"):
            cells = []
            for c in (*REL, "n1"):
                if c == a:
                    cells.append("-")
                    continue
                x = np.array([r[a]["startup"] - r[c]["startup"] for r in rr])
                lo, hi = A.boot(x, rng)
                cells.append(f"{x.mean():+.2f} [{lo:.2f}, {hi:.2f}]")
            md.append(f"| {a} | " + " | ".join(cells) + " |")
        md.append("")
    hr = [r for r in rows if r["stratum"] == "hard"]
    gap = np.array([r["n1"]["startup"] - r["released_bba"]["startup"] for r in hr])
    slow = np.array([r["cap"] < 1500 for r in hr])
    md.append(f"Gap n1 - bba by first-10-s median capacity: capacity < 1500 kb/s ({slow.sum()} windows) {gap[slow].mean():+.2f} s; >= 1500 ({(~slow).sum()}) {gap[~slow].mean():+.2f} s.")
    md.append(f"Windows where n1 picks rung >= 1 for seg 2 or 3: {np.mean([max(r['n1']['rungs'][1:3]) > 0 for r in hr]):.2f}; bba {np.mean([max(r['released_bba']['rungs'][1:3]) > 0 for r in hr]):.2f}; robustmpc {np.mean([max(r['released_robustmpc']['rungs'][1:3]) > 0 for r in hr]):.2f}.")
    (OUT / "STARTUP.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "report"])
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    run(a.workers) if a.cmd == "run" else report()
