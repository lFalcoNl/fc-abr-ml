#!/usr/bin/env python3
"""R14 experiment "real trigger": a trigger fine-tuned on the REAL player's progress, same threshold policy (x1.5).

    cd /home/user/fc-abr/abr_v2 && python3 /home/user/fc-abr-r14/pipeline/r14/exp_real_trigger.py --dry
    python3 .../exp_real_trigger.py --full                 # prints the estimated runtime and the detached command
    python3 .../exp_real_trigger.py --run offline          # stage 1: dataset + leave-windows-out CV + final heads (no window played)
    python3 .../exp_real_trigger.py --run sim              # stage 2: simulator v5 on dev6, devcheck, rp9 minus the 275 training windows
    python3 .../exp_real_trigger.py --run score            # stage 3: claim13.sim_target for r11c and the candidate, acceptance table
    python3 .../exp_real_trigger.py --run all              # 1 -> 2 -> 3

Everything here is development data only: observe-only real run r10b_obs (RP9 week, burned since LEDGER R11-start),
simulator splits dev6, devcheck and rp9 (windows that are NOT in the 275 observed ones, so the head is never scored on
windows it was fitted on).  Results are jsonl under results_real_trigger/ and every stage is resumable (rows by window,
datasets and heads cached).  Nothing is written outside /home/user/fc-abr-r14/pipeline/r14/; the main checkout is only read.
Never plays a sealed split; r13/r9 refuse them anyway.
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

import real_trigger14 as R  # noqa: E402  (puts the main checkout's src, pipeline, realplayer11 on sys.path)

OUT = R.OUT
MODELS = R.MODELS
SIM = OUT / "sim"
ML_BASE, ML_NEW = "r11c", "r14rt"
ALL_SPLITS = ("dev6", "devcheck", "trainsel", "rp9")
N_SPLIT = {"dev6": 1500, "devcheck": 1500, "trainsel": 1000, "rp9": 3000}
DEV_ONLY = set(ALL_SPLITS)
_FILES = {"dev6": "windows6_dev6.npz", "devcheck": "windows8_devcheck.npz", "trainsel": "windows6_train6.npz",
          "rp9": "windows6_rp9.npz"}


def available_splits() -> tuple[str, ...]:
    """Development splits whose window files exist on THIS machine (dev6/devcheck are not in the current checkout)."""
    return tuple(sp for sp in ALL_SPLITS if (R.MAIN / "datasets" / "puffer" / _FILES[sp]).exists())


SPLITS = available_splits()
POOL_COMPS = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")      # specs13.POOL (re-read at run time)
# fixed before the first cross-validation (LEDGER entry R14-realtrigger-start): the head grid is HP in real_trigger14.py


def obs_positions() -> set[int]:
    """The 275 RP9-week windows the head is fitted on (never scored in the simulator, never in a browser pilot)."""
    return set(json.loads((R.RUNS / "r10b_obs.indices.json").read_text()))


def positions(split: str) -> list[int]:
    n = N_SPLIT[split]
    if split == "rp9":
        ob = obs_positions()
        return [i for i in range(n) if i not in ob]
    return list(range(n))


# ----------------------------------------------------------------------------------------------- stage 1: offline

def heads_ready() -> bool:
    return all((MODELS / f"abandon14_s{k}.pt").exists() for k in range(5)) and (MODELS / "heads.json").exists()


def stage_offline(force: bool = False) -> dict[str, Any]:
    dest = OUT / "offline.json"
    if dest.exists() and heads_ready() and not force:
        print(f"[offline] cached {dest}")
        return json.loads(dest.read_text())
    t0 = time.time()
    ds = R.build_dataset()
    dl = R.download_ids(ds)
    summ = {"checks": int(len(dl)), "downloads": int(len(set(dl.tolist()))), "sessions": int(len(set(ds["pos"].tolist()))),
            "stalled_downloads": int(len({int(g) for g, s in zip(dl, ds["stall_cont"], strict=True) if s > 0})),
            "helpful_checks_useful": int(((ds["stall_cont"] > ds["stall_low"] + 1e-6) & (ds["useful"] > 0)).sum()),
            "helpful_downloads": int(len({int(g) for g, a, b, u in zip(dl, ds["stall_cont"], ds["stall_low"], ds["useful"],
                                                                      strict=True) if u > 0 and a > b + 1e-6})),
            "rung_mismatch": int(ds["n_rung_mismatch"][0])}
    print("[offline] dataset", summ, flush=True)
    cv = R.offline_eval(ds)
    np.savez(OUT / "cv_predictions.npz", p_new=cv.pop("_p_new"), base_thr=cv.pop("_base_thr"))
    # final heads: all 275 windows; base threshold calibrated on all checks of the seed's own windows
    allrows = np.ones(len(dl), dtype=bool)
    base = []
    for k in range(5):
        d = R.finetune(ds, allrows, k)
        R.save_head(d, MODELS / f"abandon14_s{k}.pt")
        own = (ds["i"].astype(int) % 5) == k
        bt = R.calibrate_base_thr(R.Head(d).prob(ds["x"]), own, ds, R.old_trigger_fires(ds, own))
        base.append(round(bt, 5))
        print(f"[offline] final head seed {k}: {d['n_rows']} rows {d['n_pos']} positive, base threshold {bt:.4f} "
              f"(old trigger {R.THR[k]})", flush=True)
    (MODELS / "heads.json").write_text(json.dumps({"base_thr": base, "thr_scale": R.SCALE, "hp": R.HP,
                                                   "trained_on": "r10b_obs 275 windows"}, indent=1))
    res = {"dataset": summ, "cv": cv, "final_base_thr": base, "seconds": round(time.time() - t0, 1)}
    dest.write_text(json.dumps(res, indent=1))
    return res


GRID = {"pos1": {"pos_weight": 1.0}, "l2sp3e-4": {"l2sp": 3e-4}, "l2sp3e-2": {"l2sp": 3e-2}, "pos5": {"pos_weight": 5.0}, "ep30_lr1e-3": {"epochs": 30, "lr": 1e-3}}


def stage_grid() -> dict[str, Any]:
    """Pre-stated head hyper-parameter variants (the default HP is the first cross-validation); same CV, equal-FA row."""
    dest = OUT / "offline_grid.json"
    res = json.loads(dest.read_text()) if dest.exists() else {}
    ds = R.build_dataset()
    for name, hp in GRID.items():
        if name in res:
            continue
        cv = R.offline_eval(ds, hp=hp, scales=(1.0, 1.5), log=lambda *_: None)
        cv.pop("_p_new"), cv.pop("_base_thr")
        res[name] = {"hp": hp, "equal_fa": cv["equal_fa"], "x1.5": cv["heads"]["x1.5"], "x1.0": cv["heads"]["x1.0"]}
        e = cv["equal_fa"]["head"]
        print(f"[grid {name}] x1.5: {cv['heads']['x1.5']['fires']} fires {cv['heads']['x1.5']['false_alarms']} FA "
              f"{cv['heads']['x1.5']['stalled_fired']} stalled fired {cv['heads']['x1.5']['stalled_fired_no_later_than_ref']} on time | "
              f"equal-FA {e['mult']}: {e['false_alarms']} FA {e['stalled_fired']} stalled {e['stalled_fired_no_later_than_ref']} on time "
              f"{e['stall_s_averted_first_order']} s", flush=True)
        dest.write_text(json.dumps(res, indent=1))
    return res


def write_cand_spec() -> Path:
    """p14_specs/cand_r14rt.json in cand13's format ({"base": "r11c", "set_seed": ...}): copy it to pipeline/p13_specs/ and the
    existing R13 runners and realplayer13/pilot13.py (--ml2 r14rt) resolve it by name, with no code change."""
    base = json.loads((MODELS / "heads.json").read_text())["base_thr"]
    seeds = {f"ml_s{k}": {"abandon_net": f"pipeline/r14/results_real_trigger/models/abandon14_s{k}.pt",
                          "abandon_threshold": base[k]} for k in range(5)}
    spec = {"base": "r11c", "set_seed": seeds,
            "why": "R14 fix candidate 'real trigger': r11c with each seed's trigger replaced by a fine-tune on the real player's "
                   "progress (observe-only run r10b_obs, 275 RP9-week windows), base threshold calibrated to the old trigger's "
                   "fire count, rule unchanged (learned11, thr_scale 1.5, steady test, persist 1). OFFLINE GATE FAILED: not a "
                   "candidate for a freeze (fix_real_trigger.md)."}
    dest = HERE / "p14_specs" / "cand_r14rt.json"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(spec, indent=1) + "\n")
    return dest


def gate_status() -> tuple[bool, str]:
    """Pre-stated offline gate (written before the first CV): at the equal-false-alarm point the real-trained head must
    fire no later than the R10 rule on at least as many stalled downloads as r11c's rule AND avert >= 98% of its stall
    seconds.  Otherwise the simulator stage (hours of CPU) is not worth running."""
    cv = json.loads((OUT / "offline.json").read_text())["cv"]["equal_fa"]
    h, b = cv["head"], cv["r11c"]
    ok = h["stalled_fired_no_later_than_ref"] >= b["stalled_fired_no_later_than_ref"] and \
        h["stall_s_averted_first_order"] >= 0.98 * b["stall_s_averted_first_order"]
    return ok, (f"head {h['mult']}: on-time {h['stalled_fired_no_later_than_ref']} vs r11c {b['stalled_fired_no_later_than_ref']}, "
                f"averted {h['stall_s_averted_first_order']} vs {b['stall_s_averted_first_order']} at <= {cv['reference_fa']} false alarms")


def print_offline(res: dict[str, Any]) -> None:
    cv = res["cv"]
    print(f"[offline] dataset {res['dataset']}")
    keys = ("fires", "false_alarms", "stalled_fired", "stalled_fired_no_later_than_ref", "stall_s_averted_first_order",
            "stall_s_added_by_refetch")
    print("  rule                          " + " ".join(f"{k[:14]:>14s}" for k in keys))
    rows = [("R10 rule x1.0 (ref)", cv["r10_rule_x1.0"]), ("r11c rule = old trigger x1.5", cv["r11c_rule_x1.5_reference"])]
    rows += [(f"old trigger {k}", v) for k, v in cv["old_trigger_curve"].items()]
    rows += [(f"REAL head (CV) {k}", v) for k, v in cv["heads"].items()]
    for name, v in rows:
        print(f"  {name:29s} " + " ".join(f"{v[k]:14.1f}" if isinstance(v[k], float) else f"{v[k]:14d}" for k in keys))
    e = cv["equal_fa"]
    print(f"  EQUAL FALSE ALARMS (<= {e['reference_fa']}): r11c {e['r11c']['stalled_fired']} stalled fired, "
          f"{e['r11c']['stalled_fired_no_later_than_ref']} no later than R10, {e['r11c']['stall_s_averted_first_order']} s averted | "
          f"real head {e['head']['mult']}: {e['head']['fires']} fires, {e['head']['false_alarms']} FA, {e['head']['stalled_fired']} stalled fired, "
          f"{e['head']['stalled_fired_no_later_than_ref']} no later than R10, {e['head']['stall_s_averted_first_order']} s averted")
    print("  (stalled downloads in total:", cv["r10_rule_x1.0"]["stalled_downloads"], "; 'no later than ref' is vs the R10 rule)")


# ------------------------------------------------------------------------------------------------ stage 2: simulator

_S: dict[str, Any] = {}


def arm_specs(base_thr: list[float]) -> dict[str, Any]:
    """{label: spec} of both ML arms (five seeds each) and the pool; labels as r13's rows."""
    import cand13
    import specs13
    out = {f"{ML_BASE}_{k}": v for k, v in cand13.specs("r11c").items()}
    out |= {f"{ML_NEW}_{k}": v for k, v in R.specs14(MODELS, base_thr, rel=False).items()}
    out |= specs13.pool()
    return out


def _quiet_p1203() -> None:
    """The ITU P.1203 reference code warns at every session that audio is assumed perfect (audit metrics-2); mute it here."""
    import logging
    for n in list(logging.root.manager.loggerDict) + ["p1203Pq", "itu_p1203"]:
        if "p1203" in n.lower():
            logging.getLogger(n).setLevel(logging.ERROR)


def _init(split: str, spec_items: list[tuple[str, Any]]) -> None:
    import torch
    torch.set_num_threads(1)
    import r9
    import r13
    import specs13
    _quiet_p1203()
    _S.update(split=split, pols={k: specs13.build(v) for k, v in spec_items}, tcp=specs13.tcp_stats(),
              wins={}, r13=r13, r9=r9)


def _window(i: int) -> Any:
    if i not in _S["wins"]:
        _S["wins"][i] = _S["r9"].windows(_S["split"], [i])[0]
    return _S["wins"][i]


def _one(i: int) -> dict[str, Any]:
    w = _window(i)
    t0 = time.time()
    m = {k: _S["r13"].play_one(p, w, _S["tcp"]) for k, p in _S["pols"].items()}
    return {"i": i, "name": w.name, "m": m, "s": round(time.time() - t0, 3)}


def play_split(split: str, labels: list[str], specs: dict[str, Any], pos: list[int], workers: int,
               outdir: Path = SIM) -> dict[str, dict[int, dict[str, Any]]]:
    """Play ``labels`` on ``pos`` of ``split``; one jsonl per label, resumable by window; returns {label: {i: row}}."""
    if split not in DEV_ONLY:
        raise SystemExit(f"development splits only, not {split!r}")
    done: dict[str, dict[int, dict[str, Any]]] = {}
    for lab in labels:
        path = outdir / split / f"{lab}.jsonl"
        done[lab] = {}
        if path.exists():
            for x in path.read_text().splitlines():
                if x.strip():
                    e = json.loads(x)
                    done[lab][e["i"]] = e
    for lab in labels:                                   # one label at a time keeps each file resumable and small
        todo = [i for i in pos if i not in done[lab]]
        if not todo:
            continue
        path = outdir / split / f"{lab}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        items = [(lab, specs[lab])]
        if workers <= 1:
            _init(split, items)
            it = (_one(i) for i in todo)
            pool = None
        else:
            from concurrent.futures import ProcessPoolExecutor
            pool = ProcessPoolExecutor(workers, initializer=_init, initargs=(split, items))
            it = pool.map(_one, todo, chunksize=4)
        with path.open("a") as fh:
            for r in it:
                _quiet_p1203()
                e = {"i": r["i"], "name": r["name"], "m": r["m"][lab], "s": r["s"]}
                fh.write(json.dumps(e) + "\n")
                fh.flush()
                done[lab][r["i"]] = e
        if pool:
            pool.shutdown()
        print(f"[sim {split}] {lab}: {len(todo)} windows played, {len(done[lab])} in file", flush=True)
    return done


def ml_labels(arm: str) -> list[str]:
    return [f"{arm}_ml_s{k}" for k in range(5)]


def stage_sim(workers: int, splits: tuple[str, ...] = SPLITS, ignore_gate: bool = False) -> None:
    if not heads_ready():
        raise SystemExit("run --run offline first (final heads missing)")
    print(f"[sim] development splits on this machine: {SPLITS}; window files missing here: "
          f"{tuple(x for x in ALL_SPLITS if x not in SPLITS)}")
    ok, why = gate_status()
    print(f"[sim] offline gate {'PASSED' if ok else 'FAILED'}: {why}")
    if not ok and not ignore_gate:
        raise SystemExit("the offline gate failed: the real-trained trigger does not beat r11c's trigger on the real downloads; "
                         "stage 2 is not run (pass --ignore-gate to run it anyway, e.g. to document the loss)")
    base = json.loads((MODELS / "heads.json").read_text())["base_thr"]
    specs = arm_specs(base)
    labels = ml_labels(ML_BASE) + ml_labels(ML_NEW) + list(POOL_COMPS)
    for sp in splits:
        play_split(sp, labels, specs, positions(sp), workers)


# ------------------------------------------------------------------------------------------------- stage 3: scoring

def rows_for(split: str, labels: list[str]) -> list[dict[str, Any]]:
    pos = positions(split)
    got = {}
    for lab in labels:
        d = {}
        for x in (SIM / split / f"{lab}.jsonl").read_text().splitlines():
            if x.strip():
                e = json.loads(x)
                d[e["i"]] = e
        miss = [i for i in pos if i not in d]
        if miss:
            raise SystemExit(f"{split} {lab}: {len(miss)} windows missing")
        got[lab] = d
    return [{"name": got[labels[0]][i]["name"], "m": {lab: got[lab][i]["m"] for lab in labels}} for i in pos]


KEY_TESTS = (("robustmpc", "rebuffer_s"), ("robustmpc", "stall_count"), ("robustmpc", "stalled"), ("bola", "stalled"),
             ("bola", "stall_count"), ("bba", "p1203"), ("bba", "ssim_db"), ("mpc", "qoe_lin"), ("fugu", "p1203"))


def stage_score(units: str = "mean") -> dict[str, Any]:
    import claim13
    out: dict[str, Any] = {}
    for sp in SPLITS:
        labs_b, labs_n = ml_labels(ML_BASE), ml_labels(ML_NEW)
        rs = rows_for(sp, labs_b + labs_n + list(POOL_COMPS))
        res = {}
        for arm, labs in ((ML_BASE, labs_b), (ML_NEW, labs_n)):
            res[arm] = claim13.sim_target(rs, labs, {c: c for c in POOL_COMPS}, claim13.SEED_DECIDE)
        out[sp] = {"n_windows": len(rs), "passed": {a: (r["passed"], r["of"]) for a, r in res.items()},
                   "means": {lab: {m: float(np.mean([r["m"][lab][m] for r in rs])) for m in
                                   ("qoe_lin", "rebuffer_s", "stalled", "bitrate_mbps", "p1203", "ssim_db", "abandons")}
                             for lab in labs_b + labs_n}}
        lost, gained, margins = [], [], []
        for u in res[ML_BASE]["units"]:
            for c, cc in res[ML_BASE]["units"][u]["comparators"].items():
                for m, v in cc["tests"].items():
                    w = res[ML_NEW]["units"][u]["comparators"][c]["tests"][m]
                    if v["pass"] and not w["pass"]:
                        lost.append(f"{u} {c} {m} {v['diff']:+.4f} p{v['p']:.3f} -> {w['diff']:+.4f} p{w['p']:.3f}")
                    if w["pass"] and not v["pass"]:
                        gained.append(f"{u} {c} {m}")
                    if u == "mean":
                        margins.append((c, m, v["diff"], v["p"], w["diff"], w["p"], v["pass"], w["pass"]))
        out[sp]["lost_tests"], out[sp]["gained_tests"] = lost, gained
        out[sp]["mean_unit_margins"] = margins
        print(f"\n[score {sp}] {len(rs)} windows | tests passed r11c {out[sp]['passed'][ML_BASE]} vs real-trigger "
              f"{out[sp]['passed'][ML_NEW]} | lost {len(lost)} gained {len(gained)}")
        for lab in labs_b[:1] + labs_n[:1]:
            print("   " + lab, {k: round(v, 4) for k, v in out[sp]["means"][lab].items()})
        for l in lost[:12]:
            print("   LOST", l)
        print(f"   {'comparator':16s}{'metric':14s}{'r11c diff':>10s}{'p':>7s}{'new diff':>10s}{'p':>7s}   (mean unit; key tests)")
        for c, m, d0, p0, d1, p1, a, b in margins:
            if (c, m) in KEY_TESTS:
                print(f"   {c:16s}{m:14s}{d0:+10.4f}{p0:7.3f}{d1:+10.4f}{p1:7.3f}{'' if b else '  X'}")
    (OUT / "score.json").write_text(json.dumps(out, indent=1))
    return out


# ------------------------------------------------------------------------------------------------------- dry / full

def estimate(per_arm_s: float | None = None) -> dict[str, Any]:
    arms = 5 + 5 + len(POOL_COMPS)
    wins = sum(len(positions(s)) for s in SPLITS)
    per = per_arm_s if per_arm_s else 0.25
    workers = 4
    tot = arms * wins * per
    return {"arms": arms, "windows": wins, "sec_per_window_per_arm": per, "cpu_hours": round(tot / 3600, 2),
            "wall_hours_at_%d_workers" % workers: round(tot / 3600 / workers, 2)}


def cmd_full() -> None:
    t = OUT / "dry_timing.json"
    per = json.loads(t.read_text())["sec_per_window_per_arm"] if t.exists() else None
    est = estimate(per)
    print("estimated cost of the full experiment (stage 2 dominates; stage 1 is minutes, stage 3 is a bootstrap):")
    print(json.dumps(est, indent=1))
    print("per-arm time is measured by --dry" + (f" ({per:.3f} s)" if per else " (not yet measured; 0.25 s assumed)"))
    cmd = ("cd /home/user/fc-abr/abr_v2 && WORKERS=4 nohup setsid python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_real_trigger.py "
           "--run all --workers 4 > /home/user/fc-abr-r14/pipeline/r14/results_real_trigger/full.log 2>&1 &")
    print("detached launch (resumable: rerun the same line after a crash or container restart):\n  " + cmd)
    if (OUT / "offline.json").exists():
        ok, why = gate_status()
        print(f"offline gate (stage 1 result, pre-stated): {'PASSED' if ok else 'FAILED'} - {why}")
        if not ok:
            print("  stage 2 refuses to run while the gate is failed. To run it anyway (document the loss in the simulator), "
                  "add --ignore-gate to the command above.")
    print(f"development splits on this machine: {SPLITS} (dev6/devcheck window files are absent from this checkout; "
          "on a machine that has them they are picked up automatically)")
    print("progress:  tail -f /home/user/fc-abr-r14/pipeline/r14/results_real_trigger/full.log ; "
          "wc -l /home/user/fc-abr-r14/pipeline/r14/results_real_trigger/sim/*/*.jsonl")
    print("(run it only when the machine is not serving the live RP13 coordination: nice -n 19 is not applied here; "
          "prefix the command with `nice -n 19` if it shares a machine)")


def busy_rp9_windows(n: int) -> list[int]:
    """First ``n`` non-observed RP9-week windows in which r11c (RP11's rows, seed 0) abandons: a dry run on calm windows
    would show nothing."""
    ob = set(positions("rp9"))
    out = []
    for x in (R.PIPE / "p11_runs" / "t15_rp9" / "rp9.jsonl").read_text().splitlines():
        e = json.loads(x)
        if e["i"] in ob and e["row"]["m"]["ml_s0"]["abandons"] > 0:
            out.append(e["i"])
        if len(out) == n:
            break
    return out


def cmd_dry(workers: int) -> None:
    """At most 5 development windows through every stage of the chain; heads are the full-data heads when stage 1 has
    run, else TOY heads fitted on 5 observed sessions (a stub that only proves the code path)."""
    DRY = OUT / "dry"
    t0 = time.time()
    print("== DRY RUN: <= 5 development windows ==")
    ds5 = R.build_dataset(limit=5, path=DRY / "dataset_n5.npz")
    print(f"[dry 1/4] data smoke: 5 observed RP9-week sessions -> {len(ds5['k'])} real progress checks, "
          f"{int((ds5['useful'] > 0).sum())} where the net is consulted, {int((ds5['stall_cont'] > 0).sum())} in downloads that stalled, "
          f"rung mismatches vs the replay {int(ds5['n_rung_mismatch'][0])}")
    if heads_ready():
        mdir, base = MODELS, json.loads((MODELS / "heads.json").read_text())["base_thr"]
        print(f"[dry 2/4] heads: FULL (stage 1), base thresholds {base} (old trigger {R.THR})")
    else:
        mdir = DRY / "toy_models"
        allrows = np.ones(len(ds5["k"]), dtype=bool)
        base = []
        for k in range(5):
            d = R.finetune(ds5, allrows, k)
            R.save_head(d, mdir / f"abandon14_s{k}.pt")
            own = (ds5["i"].astype(int) % 5) == k
            base.append(round(R.calibrate_base_thr(R.Head(d).prob(ds5["x"]), own, ds5, max(1, R.old_trigger_fires(ds5, own))), 5))
        print(f"[dry 2/4] heads: TOY (5 sessions; stub). base thresholds {base}")
    # parity: the head file loads through the existing StallNet and the existing r11 rule builder
    from abr.policy.stallnet import StallNet
    net = StallNet(str(mdir / "abandon14_s0.pt"))
    h = R.Head(R.load_pt(mdir / "abandon14_s0.pt"))
    x5 = ds5["x"][:50]
    print(f"[dry 3/4] StallNet(abandon14_s0.pt) == Head: max |diff| {float(np.abs(net.prob(x5) - h.prob(x5)).max()):.2e}; "
          f"head p mean {float(h.prob(x5).mean()):.4f} vs old trigger p mean {float(ds5['p_old'][:50].mean()):.4f}")
    specs = arm_specs(base) if mdir == MODELS else None
    if specs is None:
        import cand13
        import specs13
        specs = {f"{ML_BASE}_{k}": v for k, v in cand13.specs("r11c").items()}
        specs |= {f"{ML_NEW}_{k}": v for k, v in R.specs14(mdir, base, rel=False).items()}
        specs |= specs13.pool()
    labels = ml_labels(ML_BASE) + ml_labels(ML_NEW) + ["bba", "robustmpc"]
    ob = [i for i in positions("rp9")]
    wins = [("rp9", i) for i in busy_rp9_windows(4)] + [("trainsel", 0)]             # 5 development windows
    print(f"[dry] windows: {wins} (rp9 ones: the first non-observed windows where RP11's committed r11c rows abandon)")
    rows: dict[str, list[dict[str, Any]]] = {l: [] for l in labels}
    t1, n_sim = time.time(), 0
    for sp, i in wins:
        done = play_split(sp, labels, specs, [i], 1, DRY / "sim")
        for l in labels:
            rows[l].append(done[l][i])
            n_sim += 1
    per = float(np.mean([e["s"] for l in labels for e in rows[l]]))               # simulate() time per window per arm
    wall = time.time() - t1
    (OUT).mkdir(parents=True, exist_ok=True)
    (OUT / "dry_timing.json").write_text(json.dumps({"sec_per_window_per_arm": round(per, 3), "n": n_sim}))
    print(f"[dry 4/4] simulator v5, {len(wins)} windows x {len(labels)} arms ({n_sim} sessions) in {wall:.0f} s wall "
          f"(policy construction per call included); simulation alone {per:.2f} s per window per arm")
    print(f"  {'arm':14s}" + "".join(f"{m:>13s}" for m in ("qoe_lin", "rebuffer_s", "stalled", "bitrate_mbps", "p1203", "abandons")))
    for arm in (ML_BASE, ML_NEW):
        mean = {m: float(np.mean([r["m"][m] for k in range(5) for r in rows[f"{arm}_ml_s{k}"]]))
                for m in ("qoe_lin", "rebuffer_s", "stalled", "bitrate_mbps", "p1203", "abandons")}
        print(f"  {arm:14s}" + "".join(f"{v:13.4f}" for v in mean.values()))
    for c in ("bba", "robustmpc"):
        mean = {m: float(np.mean([r["m"][m] for r in rows[c]])) for m in ("qoe_lin", "rebuffer_s", "stalled", "bitrate_mbps", "p1203", "abandons")}
        print(f"  {c:14s}" + "".join(f"{v:13.4f}" for v in mean.values()))
    # parity of the baseline arm with RP11's committed r11c rows on RP9-week windows (t15_rp9: the same rule under v5)
    t15 = R.PIPE / "p11_runs" / "t15_rp9" / "rp9.jsonl"
    if t15.exists():
        ref = {}
        for x in t15.read_text().splitlines():
            if x.strip():
                e = json.loads(x)
                if e["i"] in [w[1] for w in wins if w[0] == "rp9"]:
                    ref[e["i"]] = e["row"]["m"]
        diffs = []
        for r, (sp, i) in zip(rows["r11c_ml_s0"], wins, strict=True):
            if sp == "rp9" and i in ref:
                diffs += [abs(rows[f"r11c_ml_s{k}"][wins.index((sp, i))]["m"]["qoe_lin"] - ref[i][f"ml_s{k}"]["qoe_lin"]) for k in range(5)]
        print(f"  parity: our r11c arm vs p11_runs/t15_rp9 (RP11's committed r11c rows) on {len([w for w in wins if w[0] == "rp9"])} RP9-week windows x 5 seeds: "
              f"max |qoe_lin diff| {max(diffs) if diffs else float('nan'):.2e}")
    print(f"== dry run finished in {time.time() - t0:.0f} s ==")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry", action="store_true", help="at most 5 development windows through every stage")
    g.add_argument("--full", action="store_true", help="print the estimated runtime and the detached command")
    g.add_argument("--run", choices=["offline", "grid", "spec", "sim", "score", "all"])
    ap.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS", "2")))
    ap.add_argument("--ignore-gate", action="store_true", help="run the simulator stage although the offline gate failed")
    ap.add_argument("--force", action="store_true", help="offline: recompute dataset-independent CV and heads")
    a = ap.parse_args()
    if a.dry:
        cmd_dry(a.workers)
    elif a.full:
        cmd_full()
    else:
        if a.run in ("offline", "all"):
            res = stage_offline(a.force)
            print_offline(res)
            print("[offline] gate:", *gate_status())
        if a.run == "spec":
            print("wrote", write_cand_spec())
        if a.run == "grid":
            stage_grid()
        if a.run in ("sim", "all"):
            stage_sim(a.workers, ignore_gate=a.ignore_gate)
        if a.run in ("score", "all"):
            stage_score()


if __name__ == "__main__":
    main()
