#!/usr/bin/env python3
"""R14 experiment "outage forecast": would a better forecast of link collapses improve r11c?  Development data only.

    cd /home/user/fc-abr/abr_v2 && python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_outage_forecast.py --dry
    python3 -I .../exp_outage_forecast.py --full                  # estimated runtime + the exact detached command
    python3 -I .../exp_outage_forecast.py --run info              # E1  trace-level information ceiling (no simulator; ~6 min)
    python3 -I .../exp_outage_forecast.py --run ceiling           # E2  controller-level foresight bounds, 20 windows
    python3 -I .../exp_outage_forecast.py --run caution           # E3  price of blanket caution, 20 typical windows
    python3 -I .../exp_outage_forecast.py --run bank|fit|grid|sim|score   # E4 (FULL, gated on E1-E3, see gate_status)

Stages are resumable (jsonl by window / cached npz).  Nothing is written outside this directory's results_outage_forecast/;
the main checkout is only read.  Splits: train6 (TRAIN days), trainsel, rp9 (RP9's week, burned since LEDGER R11-start).
dev6 / devcheck window files are NOT in the current checkout (FileNotFoundError); the script uses what exists.
No sealed data is read (outage14.ALLOWED; r9/r13 refuse sealed splits).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np  # noqa: E402

import outage14 as O  # noqa: E402  (puts the main checkout's src, pipeline, realplayer11 on sys.path)

OUT = HERE / "results_outage_forecast"
MAIN = O.MAIN
# ---- pre-stated before the first FULL run (fix_outage_forecast.md, section 5) ----
HP = {"rho": 0.1, "n_hz": 2, "gamma": 0.5, "lo": 0.67, "hi": 1.5, "horizon_s": 8}
GRID = [{"rho": r, "gamma": g} for r in (0.05, 0.1, 0.2) for g in (0.0, 0.5, 1.0)]
GATE = {"d_auc_min": 0.01, "min_qoe_gain": -0.01, "stall_gain_frac": 0.10}   # see gate_status
# the 20 RP9-week windows where r11c seed 0 stalls most (p11_runs/t15_rp9; 98% of that seed's stall seconds): bounds only
STALLIEST = [1941, 964, 1384, 653, 360, 990, 567, 437, 56, 1243, 2661, 318, 2486, 1338, 1615, 344, 1634, 2510, 297, 1106]
TYPICAL = list(range(75, 3000, 150))                         # 20 evenly spaced RP9-week windows (not selected on outcome)
N_SPLIT = {"trainsel": 1000, "rp9": 3000}


def quiet() -> None:
    import logging
    for n in list(logging.root.manager.loggerDict) + ["p1203Pq", "itu_p1203"]:
        if "p1203" in n.lower():
            logging.getLogger(n).setLevel(logging.ERROR)


# ================================================================================================== E1: information ceiling
def stage_info(n_train: int = 6000, n_test: int = 3000, mlp_seeds: int = 3, out: Path | None = None) -> dict[str, Any]:
    """Trace-level ceiling.  Features of the link's own past, one second resolution (more than any player sees):
    A = capacity history, R = RTT precursors, T = time in the window.  Fit on train6, score on rp9 (other days, other
    recordings).  AUC for 'collapse within H s' (H = 4, 8, 12), recall at 2% and 5% flagged, and the same on fresh
    onsets only (no dip in the last 8 s).  Recording-cluster bootstrap of AUC(A+R) - AUC(A)."""
    dest = out or (OUT / "info.json")
    t0 = time.time()
    tr, te = O.load_traces("train6", n_train), O.load_traces("rp9", n_test)
    a, b = O.trace_rows(tr), O.trace_rows(te)
    onset = b["A"][:, 6] >= math.log(0.5)                       # worst second of the last 8 s above half the level
    res: dict[str, Any] = {"n_rows_train": int(len(a["y"])), "n_rows_test": int(len(b["y"])),
                           "events_test": {str(h): int(b["y"][:, i].sum()) for i, h in enumerate(O.HORIZONS)},
                           "onset_share_of_rows": float(onset.mean()),
                           "events_test_onset": {str(h): int((b["y"][:, i] & onset).sum()) for i, h in enumerate(O.HORIZONS)},
                           "H": {}}
    sets = {"A": ["A"], "A+R": ["A", "R"], "A+R+T": ["A", "R", "T"]}
    for hi, h in enumerate(O.HORIZONS):
        yb, ya = b["y"][:, hi], a["y"][:, hi]
        r: dict[str, Any] = {}
        preds: dict[str, np.ndarray] = {}
        for nm, ks in sets.items():
            xa, xb = (np.concatenate([d[k] for k in ks], 1) for d in (a, b))
            pl = O.predict_logistic(O.fit_logistic(xa, ya), xb)
            pm = np.mean([O.fit_mlp(xa, ya, seed=s, epochs=10)(xb) for s in range(mlp_seeds)], axis=0)
            preds[nm + "|lr"], preds[nm + "|mlp"] = pl, pm
            r[nm] = {"auc_logit": O.auc(pl, yb), "auc_mlp": O.auc(pm, yb),
                     "recall2_mlp": O.recall_at_flag(pm, yb, 0.02), "recall5_mlp": O.recall_at_flag(pm, yb, 0.05),
                     "onset_auc_mlp": O.auc(pm[onset], yb[onset]), "onset_recall2_mlp": O.recall_at_flag(pm[onset], yb[onset], 0.02)}
        for kind in ("lr", "mlp"):
            lo, hi_ = O.window_bootstrap(b["win"], te["rec"], lambda idx, k=kind: O.auc(preds[f"A+R|{k}"][idx], yb[idx])
                                         - O.auc(preds[f"A|{k}"][idx], yb[idx]), n_boot=200)
            r[f"d_auc_R_over_A_{kind}"] = {"point": r["A+R"]["auc_logit" if kind == "lr" else "auc_mlp"]
                                           - r["A"]["auc_logit" if kind == "lr" else "auc_mlp"], "ci95": [lo, hi_]}
        res["H"][str(h)] = r
        print(f"[info H={h}s] " + " | ".join(f"{nm}: AUC lr {v['auc_logit']:.3f} mlp {v['auc_mlp']:.3f} rec@2% {v['recall2_mlp']:.2f} "
                                             f"onset-AUC {v['onset_auc_mlp']:.3f}" for nm, v in ((k, r[k]) for k in sets)), flush=True)
        print(f"          dAUC(A+R - A): logit {r['d_auc_R_over_A_lr']['point']:+.4f} {np.round(r['d_auc_R_over_A_lr']['ci95'], 4).tolist()}"
              f"  mlp {r['d_auc_R_over_A_mlp']['point']:+.4f} {np.round(r['d_auc_R_over_A_mlp']['ci95'], 4).tolist()}", flush=True)
    res["seconds"] = round(time.time() - t0, 1)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(res, indent=1))
    return res


# =============================================================================================== controller-level helpers
def r11c_spec(seed: int) -> dict[str, Any]:
    import cand13
    return cand13.specs("r11c")[f"ml_s{seed}"]


def trig_rule(pol: Any, spec: dict[str, Any], head: Any, p_ref: float, hp: dict[str, Any]) -> Any:
    """r11c's trigger (same net, same threshold x1.5, same steady test) with the hazard-scaled threshold."""
    from abr.policy.stallnet import StallNet
    rule, args = spec["abandon"]
    ts, margin, fill, guard, min_k, smk, persist = args
    return O.fetch_learned11_hz(pol, StallNet(str(MAIN / spec["abandon_net"])), float(spec["abandon_threshold"]) * float(ts),
                                head, p_ref, hp["gamma"], hp["lo"], hp["hi"], float(margin), float(fill), float(guard),
                                float(min_k), float(smk), int(persist))


def make_arm(arm: str, seed: int = 0, head: Any = None, p_ref: float = 0.01, hp: dict[str, Any] | None = None) -> Any:
    """Policies of every arm.  base = r11c unchanged; plan / trig / both = the three entries of the hazard head;
    orc_abandon, orc_request, floor = bounds; const<p> = a hazard with no information (price of blanket caution)."""
    import specs13

    from abr.eval.abandon9 import fetch_oracle
    hp = hp or HP
    if arm == "floor":
        return O.Floor()
    spec = r11c_spec(seed)
    pol = specs13.build(spec)
    if arm == "base":
        return pol
    if arm == "orc_abandon":
        pol.fetch_rule = fetch_oracle
    elif arm == "orc_request":
        pol.fs_changes = 0

        def counting(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float, playing: bool,
                     wrap: bool, pol: Any = pol) -> Any:
            f = O.fetch_foresight(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            pol.fs_changes += int(f.rung != rung)
            return f
        pol.fetch_rule = counting
    elif arm.startswith("const"):
        O.attach_planner(pol, O.ConstHead(float(arm[5:])), hp["rho"], hp["n_hz"])
    elif arm in ("plan", "trig", "both"):
        if head is None:
            raise SystemExit(f"arm {arm} needs a fitted hazard head (--run fit)")
        if arm in ("plan", "both"):
            O.attach_planner(pol, head, hp["rho"], hp["n_hz"])
        if arm in ("trig", "both"):
            pol.fetch_rule = trig_rule(pol, spec, head, p_ref, hp)
    else:
        raise SystemExit(f"unknown arm {arm!r}")
    return pol


_S: dict[str, Any] = {}


def _init(split: str, arms: list[str], seed: int, head_path: str | None, p_ref: float, hp: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    import r9
    import specs13
    quiet()
    head = O.Head.load(Path(head_path)) if head_path else None
    _S.update(split=split, r9=r9, tcp=specs13.tcp_stats(), wins={}, arms=arms, seed=seed, head=head, p_ref=p_ref, hp=hp)


def _one(i: int) -> dict[str, Any]:
    import r13
    if i not in _S["wins"]:
        _S["wins"][i] = _S["r9"].windows(_S["split"], [i])[0]
    w = _S["wins"][i]
    out, t0 = {}, time.time()
    for a in _S["arms"]:
        pol = make_arm(a, _S["seed"], _S["head"], _S["p_ref"], _S["hp"])
        m = r13.play_one(pol, w, _S["tcp"])
        if hasattr(pol, "fs_changes"):
            m["fs_changes"] = float(pol.fs_changes)
        out[a] = m
    return {"i": i, "name": w.name, "m": out, "s": round(time.time() - t0, 2)}


def play(tag: str, split: str, pos: list[int], arms: list[str], seed: int, workers: int, head_path: str | None = None,
         p_ref: float = 0.01, hp: dict[str, Any] | None = None) -> dict[str, dict[int, Any]]:
    """Play ``arms`` of ML seed ``seed`` on ``pos`` of ``split``; one jsonl per arm (resumable by window)."""
    if split not in N_SPLIT:
        raise SystemExit(f"development splits only ({sorted(N_SPLIT)}), not {split!r}")
    hp = hp or HP
    done: dict[str, dict[int, Any]] = {a: {} for a in arms}
    for a in arms:
        f = OUT / tag / split / f"{a}_s{seed}.jsonl"
        if f.exists():
            for x in f.read_text().splitlines():
                if x.strip():
                    e = json.loads(x)
                    done[a][e["i"]] = e
    todo = [i for i in pos if any(i not in done[a] for a in arms)]
    if todo:
        for a in arms:
            (OUT / tag / split).mkdir(parents=True, exist_ok=True)
        initargs = (split, arms, seed, head_path, p_ref, hp)
        if workers <= 1:
            _init(*initargs)
            it: Any = (_one(i) for i in todo)
            pool = None
        else:
            from concurrent.futures import ProcessPoolExecutor
            pool = ProcessPoolExecutor(workers, initializer=_init, initargs=initargs)
            it = pool.map(_one, todo, chunksize=2)
        fhs = {a: (OUT / tag / split / f"{a}_s{seed}.jsonl").open("a") for a in arms}
        for r in it:
            for a in arms:
                if r["i"] not in done[a]:
                    e = {"i": r["i"], "name": r["name"], "m": r["m"][a], "s": r["s"]}
                    fhs[a].write(json.dumps(e) + "\n")
                    fhs[a].flush()
                    done[a][r["i"]] = e
        for fh in fhs.values():
            fh.close()
        if pool:
            pool.shutdown()
    return done


def table(done: dict[str, dict[int, Any]], pos: list[int], arms: list[str], base: str = "base") -> None:
    cols = ("rebuffer_s", "qoe_lin", "bitrate_mbps", "abandons", "p1203")
    print(f"  {'arm':14s}{'sum_rebuf_s':>12s}{'stalled_w':>10s}" + "".join(f"{c:>13s}" for c in cols[1:]) + f"{'d_qoe_vs_base':>15s}")
    b = np.array([done[base][i]["m"]["qoe_lin"] for i in pos])
    for a in arms:
        m = [done[a][i]["m"] for i in pos]
        q = np.array([x["qoe_lin"] for x in m])
        print(f"  {a:14s}{sum(x['rebuffer_s'] for x in m):12.1f}{sum(x['rebuffer_s'] > 0 for x in m):10d}"
              + "".join(f"{np.mean([x[c] for x in m]):13.4f}" for c in cols[1:]) + f"{(q - b).mean():+15.4f}", flush=True)


# ===================================================================================================== E2 / E3 (<= 20 windows)
def stage_ceiling(workers: int) -> dict[str, Any]:
    """E2: seed 0 of r11c on its 20 stalliest RP9-week windows (selected on outcome: BOUNDS, not estimates) with
    perfect request-time foresight, clairvoyant abandonment (R10's bound), the floor and a no-information hazard."""
    arms = ["base", "orc_abandon", "orc_request", "floor", "const0.01"]
    print(f"[ceiling] r11c seed 0, the 20 stalliest RP9-week windows {STALLIEST}")
    done = play("ceiling", "rp9", STALLIEST, arms, 0, workers)
    table(done, STALLIEST, arms)
    tot = float(sum(done["base"][i]["m"]["rebuffer_s"] for i in STALLIEST))
    floor = float(sum(done["floor"][i]["m"]["rebuffer_s"] for i in STALLIEST))
    fs = float(sum(done["orc_request"][i]["m"]["rebuffer_s"] for i in STALLIEST))
    res = {"stall_s_base": tot, "stall_s_floor": floor, "stall_s_foresight": fs,
           "avoidable_s": tot - floor, "foresight_recovers_s": tot - fs,
           "fs_rung_changes": float(sum(done["orc_request"][i]["m"].get("fs_changes", 0) for i in STALLIEST)),
           "per_window": {str(i): {a: done[a][i]["m"]["rebuffer_s"] for a in arms} for i in STALLIEST}}
    print(f"[ceiling] stall seconds: base {tot:.1f} | floor (irreducible) {floor:.1f} | avoidable {tot - floor:.1f} | "
          f"foresight leaves {fs:.1f} ({res['fs_rung_changes']:.0f} rung changes in these windows)")
    (OUT / "ceiling.json").write_text(json.dumps(res, indent=1))
    return res


def stage_caution(workers: int) -> dict[str, Any]:
    """E3: the price of caution on 20 TYPICAL windows (not selected on outcome): a hazard head that knows nothing
    (constant p_out) in the planner entry."""
    arms = ["base", "const0.003", "const0.01", "const0.03"]
    done = play("caution", "rp9", TYPICAL, arms, 0, workers)
    print(f"[caution] r11c seed 0 on 20 evenly spaced RP9-week windows {TYPICAL[:3]}...; constant hazard in the planner")
    table(done, TYPICAL, arms)
    res = {a: {c: float(np.mean([done[a][i]["m"][c] for i in TYPICAL])) for c in ("qoe_lin", "bitrate_mbps", "rebuffer_s")} for a in arms}
    (OUT / "caution.json").write_text(json.dumps(res, indent=1))
    return res


# ===================================================================================================== E4 (FULL, gated)
def gate_status() -> tuple[bool, str]:
    """Pre-stated gate for E4 (written before E1 was run): the fix is worth the hours only if
    (a) RTT precursors add >= GATE['d_auc_min'] AUC at H = 8 s over the capacity history (lower 95% bound > 0) AND
    (b) perfect foresight is worth at least GATE['stall_gain_frac'] of r11c's rebuffer margin to RobustMPC AND
    (c) the price of the no-information hazard in typical windows is below the foresight gain it buys."""
    f1, f2, f3 = OUT / "info.json", OUT / "ceiling.json", OUT / "caution.json"
    if not (f1.exists() and f2.exists() and f3.exists()):
        return False, "run --run info, ceiling and caution first"
    info, ceil, caut = (json.loads(f.read_text()) for f in (f1, f2, f3))
    r = info["H"]["8"]
    d, ci = r["d_auc_R_over_A_mlp"]["point"], r["d_auc_R_over_A_mlp"]["ci95"]
    a = d >= GATE["d_auc_min"] and ci[0] > 0
    margin = 0.0412 - 0.0257                                # RobustMPC mean rebuffer_s minus r11c seed-0 (p10_runs/comps_f0.5, p11_runs/t15_rp9)
    avoid_per_window = ceil["avoidable_s"] / 3000.0
    b = avoid_per_window >= GATE["stall_gain_frac"] * margin
    gain_qoe = 16.0 / 49.0 * avoid_per_window            # the metric's own price of the avoidable stall seconds
    cost_qoe = caut["base"]["qoe_lin"] - caut["const0.01"]["qoe_lin"]
    c = gain_qoe > cost_qoe
    why = (f"(a) dAUC(RTT) at 8 s {d:+.4f} CI {np.round(ci, 4).tolist()} -> {'ok' if a else 'FAIL'}; "
           f"(b) avoidable stall {avoid_per_window:.4f} s/window vs {GATE['stall_gain_frac']:.0%} of the {margin:.4f} s margin -> {'ok' if b else 'FAIL'}; "
           f"(c) linear-QoE value of ALL avoidable stalls {gain_qoe:.4f} per window vs the price of a no-information hazard "
           f"{cost_qoe:+.4f} -> {'ok' if c else 'FAIL'}")
    return (a and b and c), why


def bank_path() -> Path:
    return OUT / "bank_train6.npz"


def stage_bank(n: int, workers: int) -> Path:
    """Hazard-head training rows from train6 positions 0..n-1 (< 8000: TRAIN-select is never trained on)."""
    p = bank_path()
    if p.exists():
        print(f"[bank] cached {p}")
        return p
    if n > 8000:
        raise SystemExit("train6 positions >= 8000 are TRAIN-select: never in a bank")
    from concurrent.futures import ProcessPoolExecutor
    pos = list(range(n))
    parts = [(pos[i::workers * 8], "train6", 0) for i in range(workers * 8)]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(O._bank_part, parts))
    bank = {k: np.concatenate([r[k] for r in res]) for k in res[0]}
    p.parent.mkdir(parents=True, exist_ok=True)
    np.savez(p, **bank)
    print(f"[bank] {len(bank['x'])} rows from {n} windows, collapse events per horizon {bank['y'].sum(0).tolist()}")
    return p


def stage_fit() -> dict[str, Any]:
    """Fit the hazard head (and the features6-only ablation); held-out AUC by group (position % 5 == 0)."""
    z = np.load(bank_path())
    x, y, g = z["x"].astype(np.float64), z["y"], z["group"]
    hi = O.HORIZONS.index(HP["horizon_s"])
    val = (g % 5) == 0
    res: dict[str, Any] = {}
    for nm, cols in (("with_rtt", slice(None)), ("features6ctx_only", slice(0, x.shape[1] - O.N_RTT_FEATS))):
        m = O.fit_logistic(x[~val][:, cols], y[~val, hi])
        p = O.predict_logistic(m, x[val][:, cols])
        res[nm] = {"auc": O.auc(p, y[val, hi]), "recall2": O.recall_at_flag(p, y[val, hi], 0.02), "events": int(y[val, hi].sum())}
        print(f"[fit] {nm}: held-out AUC {res[nm]['auc']:.4f} recall@2% {res[nm]['recall2']:.3f} ({res[nm]['events']} events)")
    head = O.fit_head({"x": x, "y": y})
    head.save(OUT / "head_h8.npz")
    res["p_ref"] = float(y[:, hi].mean())
    (OUT / "fit.json").write_text(json.dumps(res, indent=1))
    return res


def p_ref_value() -> float:
    f = OUT / "fit.json"
    return json.loads(f.read_text())["p_ref"] if f.exists() else 0.01


def stage_grid(workers: int) -> dict[str, Any]:
    """Pre-stated grid (rho, gamma) on trainsel windows 0..299, seed 0, arms plan / trig; the choice rule is fixed here:
    the setting with the lowest mean rebuffer_s among those whose mean linear QoE is >= base - 0.01; none -> rejected."""
    head = str(OUT / "head_h8.npz")
    pos = list(range(300))
    best, rows = None, []
    base = play("grid_base", "trainsel", pos, ["base"], 0, workers)["base"]
    qb = float(np.mean([base[i]["m"]["qoe_lin"] for i in pos]))
    rb = float(np.mean([base[i]["m"]["rebuffer_s"] for i in pos]))
    for g in GRID:
        hp = {**HP, **g}
        tag = f"grid_rho{g['rho']}_g{g['gamma']}"
        d = play(tag, "trainsel", pos, ["plan", "trig", "both"], 0, workers, head, p_ref_value(), hp)
        for a in ("plan", "trig", "both"):
            q = float(np.mean([d[a][i]["m"]["qoe_lin"] for i in pos]))
            r = float(np.mean([d[a][i]["m"]["rebuffer_s"] for i in pos]))
            rows.append({"hp": g, "arm": a, "qoe": q, "rebuffer_s": r})
            print(f"[grid] {tag} {a}: qoe {q:.4f} ({q - qb:+.4f}) rebuffer {r:.4f} ({r - rb:+.4f})")
            if q >= qb + GATE["min_qoe_gain"] and (best is None or r < best["rebuffer_s"]):
                best = rows[-1]
    res = {"base": {"qoe": qb, "rebuffer_s": rb}, "rows": rows, "chosen": best}
    (OUT / "grid.json").write_text(json.dumps(res, indent=1))
    print("[grid] chosen:", best if best else "NONE (candidate rejected on trainsel)")
    return res


def stage_sim(workers: int, seeds: list[int], splits: list[str]) -> None:
    ch = json.loads((OUT / "grid.json").read_text())["chosen"]
    if ch is None:
        raise SystemExit("the grid found no setting inside the QoE tolerance: candidate rejected, nothing to play")
    hp = {**HP, **ch["hp"]}
    for sp in splits:
        for s in seeds:
            play("sim", sp, list(range(N_SPLIT[sp])), ["base", "plan", "trig", "both"], s, workers, str(OUT / "head_h8.npz"),
                 p_ref_value(), hp)
            print(f"[sim {sp}] seed {s} done", flush=True)


def stage_score() -> None:
    """Screen: seed-0 paired differences (arm - base) on rp9 and trainsel; the full claim13 acceptance (five seeds + the
    pool, 'no primary test lost, weakest margins improved') is phase B and needs the pool rows (README in the .md)."""
    for sp in ("trainsel", "rp9"):
        pos = list(range(N_SPLIT[sp]))
        try:
            done = play("sim", sp, pos, ["base", "plan", "trig", "both"], 0, 1)
        except Exception as e:  # noqa: BLE001
            print(f"[score {sp}] not available: {e}")
            continue
        print(f"[score {sp}] seed 0, {len(pos)} windows")
        table(done, pos, ["base", "plan", "trig", "both"])


# ==================================================================================================================== dry / full
def estimate() -> dict[str, float]:
    per = 1.7                                             # s per window per ML arm (measured: 20 windows x 5 arms, E2 / E3)
    out = {}
    out["E1 info (no simulator)"] = 360.0
    out["E2 ceiling + E3 caution (40 windows x ~4.5 arms)"] = 40 * 4.5 * per
    out["E4 bank (1500 train6 windows x 3 cheap behaviours)"] = 1500 * 3 * 0.35
    out["E4 grid (9 settings x 3 arms x 300 windows + base)"] = (9 * 3 + 1) * 300 * per
    out["E4 sim phase A (seed 0, 4 arms, rp9 3000 + trainsel 1000)"] = 4 * 4000 * per
    out["E4 sim phase B (seeds 1-4 + pool, only if phase A passes)"] = 4 * 4 * 4000 * per + 6 * 4000 * 0.35
    return out


def cmd_full() -> None:
    est = estimate()
    print("== FULL plan (CPU seconds; wall at W workers = CPU / W) ==")
    for k, v in est.items():
        print(f"  {k:62s}{v / 3600:7.2f} CPU-h")
    cpu = sum(v for k, v in est.items() if "phase B" not in k)
    print(f"  total through phase A: {cpu / 3600:.1f} CPU-h = {cpu / 3600 / 4:.1f} h wall at 4 workers; with phase B {sum(est.values()) / 3600:.1f} CPU-h")
    py = f"cd {MAIN}/abr_v2 && nohup setsid nice -n 19 python3 -I {HERE}/exp_outage_forecast.py"
    ok, why = gate_status()
    flag = "" if ok else " --ignore-gate"
    print(f"E1-E3 gate {'PASSED' if ok else 'FAILED (the E4 stages refuse to run without --ignore-gate)'}: {why}")
    print("Detached launch (resumable; re-run the same line after any interruption):")
    print(f"  {py} --run all --workers 4{flag} > {OUT}/full.log 2>&1 &")
    print("Phase B (only if phase A's score says go):")
    print(f"  {py} --run sim --seeds 1,2,3,4 --workers 4{flag} >> {OUT}/full.log 2>&1 &")
    print("Do NOT launch while the live RP13 coordinator needs the machine; E4 saturates the cores.")


def cmd_dry(workers: int) -> None:
    """At most 5 development windows through every stage; trace study on those 5 + 5 windows (smoke), toy bank from 3
    train6 windows (stub), the five stalliest RP9-week windows through all arms."""
    t0 = time.time()
    DRY = OUT / "dry"
    print("== DRY RUN: <= 5 development windows per stage ==")
    # 1. trace-level study, smoke
    tr, te = O.load_traces("train6", 5), O.load_traces("rp9", 5)
    a, b = O.trace_rows(tr), O.trace_rows(te)
    xa, xb = np.concatenate([a["A"], a["R"]], 1), np.concatenate([b["A"], b["R"]], 1)
    m = O.fit_logistic(xa, a["y"][:, 1])
    pb = O.predict_logistic(m, xb)
    print(f"[dry 1/5] trace study (REAL code, 5+5 windows so numbers are noise): {len(a['y'])} train rows ({int(a['y'][:, 1].sum())} "
          f"events at 8 s), {len(b['y'])} test rows; logistic p mean {pb.mean():.4f} (base rate {b['y'][:, 1].mean():.4f})")
    # 2. toy bank + head (stub: 3 windows)
    t1 = time.time()
    bank = O._bank_part(([0, 1, 2], "train6", 0))
    head = O.fit_head(bank, 8, l2=1e-1)
    O.Head.save(head, DRY / "toy_head_h8.npz")
    hl = O.Head.load(DRY / "toy_head_h8.npz")
    print(f"[dry 2/5] hazard bank from 3 train6 windows x {len(O.BEHAVIOURS)} behaviours: {len(bank['x'])} rows, input dim "
          f"{bank['x'].shape[1]} (= features6ctx {bank['x'].shape[1] - O.N_RTT_FEATS} + {O.N_RTT_FEATS} RTT precursors), "
          f"{int(bank['y'][:, 1].sum())} collapse events at 8 s ({time.time() - t1:.0f} s); TOY head p mean "
          f"{np.mean([hl.prob(x) for x in bank['x'][:200]]):.4f} (a STUB: it only proves the code path)")
    # 3. wiring: the head's planner twin keeps r11c's networks
    import specs13
    p0 = specs13.build(r11c_spec(0))
    p1 = make_arm("plan", 0, hl, 0.01)
    print(f"[dry 3/5] attach_planner: {type(p0).__name__} -> {type(p1).__name__}; fetch_rule kept: {p1.fetch_rule is not None}; "
          f"trigger entry rule built: {callable(make_arm('trig', 0, hl, 0.01).fetch_rule)}; "
          f"multiplier at p_out 0.001/0.01/0.05: {[round(O.hazard_multiplier(p, 0.01, HP['gamma'], HP['lo'], HP['hi']), 3) for p in (0.001, 0.01, 0.05)]}")
    # 4. simulator v5, the five stalliest windows, every arm
    pos = STALLIEST[:5]
    arms = ["base", "plan", "trig", "both", "orc_abandon", "orc_request", "floor"]
    t2 = time.time()
    # the toy head file is used for plan / trig / both
    done = play("dry", "rp9", pos, arms, 0, 1, str(DRY / "toy_head_h8.npz"), 0.01, HP)
    print(f"[dry 4/5] simulator v5 (physics penalised, r13.play_one), r11c seed 0 on RP9-week windows {pos}, {len(arms)} arms "
          f"({time.time() - t2:.0f} s):")
    table(done, pos, arms)
    # 5. parity with RP11's committed rows
    ref = {}
    for x in (MAIN / "pipeline/p11_runs/t15_rp9/rp9.jsonl").read_text().splitlines():
        e = json.loads(x)
        if e["i"] in pos:
            ref[e["i"]] = e["row"]["m"]["ml_s0"]["rebuffer_s"]
    d = max(abs(done["base"][i]["m"]["rebuffer_s"] - ref[i]) for i in pos)
    print(f"[dry 5/5] parity: our 'base' arm vs RP11's committed r11c seed-0 rows (p11_runs/t15_rp9), max |rebuffer_s diff| {d:.2e}")
    print(f"[dry] the gate for the FULL stage (not evaluated on 5 windows): {gate_status()[1]}")
    print(f"== dry run finished in {time.time() - t0:.0f} s ==")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry", action="store_true", help="at most 5 development windows through every stage")
    g.add_argument("--full", action="store_true", help="print the estimated runtime and the detached command")
    g.add_argument("--run", choices=["info", "ceiling", "caution", "bank", "fit", "grid", "sim", "score", "all"])
    ap.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS", "2")))
    ap.add_argument("--seeds", default="0")
    ap.add_argument("--bank-windows", type=int, default=1500)
    ap.add_argument("--ignore-gate", action="store_true")
    a = ap.parse_args()
    if a.dry:
        cmd_dry(a.workers)
        return
    if a.full:
        cmd_full()
        return
    if a.run in ("info", "all"):
        stage_info()
    if a.run in ("ceiling", "all"):
        stage_ceiling(a.workers)
    if a.run in ("caution", "all"):
        stage_caution(a.workers)
    if a.run in ("bank", "fit", "grid", "sim", "score", "all"):
        ok, why = gate_status()
        print(f"[gate] E1-E3 gate {'PASSED' if ok else 'FAILED'}: {why}")
        if not ok and not a.ignore_gate:
            raise SystemExit("the pre-stated gate failed: the outage forecast is not worth the E4 hours "
                             "(pass --ignore-gate to document the loss)")
    if a.run in ("bank", "all"):
        stage_bank(a.bank_windows, a.workers)
    if a.run in ("fit", "all"):
        stage_fit()
    if a.run in ("grid", "all"):
        stage_grid(a.workers)
    if a.run in ("sim", "all"):
        stage_sim(a.workers, [int(s) for s in a.seeds.split(",")], ["trainsel", "rp9"])
    if a.run in ("score", "all"):
        stage_score()


if __name__ == "__main__":
    main()
