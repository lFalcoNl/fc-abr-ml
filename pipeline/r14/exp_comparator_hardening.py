#!/usr/bin/env python3
"""R14 fix candidate "comparator hardening" (fix_comparator_hardening.md): experiment.

    cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --dry      # <= 5 windows (works now)
    cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --pilot    # 20 windows, indicative only
    cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --full     # prints estimate + command
    cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --score full [--split rp9]

What it plays (simulator physics v5, fill 0.5, rule A1 for comparators and the ML's own learned11 rule for the ML and
for "comparator + ML trigger" arms; ``r13.play_one``: metrics4 + metrics13 SSIM + P.1203; Fugu on the simulator's
estimated TCP_INFO), all on the burned RP9 week (development data) and nothing else:

  FIT windows   rp9 positions [0, 500)     fit the per-size-bin bias tables of the bias-corrected Fugu arms
  EVAL windows  rp9 positions [500, 3000)  every arm below is scored here (2500 windows), so no arm is scored on the
                                            windows its correction was fitted on
  Arms (labels in the rows, one jsonl per label under results_comparator_hardening/<mode>/rp9/):
    full_ml_s0..4, planner_a1_s0..4          r11c, and its planner under the player's rule A1 (fairness-5 / planner-1)
    pool_fugu|bba|mpc|robustmpc|bola|pensieve_puffer   R13's pool, A1
    ttpmpc_a1                                  PREREG9's frozen TTP-MPC (fairness-4)
    fugu_rec                                   Fugu through ``FuguObjective`` (ssim): parity arm == pool_fugu
    fugu_own                                   Fugu with startup "own" instead of "lowest" (fairness-10)
    fugu_bc                                    Fugu, TTP time distribution stretched per size bin (fairness-3)
    fugulin, fugulin_mu32, fugulin_bc          Fugu-linear (mu 16 / 32) and its bias-corrected variant (fairness-4)
    mpc_h8, robustmpc_h8, bola_bt12            the stall-conservative frozen settings (fairness-1)
    bba_send, bola_send                        BBA / BOLA on the send-time buffer (fairness-6)
    pool_trig_<c>_s<k>, ttpmpc_trig_s<k>, fugulin_trig_s<k>, robustmpc_h8_trig_s<k>
                                               each comparator given r11c seed k's trigger (fairness-5)

Rows: ``{"i", "name", "m"}`` per window per label (the format of planner_ablation.py / r13.py), resumable by
(label, window); safe under nohup/setsid; a killed run resumes where it stopped. ``--score`` prints per-arm means, the
registered tests (claim13's logic: recording-clustered paired bootstrap, 10,000 resamples, one-sided 0.05) of the 5-seed
ML against every comparator, the trigger decomposition, the bias check and the acceptance rule. Nothing here is a
registered look: all development data, descriptive.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import planner_ablation as pa  # noqa: E402  (sets up the repository paths, REPO, with_trigger, Tracked13, contrast)
import comparator14 as ch  # noqa: E402

RESULTS = HERE / "results_comparator_hardening"
SPLIT = "rp9"
FIT_RANGE = (0, 500)
EVAL_RANGE = (500, 3000)
POOL = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")
SHOW = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "bitrate_mbps", "ssim_db", "ssim_qoe", "p1203", "abandons")
MODES = {"dry": dict(n_eval=5, n_fit=5, trig_seeds=1), "pilot": dict(n_eval=20, n_fit=40, trig_seeds=2),
         "full": dict(n_eval=EVAL_RANGE[1] - EVAL_RANGE[0], n_fit=FIT_RANGE[1] - FIT_RANGE[0], trig_seeds=5)}
SEC_PER_WINDOW_DEFAULT = 17.0        # CPU seconds per eval window, all arms, 5 trigger seeds (measured on this machine, see .md)
_S: dict[str, Any] = {}


# ----------------------------------------------------------------------------------------------- windows
def fast_windows(positions: list[int]) -> list[Any]:
    """RP9's windows as abr Trace objects, the arrays read once (``puffer6.load`` re-reads the compressed cache per
    element: 2 minutes for 2500 windows). Development data only; equality with ``r9.windows`` is checked in the dry run."""
    import numpy as np

    from abr.data.traces import Trace, TraceSample
    z = np.load(Path(pa.REPO) / "datasets" / "puffer" / "windows6_rp9.npz")
    names, cap, rtt = z["names"], z["cap"], z["rtt"]
    return [Trace(name=str(names[i]), seed=0,
                  samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                                            packet_loss=0.0, cross_traffic=0.0) for b, r in zip(cap[i], rtt[i])))
            for i in positions]


def spread(lo: int, hi: int, n: int) -> list[int]:
    n = min(n, hi - lo)
    step = (hi - lo) / n
    return [lo + int(step * j + step / 2) for j in range(n)]


def spread_hard(lo: int, hi: int, n: int, lo_q: float = 0.03, hi_q: float = 0.40) -> list[int]:
    """n windows of [lo, hi) spread over the capacity ranks lo_q..hi_q (hardest first): on the easy majority of RP9's
    week every competent controller plays the top rung and all arms coincide (the first dry run showed it), so the
    dry and pilot runs use the hard windows, where the arms differ. They are NOT representative (the full run is)."""
    import numpy as np
    z = np.load(Path(pa.REPO) / "datasets" / "puffer" / "windows6_rp9.npz")
    cap = np.asarray(z["cap"][lo:hi], dtype=np.float64).mean(axis=1)
    order = np.argsort(cap)
    ranks = np.linspace(lo_q * len(order), hi_q * len(order), n + 2)[1:-1].astype(int)
    return sorted(int(lo + order[r]) for r in ranks)


def quiet() -> None:
    """The ITU-T P.1203 implementation warns at every session that audio is assumed perfect (audit metrics-2); the
    warning is a disclosed assumption, not an error."""
    import logging
    try:
        import itu_p1203.p1203Pq  # noqa: F401  (its import resets the logger to INFO: import first, then raise the level)
    except ImportError:
        pass
    logging.getLogger("itu_p1203").setLevel(logging.ERROR)


# ----------------------------------------------------------------------------------------------- arms
def with_flag(spec: dict[str, Any], **kw: Any) -> dict[str, Any]:
    return {**spec, **kw}


def arm_specs(bias_dir: Path, trig_seeds: int) -> dict[str, dict[str, Any]]:
    import cand13
    import specs13
    import specs8
    seeds = cand13.specs("r11c")
    c8 = specs8.comparators()
    pool = specs13.pool()
    new = ch.comparator_specs(bias_dir)
    A: dict[str, dict[str, Any]] = {}
    for k in range(5):
        A[f"full_ml_s{k}"] = seeds[f"ml_s{k}"]
        A[f"planner_a1_s{k}"] = {a: b for a, b in seeds[f"ml_s{k}"].items() if a not in pa.ABANDON_KEYS}
    A["ttpmpc_a1"] = c8["ttp_mpc"]
    for c in POOL:
        A[f"pool_{c}"] = pool[c]
    A["fugu_rec"] = with_flag(ch.fugu_spec("ssim"), record=True)
    for lab, spec in new.items():
        A[lab] = with_flag(spec, record=True) if lab in ("fugu_bc", "fugulin", "fugulin_bc") else spec
    trig_base = {**{f"pool_trig_{c}": pool[c] for c in POOL}, "ttpmpc_trig": c8["ttp_mpc"], "fugulin_trig": new["fugulin"],
                 "robustmpc_h8_trig": new["robustmpc_h8"]}
    for prefix, comp in trig_base.items():
        for k in range(trig_seeds):
            A[f"{prefix}_s{k}"] = pa.with_trigger(comp, seeds[f"ml_s{k}"])
    return A


def needs_bias(specs: dict[str, dict[str, Any]]) -> bool:
    return any(s.get("bias") for s in specs.values())


# ----------------------------------------------------------------------------------------------- play
def _init(split: str, pos: list[int], specs: dict[str, Any]) -> None:
    import torch

    import specs13
    torch.set_num_threads(1)
    quiet()
    _S.update(wins=fast_windows(pos), pols={k: ch.build14(v) for k, v in specs.items()}, tcp=specs13.tcp_stats())


def fugu_of(pol: Any) -> Any:
    inner = getattr(pol, "inner", pol)
    return inner if isinstance(inner, ch.FuguObjective) else None


def _one(j: int) -> dict[str, Any]:
    import r13
    w = _S["wins"][j]
    m, secs, pairs = {}, {}, {}
    for k, p in _S["pols"].items():
        t0 = time.perf_counter()
        m[k] = r13.play_one(p, w, _S["tcp"])
        secs[k] = time.perf_counter() - t0
        f = fugu_of(p)
        if f is not None and f.record:
            pairs[k], f.pairs = [list(x) for x in f.pairs], []
    return {"j": j, "name": w.name, "m": m, "secs": secs, "pairs": pairs}


def done_windows(path: Path) -> set[int]:
    if not path.exists():
        return set()
    return {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()}


def play(d: Path, pos: list[int], specs: dict[str, Any], workers: int, tag: str) -> None:
    """Play every (label, window) of ``specs`` x ``pos`` not yet in <d>/<label>.jsonl (resumable)."""
    d.mkdir(parents=True, exist_ok=True)
    (d / "positions.json").write_text(json.dumps(pos))
    done = {k: done_windows(d / f"{k}.jsonl") for k in specs}
    for k, v in specs.items():
        (d / f"{k}.spec.json").write_text(json.dumps(v, indent=1))
    missing = {k: v for k, v in specs.items() if any(i not in done[k] for i in pos)}
    todo = [j for j, i in enumerate(pos) if any(i not in done[k] for k in missing)]
    sl = os.environ.get("R14_SLICE")   # "k/N": this process plays only every N-th pending window from k (parallel runners)
    if sl:
        k_, n_ = (int(x) for x in sl.split("/"))
        todo = todo[k_::n_]
        print(f"[{tag}] slice {sl}: {len(todo)} pending windows for this process", flush=True)
    if not todo:
        print(f"[{tag}] every arm complete on {len(pos)} windows", flush=True)
        return
    fhs = {k: (d / f"{k}.jsonl").open("a") for k in missing}
    tfh = (d / "timing.jsonl").open("a")
    pfh = (d / "pairs.jsonl").open("a")
    t_start = time.time()
    try:
        with ProcessPoolExecutor(workers, initializer=_init, initargs=(SPLIT, pos, missing)) as ex:
            for n_done, r in enumerate(ex.map(_one, todo, chunksize=1), 1):
                i = pos[r["j"]]
                for k in missing:
                    if i not in done[k]:
                        fhs[k].write(json.dumps({"i": i, "name": r["name"], "m": r["m"][k]}) + "\n")
                        fhs[k].flush()
                        done[k].add(i)
                tfh.write(json.dumps({"i": i, "secs": r["secs"]}) + "\n")
                tfh.flush()
                for k, pr in r["pairs"].items():
                    pfh.write(json.dumps({"i": i, "label": k, "pairs": pr}) + "\n")
                pfh.flush()
                el = time.time() - t_start
                if n_done % max(1, len(todo) // 50) == 0 or n_done == len(todo):
                    print(f"[{tag}] window {i} ({n_done}/{len(todo)}), {el:.0f} s elapsed, "
                          f"eta {el / n_done * (len(todo) - n_done):.0f} s", flush=True)
    finally:
        for fh in (*fhs.values(), tfh, pfh):
            fh.close()


def fit_stage(out: Path, n_fit: int, workers: int) -> None:
    """Play uncorrected Fugu and Fugu-linear (recording) on the FIT windows and write the bias tables."""
    pos = spread(*FIT_RANGE, n_fit)
    d = out / "fit"
    labels = {"fugu": with_flag(ch.fugu_spec("ssim"), record=True),
              "fugulin": with_flag(ch.fugu_spec("linear", mu=16.0), record=True)}
    todo = [n for n in labels if not (out / f"bias_{n}.json").exists()]
    if not todo:
        print("[fit] bias tables exist", flush=True)
        return
    play(d, pos, {f"fit_{n}": labels[n] for n in todo}, workers, "fit")
    for n in todo:
        pairs: list[list[float]] = []
        for x in (d / "pairs.jsonl").read_text().splitlines():
            e = json.loads(x)
            if e["label"] == f"fit_{n}":
                pairs += e["pairs"]
        table = ch.fit_bias([tuple(p) for p in pairs])
        table["fit_windows"] = pos
        (out / f"bias_{n}.json").write_text(json.dumps(table, indent=1))
        print(f"[fit] {n}: {table['pairs']} chunks, stretch per size bin {[round(c, 3) for c in table['stretch']]}, "
              f"shift s {[round(c, 3) for c in table['shift_s']]} (n {table['n']})", flush=True)


def run(mode: str, workers: int) -> Path:
    cfg = MODES[mode]
    out = RESULTS / mode
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    fit_stage(out, cfg["n_fit"], workers)
    specs = arm_specs(out, cfg["trig_seeds"])
    pos = spread_hard(*EVAL_RANGE, cfg["n_eval"]) if mode != "full" else list(range(*EVAL_RANGE))
    print(f"[{mode}] {len(pos)} eval windows x {len(specs)} arms, {workers} workers -> {out}", flush=True)
    play(out / SPLIT, pos, specs, workers, mode)
    print(f"[{mode}] played in {time.time() - t0:.0f} s", flush=True)
    return out


# ----------------------------------------------------------------------------------------------- estimate
def estimate(mode_dir: Path | None, workers: int) -> float:
    import numpy as np
    per: dict[str, list[float]] = {}
    for m in ("pilot", "dry"):
        p = RESULTS / m / SPLIT / "timing.jsonl"
        if p.exists():
            for r in (json.loads(x) for x in p.read_text().splitlines() if x.strip()):
                for k, s in r["secs"].items():
                    per.setdefault(k, []).append(s)
            src = m
            break
    else:
        print(f"no timing yet: using the default {SEC_PER_WINDOW_DEFAULT} s/window", flush=True)
        return SEC_PER_WINDOW_DEFAULT
    specs = arm_specs(RESULTS / "full", MODES["full"]["trig_seeds"])
    mean = {k: float(np.mean(v)) for k, v in per.items()}
    have = sum(mean[k] for k in specs if k in mean)
    guess = float(np.mean(list(mean.values())))
    total = have + guess * sum(1 for k in specs if k not in mean)
    n = MODES["full"]["n_eval"]
    print(f"[estimate] {len(specs)} arms, {total:.1f} CPU-s per window (timings from the {src} run; "
          f"{sum(1 for k in specs if k not in mean)} arms not timed at the mean)", flush=True)
    print(f"[estimate] eval {n} windows: {total * n / workers / 3600:.1f} h wall on {workers} workers "
          f"({total * n / 3600:.1f} CPU-h); fit stage ~{(mean.get('fit_fugu', 0.15) + mean.get('fit_fugulin', 0.15)) * 500 / workers / 60:.0f} min",
          flush=True)
    return total


# ----------------------------------------------------------------------------------------------- score
def _load(d: Path, labels: list[str]) -> list[dict[str, Any]]:
    pos = json.loads((d / "positions.json").read_text())
    rows: dict[int, dict[str, Any]] = {i: {"name": None, "m": {}} for i in pos}
    for lab in labels:
        got = {}
        for e in (json.loads(x) for x in (d / f"{lab}.jsonl").read_text().splitlines() if x.strip()):
            got[e["i"]] = e
        miss = [i for i in pos if i not in got]
        if miss:
            raise SystemExit(f"{lab}: {len(miss)} of {len(pos)} windows missing (first {miss[:5]})")
        for i in pos:
            rows[i]["name"] = got[i]["name"]
            rows[i]["m"][lab] = got[i]["m"]
    return [rows[i] for i in pos]


def tests_mean(rows: list[dict[str, Any]], ml: list[str], lab: str) -> dict[str, Any]:
    """claim13's tests, ML 5-seed mean unit vs one comparator label (alpha 0.05, the decision seed)."""
    import numpy as np

    import claim13
    cl = [claim13.recording_of(r["name"]) for r in rows]
    a_ = {m: np.mean([[r["m"][x][m] for r in rows] for x in ml], axis=0) for m in claim13.TESTS}
    b_ = {m: np.array([r["m"][lab][m] for r in rows]) for m in claim13.TESTS}
    return {m: claim13.one(a_[m], b_[m], m, cl, 0.05, claim13.SEED_DECIDE) for m in claim13.TESTS}


def bias_check(d: Path) -> dict[str, Any]:
    """TTP predicted / actual transmission time per size bin: uncorrected (fugu_rec, fugulin) and corrected arms."""
    import numpy as np
    p = d / "pairs.jsonl"
    acc: dict[str, list[list[float]]] = {}
    if p.exists():
        for e in (json.loads(x) for x in p.read_text().splitlines() if x.strip()):
            acc.setdefault(e["label"], []).extend(e["pairs"])
    out = {}
    nb = len(ch.SIZE_EDGES_PKTS) + 1
    for lab, pr in acc.items():
        a = np.asarray(pr, dtype=float)
        idx = np.asarray([ch.size_bin(s) for s in a[:, 0]])
        rows = []
        for k in range(nb):
            m = idx == k
            n = int(m.sum())
            rows.append({"n": n, "raw_over_actual": float(a[m, 1].mean() / a[m, 2].mean()) if n else None,
                         "corrected_over_actual": float(a[m, 3].mean() / a[m, 2].mean()) if n else None})
        out[lab] = rows
    return out


def score(mode: str) -> dict[str, Any]:
    import numpy as np

    import claim13
    out = RESULTS / mode
    d = out / SPLIT
    specs = arm_specs(out, MODES[mode]["trig_seeds"])
    labels = [k for k in specs if (d / f"{k}.jsonl").exists()]
    rows = _load(d, labels)
    n = len(rows)
    print(f"[score {mode}] {SPLIT} eval slice {EVAL_RANGE}: {n} windows, {len(labels)} arms, "
          f"{len({claim13.recording_of(r['name']) for r in rows})} recordings\n")
    means: dict[str, dict[str, float]] = {}
    print(f"{'arm':26s} " + " ".join(f"{m:>11s}" for m in SHOW))
    ml = [f"full_ml_s{k}" for k in range(5)]
    show_labels = [x for x in labels if "_trig_" not in x and not x.startswith("full_ml_s") and not x.startswith("planner_a1_s")]
    for lab in ["ML(5-seed)", "planner_a1(5)", *show_labels]:
        if lab == "ML(5-seed)":
            means[lab] = {m: float(np.mean([[r["m"][x][m] for r in rows] for x in ml])) for m in SHOW}
        elif lab == "planner_a1(5)":
            means[lab] = {m: float(np.mean([[r["m"][f"planner_a1_s{k}"][m] for r in rows] for k in range(5)])) for m in SHOW}
        else:
            means[lab] = {m: float(np.mean([r["m"][lab][m] for r in rows])) for m in SHOW}
        print(f"{lab:26s} " + " ".join(f"{means[lab][m]:11.4f}" for m in SHOW))
    ts = MODES[mode]["trig_seeds"]
    trig_comps = [c for c in ("pool_trig_fugu", "pool_trig_bba", "pool_trig_mpc", "pool_trig_robustmpc", "pool_trig_bola",
                              "pool_trig_pensieve_puffer", "ttpmpc_trig", "fugulin_trig", "robustmpc_h8_trig")
                  if f"{c}_s0" in labels]
    for c in trig_comps:
        lab = f"{c}_s0..{ts - 1}"
        means[lab] = {m: float(np.mean([[r["m"][f"{c}_s{k}"][m] for r in rows] for k in range(ts)])) for m in SHOW}
        print(f"{lab:26s} " + " ".join(f"{means[lab][m]:11.4f}" for m in SHOW))
    result: dict[str, Any] = {"mode": mode, "n_windows": n, "means": means, "tests": {}, "trigger": {}, "bias": {}, "rule": {}}

    # --- parity -------------------------------------------------------------------------------------
    keys = [k for k in rows[0]["m"]["pool_fugu"]]
    diff = max(abs(r["m"]["fugu_rec"][k] - r["m"]["pool_fugu"][k]) for r in rows for k in keys)
    print(f"\n[parity] FuguObjective(ssim) vs specs13 Fugu: max |diff| over {len(keys)} metrics x {n} windows = {diff:.2e} "
          f"{'OK' if diff == 0 else 'MISMATCH'}")
    result["rule"]["parity_fugu"] = diff == 0

    # --- the registered tests, ML mean unit vs every comparator -----------------------------------------
    primary = {"R13 pool": [f"pool_{c}" for c in POOL],
               "R14 primary additions (fairness-4)": ["ttpmpc_a1", "fugulin"],
               "stall-conservative settings (fairness-1)": ["mpc_h8", "robustmpc_h8", "bola_bt12"],
               "Fugu hardening (fairness-3/10)": ["fugu_own", "fugu_bc", "fugulin_mu32", "fugulin_bc"],
               "BBA/BOLA on the send-time buffer (fairness-6)": ["bba_send", "bola_send"]}
    print(f"\n[tests] ML 5-seed mean (r11c) vs each comparator: claim13's 10 tests, recording-clustered paired bootstrap "
          f"10,000 resamples, one-sided 0.05 ({n} windows; diff>0 favours the ML)")
    fails: dict[str, list[str]] = {}
    for grp, labs in primary.items():
        print(f"  -- {grp}")
        for lab in labs:
            if lab not in labels:
                continue
            t = tests_mean(rows, ml, lab)
            result["tests"][lab] = t
            bad = [m for m, v in t.items() if not v["pass"]]
            fails[lab] = bad
            weak = sorted(t.items(), key=lambda kv: -kv[1]["p"])[:3]
            print(f"     vs {lab:14s} {10 - len(bad):2d}/10 pass; fails: {bad or 'none'}; weakest: "
                  + ", ".join(f"{m} {v['diff']:+.4f} (margin {v['margin']:.3f}) p{v['p']:.3f}" for m, v in weak))
    # --- registered form (units mean + s0..s4) for the added primary comparators -------------------------
    try:
        comps = {c: c for c in ("pool_" + x for x in POOL)} | {"ttpmpc_a1": "ttpmpc_a1", "fugulin": "fugulin"}
        t = claim13.sim_target(rows, ml, comps, claim13.SEED_DECIDE)
        print(f"\n[sim_target] R13 pool + TTP-MPC + Fugu-linear, units mean + s0..s4: {t['passed']} of {t['of']}")
        miss = [(u, c, m, round(v['diff'], 4), round(v['p'], 3)) for u, uu in t["units"].items()
                for c, cc in uu["comparators"].items() for m, v in cc["tests"].items() if not v["pass"]]
        print(f"   misses: {miss[:12] or 'none'}{' ...' if len(miss) > 12 else ''}")
        result["sim_target"] = {"passed": t["passed"], "of": t["of"], "misses": miss}
    except Exception as e:                                   # a handful of windows cannot support the bootstrap
        print(f"\n[sim_target] not computable on {n} windows ({str(e)[:80]})")

    # --- the trigger decomposition (fairness-5 / planner-1) ---------------------------------------------
    metrics = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "p1203", "ssim_db")
    base_of = {"pool_trig_fugu": "pool_fugu", "pool_trig_bba": "pool_bba", "pool_trig_mpc": "pool_mpc",
               "pool_trig_robustmpc": "pool_robustmpc", "pool_trig_bola": "pool_bola",
               "pool_trig_pensieve_puffer": "pool_pensieve_puffer", "ttpmpc_trig": "ttpmpc_a1", "fugulin_trig": "fugulin",
               "robustmpc_h8_trig": "robustmpc_h8"}
    seeds_of = lambda pre: [f"{pre}_s{k}" for k in range(ts)]  # noqa: E731
    print(f"\n[trigger] seeds 0..{ts - 1}. (a) comparator + trigger minus comparator (the trigger's gain, positive = better);"
          f" (b) ML minus comparator + trigger (what the ML keeps once the comparator has the trigger)")
    for c in trig_comps:
        a = pa.contrast(rows, seeds_of(c), [base_of[c]], metrics)
        b = pa.contrast(rows, ml, seeds_of(c), metrics)
        result["trigger"][c] = {"trigger_gain": a, "ml_minus_comp_trig": b}
        fmt = lambda r: (f"{r['diff']:+.4f}" + (f" p{r['p']:.3f}" if r["p"] is not None else ""))  # noqa: E731
        print(f"   {c:22s} (a) " + "  ".join(f"{m} {fmt(a[m])}" for m in metrics[:4]))
        print(f"   {'':22s} (b) " + "  ".join(f"{m} {fmt(b[m])}" for m in metrics))
    if "planner_a1_s0" in labels:
        pl = [f"planner_a1_s{k}" for k in range(5)]
        print("   ML planner + A1 minus comparator (planner alone, positive = better):")
        for c in ("pool_fugu", "ttpmpc_a1", "fugulin", "pool_robustmpc"):
            if c in labels:
                r = pa.contrast(rows, pl, [c], metrics)
                print(f"      vs {c:16s} " + "  ".join(f"{m} {r[m]['diff']:+.4f}" for m in metrics))

    # --- bias check ---------------------------------------------------------------------------------
    bc = bias_check(d)
    result["bias"] = bc
    if bc:
        print(f"\n[bias] TTP-predicted mean / actual transmission time, per size bin {ch.SIZE_EDGES_PKTS} packets "
              f"(1.0 = unbiased; the audit's probe: 0.78-0.80 on the top rungs):")
        for lab, rws in bc.items():
            print(f"   {lab:12s} raw " + " ".join(f"{(r['raw_over_actual'] if r['raw_over_actual'] else float('nan')):6.3f}(n{r['n']})" for r in rws))
            print(f"   {'':12s} corr " + " ".join(f"{(r['corrected_over_actual'] if r['corrected_over_actual'] else float('nan')):6.3f}" for r in rws))
        ok = all(0.95 <= r["corrected_over_actual"] <= 1.05 for lab in ("fugu_bc", "fugulin_bc") if lab in bc
                 for r in bc[lab] if r["n"] >= ch.MIN_BIN_N and r["corrected_over_actual"] is not None)
        result["rule"]["bias_within_5pct"] = ok

    # --- the acceptance rule ------------------------------------------------------------------------
    print("\n[rule] acceptance (fix_comparator_hardening.md section 7; fixed before any result):")
    ok_add = {lab: not fails.get(lab, ["n/a"]) for lab in ("ttpmpc_a1", "fugulin") if lab in fails}
    cons = {c: (not fails.get(f"pool_{c}", [1])) and (not fails.get(h, [1]))
            for c, h in (("mpc", "mpc_h8"), ("robustmpc", "robustmpc_h8"), ("bola", "bola_bt12")) if h in fails}
    print(f"   R1 parity (identical rungs/metrics to the pool's Fugu): {result['rule']['parity_fugu']}")
    print(f"   R2 ML passes all 10 tests (mean unit) vs each added primary comparator: {ok_add}")
    print(f"   R3 ML passes all 10 tests vs BOTH settings of each planning comparator: {cons}")
    print(f"   R4 bias-corrected Fugu within 0.95-1.05 in every bin with n>={ch.MIN_BIN_N}: {result['rule'].get('bias_within_5pct', 'n/a')}")
    print("   R5 the ML's own rows are untouched (same arms as r13.py / planner_ablation.py): by construction")
    result["rule"].update({"R2": ok_add, "R3": cons})
    (out / SPLIT / "score.json").write_text(json.dumps(result, indent=1, default=str))
    print(f"\nwritten {out / SPLIT / 'score.json'}", flush=True)
    return result


# ----------------------------------------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry", action="store_true", help="<= 5 development windows (works now)")
    g.add_argument("--pilot", action="store_true", help="20 development windows, indicative only")
    g.add_argument("--full", action="store_true", help="print the estimate and the detached command (--go runs it)")
    g.add_argument("--score", metavar="MODE", choices=["dry", "pilot", "full"], help="score the rows of a mode")
    ap.add_argument("--go", action="store_true", help="with --full: really run (detached by the printed command)")
    ap.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    a = ap.parse_args()
    quiet()
    if a.score:
        score(a.score)
        return
    if a.dry or a.pilot:
        mode = "dry" if a.dry else "pilot"
        run(mode, a.workers)
        score(mode)
        return
    total = estimate(None, a.workers)
    n = MODES["full"]["n_eval"]
    wall = total * n / a.workers / 3600
    cmd = (f"cd /home/user/fc-abr-r14/abr_v2 && nohup setsid python {HERE}/exp_comparator_hardening.py --full --go "
           f"--workers {a.workers} > {RESULTS}/full.log 2>&1 &")
    if not a.go:
        print(f"\n[full] {n} eval windows (rp9 positions {EVAL_RANGE[0]}..{EVAL_RANGE[1] - 1}) + fit on {FIT_RANGE}; "
              f"estimated {wall:.1f} h wall on {a.workers} workers (resumable: rerun the same command after a kill).")
        print("[full] detached launch command:\n" + cmd)
        print(f"[full] afterwards: cd /home/user/fc-abr-r14/abr_v2 && python {HERE}/exp_comparator_hardening.py --score full")
        return
    RESULTS.mkdir(parents=True, exist_ok=True)
    run("full", a.workers)
    score("full")


if __name__ == "__main__":
    main()
