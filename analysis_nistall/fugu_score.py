#!/usr/bin/env python3
"""Score TTP-MPC (simulator-faithful Fugu approximation) on Puffer dev and compare it with every baseline and
the ML (AMENDMENT_FUGU.md). Dev only; never the test split.

    cd abr_v2 && python ../analysis_nistall/fugu_score.py verify     # committed tuned-MPC rows must reproduce
    cd abr_v2 && python ../analysis_nistall/fugu_score.py score       # horizons 5, 3, 8 on all 1500 dev windows
    cd abr_v2 && python ../analysis_nistall/fugu_score.py report      # tables (analysis_nistall/fugu_report.md)
"""
from __future__ import annotations

EXPLORATORY_BANNER = '> **EXPLORATORY, NOT EVIDENCE.** PREREG3-era Puffer dev numbers: about 20 candidates were scored on these same 1500 dev windows (selection-biased), under physics v3 with the defects of AUDIT_2026-10-16.md (RTT counted twice, oracle first decision, near-future RTT, unequal size information). Superseded by PREREG4.'

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))
OUT = ROOT / "analysis_nistall" / "fugu"
COMMITTED = ROOT / "pipeline" / "dev_runs" / "p3" / "P6" / "rows.json"
HORIZONS = (5, 3, 8)
_S: dict = {}


def _committed():
    return json.loads(COMMITTED.read_text())


def _dev_windows():
    import puffer
    wins = puffer.load("dev")
    names = [r["name"] for r in _committed()["rows"]]
    by = {w.name: w for w in wins}
    missing = [n for n in names if n not in by]
    if missing:
        raise SystemExit(f"rebuilt dev windows lack {len(missing)} committed names; refusing")
    return [by[n] for n in names]


def verify() -> None:
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from common import baseline_roster
    from metrics3 import metrics14
    c = _committed()
    pols = baseline_roster(c["baseline_params"])
    cfg = Config()
    wins = _dev_windows()
    bad = 0
    for k in range(20):
        for b in ("mpc", "bola"):
            got = metrics14(simulate(pols[b], wins[k], cfg.ladder, SimConfig(policy=cfg.policy)))
            ref = c["rows"][k]["m"][b]
            diff = max(abs(got[m] - ref[m]) for m in ref)
            if diff > 1e-9:
                bad += 1
                print(f"MISMATCH window {k} {b}: max |diff| {diff:.3g}")
    print("verify:", "OK, 20 windows x (mpc, bola) reproduce the committed rows exactly" if not bad else f"{bad} mismatches")
    if bad:
        raise SystemExit(1)


def _init(paths):
    import torch
    torch.set_num_threads(1)
    _S["wins"] = _dev_windows()
    from abr.config import Config
    from abr.policy.ttp_mpc import TTPMPCPolicy, load_ttp
    nets = load_ttp(str(OUT / "ttp_s0.npz"))
    lad = Config().ladder
    _S["pols"] = {f"ttp_mpc_h{h}": TTPMPCPolicy(lad, nets, horizon=h, name=f"ttp_mpc_h{h}") for h in HORIZONS}


def _one(i):
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from metrics3 import metrics14
    cfg = Config()
    w = _S["wins"][i]
    return i, {"name": w.name, "m": {k: metrics14(simulate(p, w, cfg.ladder, SimConfig(policy=cfg.policy)))
                                     for k, p in _S["pols"].items()}}


def score() -> None:
    part = OUT / "dev_rows.jsonl"
    done = set()
    if part.exists():
        done = {json.loads(l)["i"] for l in part.read_text().splitlines() if l.strip()}
    todo = [i for i in range(1500) if i not in done]
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init, initargs=(None,)) as ex, \
            part.open("a") as fh:
        for n, (i, row) in enumerate(ex.map(_one, todo, chunksize=5)):
            fh.write(json.dumps({"i": i, "row": row}) + "\n")
            if n % 100 == 0:
                fh.flush()
                print(f"[fugu score] {len(done) + n + 1}/1500", flush=True)
    print("[fugu score] done", flush=True)


B = 10000


def _boot(d, cl):
    from abr.eval.clustered import replicate_means
    m = replicate_means(d, cl, B, 0)
    return float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))

METRICS = [("Quality", "qoe_lin", "linear QoE", 1), ("Quality", "qoe_log", "log QoE", 1), ("Quality", "qoe_hd", "HD QoE", 1),
           ("Quality", "p1203", "P.1203 MOS", 1), ("Quality", "top_share", "top-quality share", 1),
           ("Stalls", "rebuffer_s", "rebuffer s", -1), ("Stalls", "rebuffer_ratio", "rebuffer ratio", -1),
           ("Stalls", "stall_count", "stall count", -1), ("Stalls", "longest_stall_s", "longest stall s", -1),
           ("Stalls", "stalled", "sessions stalled", -1), ("Other", "bitrate_mbps", "mean bitrate Mb/s", 1),
           ("Other", "switches", "switch count", -1), ("Other", "switch_size_mbps", "switch size Mb/s", -1),
           ("Startup", "startup_s", "startup s", -1)]


def _fmt(key, v):
    return f"{100 * v:.1f}%" if key == "stalled" else (f"{v:.4f}" if key == "rebuffer_ratio" else f"{v:.3f}")


def report() -> None:
    c = _committed()
    rows = c["rows"]
    fr = {json.loads(l)["i"]: json.loads(l)["row"] for l in (OUT / "dev_rows.jsonl").read_text().splitlines() if l.strip()}
    assert len(fr) == 1500 and all(fr[i]["name"] == rows[i]["name"] for i in range(1500))
    cl = [r["name"].split("#")[0] for r in rows]
    tune = {h: float(np.mean([fr[i]["m"][f"ttp_mpc_h{h}"]["qoe_lin"] for i in range(1500)])) for h in HORIZONS}
    h = max(tune, key=tune.get)
    F = {k: np.array([fr[i]["m"][f"ttp_mpc_h{h}"][k] for i in range(1500)]) for _, k, *_ in METRICS}
    seeds = [s for s in rows[0]["m"] if s.startswith("ml_s")]
    ML = {k: np.array([np.mean([r["m"][s][k] for s in seeds]) for r in rows]) for _, k, *_ in METRICS}
    bases = [b for b in rows[0]["m"] if not b.startswith("ml_s")]
    BV = {b: {k: np.array([r["m"][b][k] for r in rows]) for _, k, *_ in METRICS} for b in bases}
    qoe = {b: float(BV[b]["qoe_lin"].mean()) for b in bases}
    qoe["ttp_mpc"] = float(F["qoe_lin"].mean())
    best = max(qoe, key=qoe.get)
    L = [EXPLORATORY_BANNER + "\n\n" + "# TTP-MPC (simulator-faithful approximation of Fugu) on Puffer dev, 1500 windows\n",
         f"Horizon tuning (pooled linear QoE): {json.dumps({f'H{k}': round(v, 4) for k, v in tune.items()})}; chosen H = {h} "
         "(paper default 5). TTP trained on Puffer TRAIN only (analysis_nistall/fugu/ttp_s0_meta.json).\n",
         "Baselines by pooled linear QoE (higher better): " + ", ".join(f"{b} {v:.3f}" for b, v in sorted(qoe.items(), key=lambda x: -x[1]))
         + f". **Best baseline by QoE: {best}.**\n",
         "## ML (P6, 5-seed mean, PRE-PARITY: planned with real segment sizes) vs TTP-MPC and tuned MPC\n",
         "Marks: ML vs that controller, 95% recording-clustered bootstrap CI in the good direction: W better, T tie, L worse; "
         "startup NI margin max(10%, 0.25 s).\n", "| group | metric (direction) | ML P6 | TTP-MPC | vs TTP-MPC | tuned MPC | vs MPC |",
         "|---|---|---|---|---|---|---|"]
    for grp, k, name, sign in METRICS:
        cells = []
        for other in (F[k], BV["mpc"][k]):
            lo, hi = _boot(sign * (ML[k] - other), cl)
            if k == "startup_s":
                mark = "W" if lo > 0 else ("NI" if lo > -max(0.1 * other.mean(), 0.25) else "L")
            else:
                mark = "W" if lo > 0 else ("L" if hi < 0 else "T")
            cells.append(mark)
        L.append(f"| {grp} | {name} ({'higher' if sign > 0 else 'lower'} better) | {_fmt(k, ML[k].mean())} | {_fmt(k, F[k].mean())} | "
                 f"{cells[0]} | {_fmt(k, BV['mpc'][k].mean())} | {cells[1]} |")
    L += ["", "## TTP-MPC vs every other baseline (TTP-MPC minus baseline; marks for TTP-MPC)\n",
          "| baseline | linear QoE | rebuffer s | stall count | longest stall s | sessions stalled |", "|---|---|---|---|---|---|"]
    for b in bases:
        cells = []
        for k, sign in (("qoe_lin", 1), ("rebuffer_s", -1), ("stall_count", -1), ("longest_stall_s", -1), ("stalled", -1)):
            d = sign * (F[k] - BV[b][k]); lo, hi = _boot(d, cl)
            cells.append(f"{d.mean():+.3f} {'W' if lo > 0 else ('L' if hi < 0 else 'T')}")
        L.append(f"| {b} | " + " | ".join(cells) + " |")
    p16 = {"qoe_lin": 0.314, "rebuffer_s": 1.189, "stall_count": 0.635, "longest_stall_s": 0.462, "stalled": 0.072}
    L += ["", "## Parity P16 (one seed, means only: MPC value + logged difference) vs TTP-MPC\n",
          "| metric | P16 parity (seed 0) | TTP-MPC | P16 minus TTP-MPC (good direction) |", "|---|---|---|---|"]
    for k, sign in (("qoe_lin", 1), ("rebuffer_s", -1), ("stall_count", -1), ("longest_stall_s", -1), ("stalled", -1)):
        v16 = BV["mpc"][k].mean() + sign * p16[k]
        L.append(f"| {k} | {_fmt(k, v16)} | {_fmt(k, F[k].mean())} | {sign * (v16 - F[k].mean()):+.4f} |")
    text = "\n".join(L) + "\n"
    (ROOT / "analysis_nistall" / "fugu_report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    {"verify": verify, "score": score, "report": report}[sys.argv[1]]()
