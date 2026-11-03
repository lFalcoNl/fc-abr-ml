#!/usr/bin/env python3
"""R14 fix candidate: an SSIM term in the planner's objective, bounded so linear QoE stays above TTP-MPC's
(fix_ssim_bounded.md). Resumable, detached-friendly experiment on development data.

    cd abr_v2 && python ../pipeline/r14/exp_ssim_bounded.py --dry
    python ../pipeline/r14/exp_ssim_bounded.py --full         # prints the runtime + the detached command
    python ../pipeline/r14/exp_ssim_bounded.py --pilot        # <= 20 hard windows, indicative only

Stages (each resumable by (arm, window); rows -> results_ssim_bounded/<split>/<arm>.jsonl):
  baseline  r11c's lead over TTP-MPC and the pool on RP9's week from rows already in the repository (no replay):
            the linear-QoE budget the SSIM term may spend
  parity    delta = 0 reproduces r11c exactly; delta = inf reproduces rcabr13 (guards the plumbing)
  sweep     SELECTION split (trainsel): r11c, unbounded SSIM terms (level / variation / both) and bounded ones
            (ssimb_core.RCABR14S) x seeds 0,1, plus the pool and TTP-MPC, physics v5 + rule A1 (r13.play_one)
  frontier  per arm: linear QoE, SSIM-QoE, mean SSIM, variation, P.1203, stalls; paired clustered differences to
            r11c and to TTP-MPC; Pareto flags; the comparators as reference points
  select    the pre-stated rule (below) -> selection.json
  confirm   EVALUATION split (rp9, never used to select): r11c and the selected arms x 5 seeds, pool + TTP-MPC
  score     claim13's simulator target (mean + per seed) for each, the acceptance rule, verdict.json

Selection rule (fixed here, before any result): an arm is FEASIBLE on the selection split iff
  F1 linear QoE: paired mean(arm - r11c) >= -budget, budget = 0.5 x (r11c - TTP-MPC lead), and the 90% two-sided
     (= 95% one-sided) clustered lower bound of (arm - TTP-MPC) is > 0 (on a subset too small for r11c's own bound to
     be > 0, the bound must stay above r11c's own minus the budget)
  F2 stalls: for rebuffer_s, stalled, stall_count the one-sided 95% upper bound of mean(arm - r11c) is at most 25% of
     r11c's gap to the nearest pool comparator on that metric (at most 0 if the gap is not positive)
  F3 P.1203: mean(arm) - mean(r11c) >= -0.01
The selected arms maximise mean SSIM (dB) gain over r11c (the weakest non-inferiority margin: vs BBA) among the
feasible ones, provided its lower bound is > 0; otherwise nothing is selected and r11c stays.
Acceptance on the evaluation split (section 4 of the audit brief) is implemented in ``accept``.

--dry : at most 5 development windows per stage (selection split + evaluation split), a reduced grid, writes under
        results_ssim_bounded/dry/, measures the timings --full uses. --pilot: same with <= 20 windows.
--full: prints the estimated runtime and the exact detached command; add --go to actually run.
Development data only (ssimb_core.CACHES); the main checkout is only imported from.
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True
logging.disable(logging.WARNING)                      # the P.1203 "O21 has no scores" warning is printed per session

HERE = Path(__file__).resolve().parent
MAIN = Path(os.environ.get("SSIMB_REPO") or os.environ.get("FCABR_REPO") or next(
    (q for q in HERE.parents if (q / "pipeline" / "lock_r13.py").is_file()), HERE.parent.parent))        # read-only: code, models, windows, old rows
PIPE = MAIN / "pipeline"
for p in (str(MAIN / "abr_v2" / "src"), str(PIPE), str(HERE)):
    if p in sys.path:
        sys.path.remove(p)
    sys.path.insert(0, p)

import numpy as np  # noqa: E402

RES = HERE / "results_ssim_bounded"
SEL_SPLIT, EVAL_SPLIT = "trainsel", "rp9"
SEL_SEEDS = (0, 1)
POOL = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")
COMPS = (*POOL, "ttp_mpc")
FILL = 0.5
# (label, ssim_w, ssim_var_w, delta)  delta None = unbounded (rcabr13); units of delta: planner value (Mb/s-segments)
GRID: list[tuple[str, float, float, float | None]] = [
    ("u_s1", 1, 0, None), ("u_s2", 2, 0, None), ("u_s4", 4, 0, None), ("u_s8", 8, 0, None), ("u_s16", 16, 0, None),  # level
    ("u_v1", 0, 1, None), ("u_v2", 0, 2, None), ("u_v4", 0, 4, None),   # variation only (the 20-window pilot: 4 wrecks QoE)
    ("u_b2", 2, 2, None), ("u_b4", 4, 4, None), ("u_b8", 8, 8, None), ("u_b12", 12, 12, None),      # R13-ssimobj's line
    ("b_b12_d0.5", 12, 12, 0.5), ("b_b12_d1", 12, 12, 1.0), ("b_b12_d2", 12, 12, 2.0),              # bounded, both terms
    ("b_s8_d0.5", 8, 0, 0.5), ("b_s8_d1", 8, 0, 1.0), ("b_s8_d2", 8, 0, 2.0), ("b_s8_d4", 8, 0, 4.0),   # bounded, level
    ("b_s16_d1", 16, 0, 1.0), ("b_s16_d2", 16, 0, 2.0), ("b_s16_d4", 16, 0, 4.0),
]
DRY_GRID = ("u_s4", "u_b4", "u_b12", "b_b12_d1", "b_s8_d2")
KEY = ("qoe_lin", "ssim_qoe", "ssim_db", "ssim_var_db", "p1203", "bitrate_mbps", "rebuffer_s", "stall_count",
       "longest_stall_s", "stalled", "startup_s", "abandons")
STALL = ("rebuffer_s", "stalled", "stall_count")
_S: dict[str, Any] = {}


def say(*a: Any) -> None:
    print(*a, flush=True)


# ------------------------------------------------------------------------------------------------ arms
def grid_table(labels: list[str] | None = None) -> dict[str, tuple[float, float, float | None]]:
    return {g[0]: (g[1], g[2], g[3]) for g in GRID if labels is None or g[0] in labels}


def arm_specs(grid: list[str], seeds: list[int], comps: bool) -> dict[str, dict[str, Any]]:
    """label -> spec. ML arms ``<grid label>_s<k>`` (r11c's seed k + ssimb) and ``ctrl_s<k>``; comparators by name."""
    import cand13
    import specs8
    import specs13
    base = cand13.specs("r11c")
    out: dict[str, dict[str, Any]] = {}
    gt = grid_table()
    for k in seeds:
        out[f"ctrl_s{k}"] = dict(base[f"ml_s{k}"])
        for g in grid:
            ws, wv, de = gt[g]
            out[f"{g}_s{k}"] = {**base[f"ml_s{k}"], "ssimb": {"w_s": ws, "w_v": wv, "delta": de}}
    if comps:
        pool = specs13.pool()
        for c in COMPS:
            out[c] = pool[c] if c in pool else specs8.comparators()[c]
    return out


def build_arm(spec: dict[str, Any]) -> Any:
    import specs13
    import ssimb_core
    return ssimb_core.build(spec) if spec.get("kind", "").startswith("ml") else specs13.build(spec)


def _init(split: str, positions: list[int], specs: dict[str, dict[str, Any]]) -> None:
    import torch
    torch.set_num_threads(1)
    logging.disable(logging.WARNING)
    import specs13
    import ssimb_core
    _S.update(wins=ssimb_core.fast_windows(split, positions), pols={k: build_arm(v) for k, v in specs.items()},
              tcp=specs13.tcp_stats())


def _one(task: tuple[int, list[str]]) -> dict[str, Any]:
    import r13
    j, labels = task
    w, out, secs = _S["wins"][j], {}, {}
    for k in labels:
        t0 = time.perf_counter()
        m = r13.play_one(_S["pols"][k], w, _S["tcp"], FILL)
        if hasattr(_S["pols"][k], "diag") and _S["pols"][k]._lin is not None:
            m = {**m, **{f"diag_{a}": b for a, b in _S["pols"][k].diag().items()}}
        out[k], secs[k] = m, time.perf_counter() - t0
    return {"j": j, "name": w.name, "m": out, "secs": secs}


def done_set(path: Path) -> set[int]:
    if not path.exists():
        return set()
    return {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()}


def play(split: str, pos: list[int], specs: dict[str, dict[str, Any]], out: Path, workers: int) -> None:
    """Play every arm of ``specs`` on windows ``pos`` of ``split``; rows appended per arm, resumable by window."""
    d = out / split
    d.mkdir(parents=True, exist_ok=True)
    done = {k: done_set(d / f"{k}.jsonl") for k in specs}
    tasks = [(j, [k for k in specs if i not in done[k]]) for j, i in enumerate(pos)]
    tasks = [t for t in tasks if t[1]]
    if not tasks:
        say(f"[play {split}] every arm complete on {len(pos)} windows")
        return
    need = sorted({k for _, ks in tasks for k in ks})
    fhs = {k: (d / f"{k}.jsonl").open("a") for k in need}
    tfh = (d / "timing.jsonl").open("a")
    t_start = time.time()
    say(f"[play {split}] {len(tasks)} windows to go, {len(need)} arms, {workers} workers")
    try:
        with ProcessPoolExecutor(workers, initializer=_init,
                                 initargs=(split, pos, {k: specs[k] for k in need})) as ex:
            for n, r in enumerate(ex.map(_one, tasks, chunksize=1), 1):
                i = pos[r["j"]]
                for k, m in r["m"].items():
                    fhs[k].write(json.dumps({"i": i, "name": r["name"], "m": m}) + "\n")
                    fhs[k].flush()
                tfh.write(json.dumps({"i": i, "secs": r["secs"]}) + "\n")
                tfh.flush()
                if n % max(1, len(tasks) // 20) == 0 or n == len(tasks):
                    el = time.time() - t_start
                    say(f"[play {split}] {n}/{len(tasks)} windows, {el:.0f} s, eta {el / n * (len(tasks) - n):.0f} s")
    finally:
        for fh in fhs.values():
            fh.close()
        tfh.close()


def rows_of(split: str, labels: list[str], pos: list[int], out: Path) -> list[dict[str, Any]]:
    """[{"name", "m": {label: metrics}}] over ``pos`` (every label must have every window)."""
    got: dict[str, dict[int, dict[str, Any]]] = {}
    for k in labels:
        p = out / split / f"{k}.jsonl"
        got[k] = {e["i"]: e for e in (json.loads(x) for x in p.read_text().splitlines() if x.strip())} if p.exists() else {}
        miss = [i for i in pos if i not in got[k]]
        if miss:
            raise SystemExit(f"{split} {k}: {len(miss)} of {len(pos)} windows missing (run the sweep/confirm stage)")
    return [{"name": got[labels[0]][i]["name"], "m": {k: got[k][i]["m"] for k in labels}} for i in pos]


def positions(split: str, n: int, stratified: bool) -> list[int]:
    """All first-n windows, or (dry/pilot) n windows spread over the hardest 40% by mean capacity (windows with
    spare capacity all play the top rung under every arm, so they cannot show a difference)."""
    import ssimb_core
    total = ssimb_core.N_WINDOWS[split]
    if not stratified:
        return list(range(min(n, total)))
    order = np.argsort(ssimb_core.capacity(split))
    qs = np.linspace(0.03, 0.40, n)
    return sorted({int(order[int(q * (total - 1))]) for q in qs})


# ------------------------------------------------------------------------------------------------ statistics
def paired(a: np.ndarray, b: np.ndarray, names: list[str], alpha: float = 0.10, seed: int = 14) -> dict[str, float]:
    """mean(a - b) with the recording-clustered bootstrap CI (alpha two-sided: 0.10 -> lower bound = one-sided 95%)."""
    from common import clustered_bootstrap, recording_of
    t = clustered_bootstrap(a - b, [recording_of(n) for n in names], 0.0, alpha, seed)
    se = (t.ci_high - t.ci_low) / (2 * 1.645) if alpha == 0.10 else (t.ci_high - t.ci_low) / (2 * 1.96)
    return {"diff": float(t.mean_diff), "lo": float(t.ci_low), "hi": float(t.ci_high), "se": float(se)}


def col(rows: list[dict[str, Any]], labels: list[str], m: str) -> np.ndarray:
    return np.mean([[r["m"][k][m] for r in rows] for k in labels], axis=0)


# ------------------------------------------------------------------------------------------------ stages
def stage_baseline(out: Path) -> dict[str, Any]:
    """r11c's lead over TTP-MPC etc. on RP9's week from rows already in the repository (3000 windows, v5, fill 0.5)."""
    ml = [json.loads(x)["row"] for x in (PIPE / "p11_runs" / "t15_rp9" / "rp9.jsonl").read_text().splitlines()]
    cp = [json.loads(x)["row"] for x in (PIPE / "p10_runs" / "comps_f0.5" / "rp9_0_3000.jsonl").read_text().splitlines()]
    if [r["name"] for r in ml] != [r["name"] for r in cp]:
        raise SystemExit("baseline rows are not aligned")
    names = [r["name"] for r in ml]
    res: dict[str, Any] = {"n": len(ml), "source": "p11_runs/t15_rp9/rp9.jsonl + p10_runs/comps_f0.5/rp9_0_3000.jsonl"}
    a = {m: np.mean([[r["m"][f"ml_s{k}"][m] for k in range(5)] for r in ml], axis=1) for m in ("qoe_lin", "p1203", "rebuffer_s")}
    say(f"[baseline] RP9's week, physics v5 fill 0.5, {len(ml)} windows, ML = r11c 5-seed mean "
        f"(QoE {a['qoe_lin'].mean():.4f})")
    for c in ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer"):
        b = {m: np.array([r["m"][c][m] for r in cp]) for m in ("qoe_lin", "p1203", "rebuffer_s")}
        q = paired(a["qoe_lin"], b["qoe_lin"], names)
        res[c] = {"qoe_comp": float(b["qoe_lin"].mean()), "qoe_lead": q, "p1203_lead": paired(a["p1203"], b["p1203"], names),
                  "rebuffer_lead": paired(b["rebuffer_s"], a["rebuffer_s"], names)}
        say(f"  vs {c:16s} QoE lead {q['diff']:+.4f} [{q['lo']:+.4f}, {q['hi']:+.4f}] (90% CI)   "
            f"rebuffer lead {res[c]['rebuffer_lead']['diff']:+.4f} s   P.1203 lead {res[c]['p1203_lead']['diff']:+.4f}")
    lead = res["ttp_mpc"]["qoe_lead"]["diff"]
    res["budget_rule"] = "SSIM term may spend at most half of r11c's QoE lead over TTP-MPC"
    res["budget_qoe"] = 0.5 * lead
    say(f"[baseline] linear-QoE budget for the SSIM term = 0.5 x {lead:.4f} = {0.5 * lead:.4f}")
    (out / "baseline.json").write_text(json.dumps(res, indent=1))
    return res


def stage_parity(out: Path, pos: list[int], workers: int) -> dict[str, Any]:
    """delta = 0 == r11c; delta = inf == the repository's rcabr13 (specs13.build with ssim_w) on the same windows."""
    import cand13
    import specs13
    base = cand13.specs("r11c")["ml_s0"]
    specs = {"ctrl": dict(base),
             "d0": {**base, "ssimb": {"w_s": 12, "w_v": 12, "delta": 0.0}},
             "dinf": {**base, "ssimb": {"w_s": 4, "w_v": 4, "delta": None}},
             "r13": {**base, "ssim_w": 4, "ssim_var_w": 4}}                 # specs13.build -> rcabr13.upgrade
    split = SEL_SPLIT
    res: dict[str, Any] = {"windows": len(pos)}
    d = out / "parity"
    _init(split, pos, {})                                                    # main process: windows + tcp only
    import r13
    pols = {k: (specs13.build(v) if k == "r13" else build_arm(v)) for k, v in specs.items()}
    rows = {k: [] for k in specs}
    for j in range(len(pos)):
        for k, p in pols.items():
            rows[k].append(r13.play_one(p, _S["wins"][j], _S["tcp"], FILL))
    for name, ref in (("d0", "ctrl"), ("dinf", "r13")):
        dmax = max(abs(a[m] - b[m]) for a, b in zip(rows[name], rows[ref], strict=True) for m in KEY)
        res[f"{name}_vs_{ref}_max_abs_diff"] = float(dmax)
        say(f"[parity] {name} vs {ref}: max |diff| over {len(KEY)} metrics x {len(pos)} windows = {dmax:.2e}  "
            f"{'OK' if dmax < 1e-9 else 'MISMATCH'}")
    res["ok"] = all(v < 1e-9 for k, v in res.items() if k.endswith("max_abs_diff"))
    d.mkdir(exist_ok=True)
    (d / "parity.json").write_text(json.dumps(res, indent=1))
    if not res["ok"]:
        raise SystemExit("parity failed: the SSIM-bounded planner does not reduce to its limits")
    return res


def frontier(split: str, pos: list[int], grid: list[str], seeds: list[int], out: Path) -> dict[str, Any]:
    """Per arm: means, paired differences to r11c and to TTP-MPC, Pareto flags; comparators as reference points."""
    arms = ["ctrl", *grid]
    labs = {a: [f"{a}_s{k}" for k in seeds] for a in arms}
    allrows = rows_of(split, [x for v in labs.values() for x in v] + list(COMPS), pos, out)
    names = [r["name"] for r in allrows]
    res: dict[str, Any] = {"split": split, "n": len(pos), "seeds": seeds, "arms": {}, "comparators": {}}
    ttp = np.array([r["m"]["ttp_mpc"]["qoe_lin"] for r in allrows])
    for c in COMPS:
        res["comparators"][c] = {m: float(np.mean([r["m"][c][m] for r in allrows])) for m in KEY}
    gt = grid_table()
    for a in arms:
        mm = {m: float(col(allrows, labs[a], m).mean()) for m in KEY}
        e: dict[str, Any] = {"means": mm, "w_s": gt[a][0] if a in gt else 0, "w_v": gt[a][1] if a in gt else 0,
                             "delta": gt[a][2] if a in gt else 0}
        e["vs_ctrl"] = {m: paired(col(allrows, labs[a], m), col(allrows, labs["ctrl"], m), names)
                        for m in ("qoe_lin", "ssim_db", "ssim_qoe", "p1203", *STALL)} if a != "ctrl" else {}
        e["qoe_vs_ttp_mpc"] = paired(col(allrows, labs[a], "qoe_lin"), ttp, names)
        dg = [r["m"][k] for r in allrows for k in labs[a] if f"diag_decisions" in r["m"][k]]
        if dg:
            tot = sum(x["diag_decisions"] for x in dg)
            e["diag"] = {"decisions": tot, "ssim_changed_share": sum(x["diag_ssim_changed"] for x in dg) / max(tot, 1),
                         "bound_binds_share": sum(x["diag_bound_binds"] for x in dg) / max(tot, 1),
                         "mean_planned_linear_regret": sum(x["diag_gap_sum"] for x in dg) / max(tot, 1)}
        res["arms"][a] = e
    for ycol, flag in (("ssim_qoe", "pareto_ssim_qoe"), ("ssim_db", "pareto_ssim_db")):
        for a, e in res["arms"].items():
            e[flag] = not any(f["means"]["qoe_lin"] >= e["means"]["qoe_lin"] and f["means"][ycol] >= e["means"][ycol]
                              and (f["means"]["qoe_lin"] > e["means"]["qoe_lin"] or f["means"][ycol] > e["means"][ycol])
                              for b, f in res["arms"].items() if b != a)
    base_q = res["arms"]["ctrl"]["means"]["qoe_lin"]
    say(f"[frontier {split}] {len(pos)} windows, seeds {seeds}; linear QoE vs SSIM-QoE (Pareto: * = non-dominated in "
        f"(QoE, SSIM-QoE), + in (QoE, SSIM dB))")
    say(f"  {'arm':12s} {'ws':>3s} {'wv':>3s} {'delta':>5s} | {'QoE':>8s} {'dQoE':>8s} {'vsTTP lo':>9s} | {'SSIM-QoE':>8s} "
        f"{'SSIM dB':>8s} {'var dB':>7s} {'P.1203':>7s} {'rebuf s':>8s} {'stalled':>8s} | bind% chg%")
    for a, e in res["arms"].items():
        m = e["means"]
        dl = e["diag"] if "diag" in e else None
        say(f"  {a:12s} {e['w_s']:3.0f} {e['w_v']:3.0f} {str(e['delta']) if e['delta'] not in (None, 0) else ('inf' if e['delta'] is None else '-'):>5s} | "
            f"{m['qoe_lin']:8.4f} {m['qoe_lin'] - base_q:+8.4f} {e['qoe_vs_ttp_mpc']['lo']:+9.4f} | {m['ssim_qoe']:8.4f} "
            f"{m['ssim_db']:8.4f} {m['ssim_var_db']:7.4f} {m['p1203']:7.4f} {m['rebuffer_s']:8.4f} {m['stalled']:8.4f} | "
            + (f"{100 * dl['bound_binds_share']:5.1f} {100 * dl['ssim_changed_share']:4.1f}" if dl else "    -    -")
            + ("  *" if e["pareto_ssim_qoe"] else "") + ("+" if e["pareto_ssim_db"] else ""))
    for c, m in res["comparators"].items():
        say(f"  ref {c:16s} | {m['qoe_lin']:8.4f} {m['qoe_lin'] - base_q:+8.4f} {'':9s} | {m['ssim_qoe']:8.4f} {m['ssim_db']:8.4f} "
            f"{m['ssim_var_db']:7.4f} {m['p1203']:7.4f} {m['rebuffer_s']:8.4f} {m['stalled']:8.4f}")
    (out / f"frontier_{split}.json").write_text(json.dumps(res, indent=1, default=float))
    with (out / f"frontier_{split}.csv").open("w") as fh:
        fh.write("arm,w_s,w_v,delta," + ",".join(KEY) + ",dQoE_vs_ctrl,qoe_vs_ttp_lo,pareto_ssim_qoe,pareto_ssim_db\n")
        for a, e in res["arms"].items():
            fh.write(",".join([a, str(e["w_s"]), str(e["w_v"]), str(e["delta"])] + [f"{e['means'][m]:.5f}" for m in KEY]
                              + [f"{e['means']['qoe_lin'] - base_q:.5f}", f"{e['qoe_vs_ttp_mpc']['lo']:.5f}",
                                 str(e["pareto_ssim_qoe"]), str(e["pareto_ssim_db"])]) + "\n")
    return res


def select(fr: dict[str, Any], out: Path, top: int = 2) -> dict[str, Any]:
    """The pre-stated rule (module docstring)."""
    arms, comps = fr["arms"], fr["comparators"]
    c0 = arms["ctrl"]
    lead = c0["qoe_vs_ttp_mpc"]["diff"]
    budget = max(0.0, 0.5 * lead)
    gap = {s: min((comps[c][s] - c0["means"][s]) for c in POOL) for s in STALL}
    feasible, why = [], {}
    for a, e in arms.items():
        if a == "ctrl":
            continue
        v = e["vs_ctrl"]
        floor = 0.0 if c0["qoe_vs_ttp_mpc"]["lo"] > 0 else c0["qoe_vs_ttp_mpc"]["lo"] - budget    # tiny subsets: r11c itself fails
        f1 = v["qoe_lin"]["diff"] >= -budget and e["qoe_vs_ttp_mpc"]["lo"] > floor
        f2 = all(v[s]["hi"] <= (0.25 * gap[s] if gap[s] > 0 else 0.0) for s in STALL)
        f3 = v["p1203"]["diff"] >= -0.01
        gain = v["ssim_db"]
        why[a] = {"F1_qoe": bool(f1), "F2_stalls": bool(f2), "F3_p1203": bool(f3), "d_ssim_db": gain["diff"],
                  "d_ssim_db_lo": gain["lo"], "dQoE": v["qoe_lin"]["diff"], "vs_ttp_lo": e["qoe_vs_ttp_mpc"]["lo"]}
        if f1 and f2 and f3 and gain["lo"] > 0:
            feasible.append(a)
    feasible.sort(key=lambda a: -arms[a]["vs_ctrl"]["ssim_db"]["diff"])
    sel = feasible[:top]
    res = {"budget_qoe": budget, "ctrl_lead_vs_ttp_mpc": lead, "stall_gap_to_nearest_comparator": gap,
           "feasible": feasible, "selected": sel, "per_arm": why,
           "verdict": "select" if sel else "none feasible with a mean-SSIM gain whose lower bound is > 0: r11c stays"}
    say(f"[select] QoE budget {budget:.4f} (half of r11c's lead {lead:+.4f} over TTP-MPC); stall gaps to the nearest "
        f"pool comparator: " + ", ".join(f"{s} {g:+.4f}" for s, g in gap.items()))
    for a, w in why.items():
        say(f"  {a:12s} F1 {int(w['F1_qoe'])} F2 {int(w['F2_stalls'])} F3 {int(w['F3_p1203'])}  dQoE {w['dQoE']:+.4f}  "
            f"vsTTP lo {w['vs_ttp_lo']:+.4f}  dSSIM dB {w['d_ssim_db']:+.4f} (lo {w['d_ssim_db_lo']:+.4f})")
    say(f"[select] feasible {feasible}; selected {sel or 'NONE'} -> {res['verdict']}")
    (out / "selection.json").write_text(json.dumps(res, indent=1, default=float))
    return res


def target(rows: list[dict[str, Any]], arm: str, comps: tuple[str, ...]) -> dict[str, Any]:
    import claim13
    labs = [f"{arm}_s{k}" for k in range(5)]
    return claim13.sim_target(rows, labs, {c: c for c in comps}, claim13.SEED_DECIDE)


def zscore(t: dict[str, Any], unit: str, comp: str, m: str) -> float:
    v = t["units"][unit]["comparators"][comp]["tests"][m]
    se = max((v["ci"][1] - v["ci"][0]) / (2 * 1.96), 1e-9)
    return (v["diff"] + (v["margin"] if m in ("startup_s", "bitrate_mbps", "ssim_db") else 0.0)) / se


def accept(tc: dict[str, Any], ta: dict[str, Any], rows: list[dict[str, Any]], arm: str) -> dict[str, Any]:
    """Section 4's rule for arm ``arm`` against r11c on the evaluation split: (1) no test r11c passes is lost (mean
    unit and each seed); (2) QoE vs TTP-MPC still passes; (3) the weakest margins improve: the mean-SSIM non-inferiority
    margin vs BBA gains >= 0.5 se in z and none of r11c's five weakest mean-unit tests loses more than 0.5 se."""
    lost = [(u, c, m) for u in tc["units"] for c in tc["units"][u]["comparators"]
            for m, v in tc["units"][u]["comparators"][c]["tests"].items()
            if v["pass"] and not ta["units"][u]["comparators"][c]["tests"][m]["pass"]]
    gained = [(u, c, m) for u in tc["units"] for c in tc["units"][u]["comparators"]
              for m, v in tc["units"][u]["comparators"][c]["tests"].items()
              if not v["pass"] and ta["units"][u]["comparators"][c]["tests"][m]["pass"]]
    comps = list(tc["units"]["mean"]["comparators"])
    tests = [(c, m) for c in comps for m in tc["units"]["mean"]["comparators"][c]["tests"]]
    weakest = sorted(tests, key=lambda cm: zscore(tc, "mean", *cm))[:5]
    dz = {f"{c}:{m}": zscore(ta, "mean", c, m) - zscore(tc, "mean", c, m) for c, m in weakest}
    ssim_gain = zscore(ta, "mean", "bba", "ssim_db") - zscore(tc, "mean", "bba", "ssim_db")
    ttp = ta["units"]["mean"]["comparators"]["ttp_mpc"]["tests"]["qoe_lin"]
    res = {"arm": arm, "tests_lost": lost, "tests_gained": gained, "weakest5_ctrl": [f"{c}:{m}" for c, m in weakest],
           "dz_weakest5": dz, "dz_ssim_ni_vs_bba": ssim_gain, "qoe_vs_ttp_mpc": ttp,
           "A1_no_test_lost": not lost, "A2_ttp_mpc_qoe_passes": bool(ttp["pass"]),
           "A3_weakest_margins": bool(ssim_gain >= 0.5 and min(dz.values()) >= -0.5)}
    res["ACCEPT"] = res["A1_no_test_lost"] and res["A2_ttp_mpc_qoe_passes"] and res["A3_weakest_margins"]
    return res


def stage_confirm(out: Path, sel: list[str], pos: list[int], seeds: list[int], workers: int, dry: bool) -> None:
    grid = [g for g in sel]
    specs = arm_specs(grid, seeds, True)
    play(EVAL_SPLIT, pos, specs, out, workers)


def stage_score(out: Path, sel: list[str], pos: list[int]) -> dict[str, Any]:
    rows = rows_of(EVAL_SPLIT, [f"{a}_s{k}" for a in ["ctrl", *sel] for k in range(5)] + list(COMPS), pos, out)
    res: dict[str, Any] = {"split": EVAL_SPLIT, "n": len(pos), "arms": {}}
    tc = target(rows, "ctrl", COMPS)
    say(f"[score {EVAL_SPLIT}] r11c (ctrl) vs pool + TTP-MPC: {tc['passed']} of {tc['of']} tests")
    res["ctrl"] = {"passed": tc["passed"], "of": tc["of"]}
    names = [r["name"] for r in rows]
    for a in sel:
        ta = target(rows, a, COMPS)
        ac = accept(tc, ta, rows, a)
        ac["passed"], ac["of"] = ta["passed"], ta["of"]
        ac["means"] = {m: float(col(rows, [f"{a}_s{k}" for k in range(5)], m).mean()) for m in KEY}
        ac["vs_ctrl"] = {m: paired(col(rows, [f"{a}_s{k}" for k in range(5)], m), col(rows, [f"ctrl_s{k}" for k in range(5)], m), names)
                         for m in ("qoe_lin", "ssim_db", "ssim_qoe", "p1203", "rebuffer_s", "stalled")}
        res["arms"][a] = ac
        say(f"[score {EVAL_SPLIT}] {a}: {ta['passed']} of {ta['of']} tests; lost vs r11c: {ac['tests_lost'] or 'none'}; "
            f"dz(SSIM NI vs BBA) {ac['dz_ssim_ni_vs_bba']:+.2f}; QoE vs TTP-MPC {ac['qoe_vs_ttp_mpc']['diff']:+.4f} "
            f"p {ac['qoe_vs_ttp_mpc']['p']:.3f} -> {'ACCEPT' if ac['ACCEPT'] else 'REJECT'}")
    res["ACCEPTED"] = [a for a, v in res["arms"].items() if v["ACCEPT"]]
    (out / "verdict.json").write_text(json.dumps(res, indent=1, default=float))
    say(f"[verdict] accepted: {res['ACCEPTED'] or 'none; r11c stays the candidate'}")
    return res


# ------------------------------------------------------------------------------------------------ estimates
def timing(out: Path) -> dict[str, float]:
    """Mean seconds per window of an unbounded ML arm, a bounded ML arm, a comparator (all comparators together),
    from the timing files of the dry and pilot runs (default values if there are none)."""
    t = {"ml": [], "bounded": [], "comps": []}
    for p in [out.parent / d / sp / "timing.jsonl" for d in ("dry", "pilot20") for sp in (SEL_SPLIT, EVAL_SPLIT)]:
        if p.exists():
            for e in (json.loads(x) for x in p.read_text().splitlines() if x.strip()):
                s = e["secs"]
                t["ml"] += [v for k, v in s.items() if k.startswith(("ctrl", "u_"))]
                t["bounded"] += [v for k, v in s.items() if k.startswith("b_")]
                c = [v for k, v in s.items() if k in COMPS]
                if c:
                    t["comps"].append(sum(c))
    d = {"ml": 0.8, "bounded": 1.4, "comps": 1.2}                 # measured defaults (this machine, 2026-11-03)
    return {k: (float(np.mean(v)) if v else d[k]) for k, v in t.items()}


def estimate(workers: int, out: Path, n_sel: int, n_eval: int) -> tuple[float, float, str]:
    t = timing(out)
    n_b = sum(1 for g in GRID if g[3] is not None)
    sel_cpu = n_sel * (len(SEL_SEEDS) * ((1 + len(GRID) - n_b) * t["ml"] + n_b * t["bounded"]) + t["comps"])
    conf_cpu = n_eval * (5 * 2 * t["bounded"] + 5 * t["ml"] + t["comps"])               # ctrl + 2 selected (bounded worst case)
    cmd = (f"cd abr_v2 && nohup setsid python {HERE}/exp_ssim_bounded.py --full --go --workers {workers} "
           f"--n-sel {n_sel} --n-eval {n_eval} "
           f"> {RES}/full.log 2>&1 &")
    return sel_cpu / workers / 3600, conf_cpu / workers / 3600, cmd



# ------------------------------------------------------------------------------------------------ main
def run_pipeline(out: Path, n_sel: int, n_eval: int, stratified: bool, grid: list[str], workers: int,
                 sel_seeds: tuple[int, ...] = SEL_SEEDS) -> None:
    import ssimb_core
    out.mkdir(parents=True, exist_ok=True)
    stage_baseline(out)
    pos_s = positions(SEL_SPLIT, n_sel, stratified)
    pos_e = positions(EVAL_SPLIT, n_eval, stratified)
    say(f"[windows] selection {SEL_SPLIT}: {len(pos_s)} windows {pos_s[:6]}...; evaluation {EVAL_SPLIT}: {len(pos_e)}")
    a = ssimb_core.fast_windows(SEL_SPLIT, pos_s[:1])
    import puffer6
    b = puffer6.load("train6", [8000 + pos_s[0]])
    same = a[0].name == b[0].name and all(x.bandwidth_kbps == y.bandwidth_kbps and x.rtt_ms == y.rtt_ms
                                          for x, y in zip(a[0].samples, b[0].samples, strict=True))
    say(f"[loader] fast_windows == puffer6.load on window {pos_s[0]}: {same}")
    if not same:
        raise SystemExit("window loader mismatch")
    stage_parity(out, pos_s[:min(5, len(pos_s))] if n_sel <= 20 else pos_s[:20], workers)
    play(SEL_SPLIT, pos_s, arm_specs(grid, list(sel_seeds), True), out, workers)
    fr = frontier(SEL_SPLIT, pos_s, grid, list(sel_seeds), out)
    sel = select(fr, out)
    sel_arms = sel["selected"]
    if not sel_arms:
        if not stratified:                              # full run: nothing feasible -> r11c stays, nothing to confirm
            say("[confirm] no arm is feasible on the selection split: r11c stays the candidate; confirmation skipped")
            return
        sel_arms = [min(grid, key=lambda g: abs((grid_table()[g][2] or 99) - 1))]   # dry/pilot: exercise the path
        say(f"[confirm] nothing selected; the evaluation split is still exercised with {sel_arms} (smoke / negative control)")
    stage_confirm(out, sel_arms, pos_e, list(range(5)), workers, stratified)
    stage_score(out, sel_arms, pos_e)


def main() -> None:
    global SEL_SPLIT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry", action="store_true", help="<= 5 development windows, reduced grid (works now)")
    g.add_argument("--pilot", action="store_true", help="<= 20 hard development windows, full grid, seed 0 and 1")
    g.add_argument("--full", action="store_true", help="print the estimate and the detached command (--go runs it)")
    g.add_argument("--baseline", action="store_true", help="only the baseline stage (rows already in the repository)")
    g.add_argument("--emit-browser-windows", metavar="PATH", help="write the browser pilot's RP9-week window indices (JSON)")
    ap.add_argument("--go", action="store_true")
    ap.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    ap.add_argument("--n-sel", type=int, default=1000, help="selection windows for --full (trainsel has 1000)")
    ap.add_argument("--n-eval", type=int, default=3000, help="evaluation windows for --full (RP9's week has 3000)")
    ap.add_argument("--sel-split", default=SEL_SPLIT, help="selection split (trainsel; dev6 when its cache exists)")
    a = ap.parse_args()
    SEL_SPLIT = a.sel_split
    import ssimb_core
    if not ssimb_core.have_split(SEL_SPLIT) or not ssimb_core.have_split(EVAL_SPLIT):
        raise SystemExit(f"window cache missing for {SEL_SPLIT} or {EVAL_SPLIT} (dev6 needs puffer6.py build dev6)")
    RES.mkdir(exist_ok=True)
    if a.emit_browser_windows:
        # the 160 hardest RP9-week windows by mean capacity (where decisions differ) + every 75th window (a random-ish
        # stratum, as R13's pilots): ~200 windows, paired across slots in realplayer13/pilot13.py --windows <file>
        order = [int(i) for i in np.argsort(ssimb_core.capacity(EVAL_SPLIT))[:160]]
        idx = sorted(set(order) | set(range(0, 3000, 75)))
        Path(a.emit_browser_windows).write_text(json.dumps(idx))
        say(f"[browser] {len(idx)} RP9-week windows ({len(order)} hardest + step75) -> {a.emit_browser_windows}")
    elif a.baseline:
        stage_baseline(RES)
    elif a.dry:
        run_pipeline(RES / "dry", 5, 5, True, list(DRY_GRID), a.workers, (0,))
    elif a.pilot:
        run_pipeline(RES / "pilot20", 20, 20, True, [g[0] for g in GRID], a.workers)
    else:
        sel_h, conf_h, cmd = estimate(a.workers, RES / "full", a.n_sel, a.n_eval)
        say(f"[full] selection {SEL_SPLIT} {a.n_sel} windows x seeds {list(SEL_SEEDS)} x {len(GRID)} arms + pool: "
            f"~{sel_h:.1f} h on {a.workers} workers")
        say(f"[full] confirmation {EVAL_SPLIT} {a.n_eval} windows x 5 seeds x (r11c + 2 selected) + pool: ~{conf_h:.1f} h")
        say(f"[full] total ~{sel_h + conf_h:.1f} h; rows are resumable by (arm, window): re-run the same command to resume")
        say(f"[full] detached command:\n  {cmd}")
        if a.go:
            run_pipeline(RES / "full", a.n_sel, a.n_eval, False, [g[0] for g in GRID], a.workers)


if __name__ == "__main__":
    main()
