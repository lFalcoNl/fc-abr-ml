#!/usr/bin/env python3
"""R14 fix candidate: a TCP_INFO-aware planner (fix_tcpinfo_planner.md). Resumable, detached-friendly experiment.

    cd /home/user/fc-abr/abr_v2 && python ../../fc-abr-r14/pipeline/r14/exp_tcpinfo_planner.py --dry
    python /home/user/fc-abr-r14/pipeline/r14/exp_tcpinfo_planner.py --full            # prints runtime + the launch command
    python /home/user/fc-abr-r14/pipeline/r14/exp_tcpinfo_planner.py --validate-pilot <pilot13 .jsonl.logs.jsonl.gz>

What it does (stages, each resumable; rows and nets go to results_tcpinfo_planner/ next to this file):
  prepare    zero-initialised TCP-aware TTPs from ttp8_parity_s5..9 (TCP rows of the first layer are 0)
  parity     the zero-init planner plays the same windows as r11c: metrics must match (guards the plumbing)
  marginals  SimTCP's fields over development rollouts vs the REAL Puffer TRAIN statistics already in the repository
             (pipeline/p13/fugu_ttp.json normalisation moments, pipeline/p13/tcp_stats.json)
  selftest   the sim-vs-real validator recovers a known injected bias/noise from synthetic rows (STUB data)
  train      rollouts with SimTCP features (ttp8_train.py's recipe), fine-tune each step network:
               clean = on the simulator's estimate; aug = with the estimate degraded to look like a real TCP read
  play       simulator v5 (r13.play_one, fill 0.5, rule learned11 for the ML, A1 for the pool): arms
               ctrl      r11c unchanged
               <v>_sim   TCP-aware planner v in {zero, clean, aug}, SimTCP source (what a simulator test would see)
               <v>_deg   the same planner with the estimate degraded (stress test of the sim-to-real gap)
               pool_<c>  R13's pool under A1 (for claim13's tests)
  score      means, paired differences to ctrl, claim13's simulator target per variant, and the acceptance rule
  validate   sim estimate vs real TCP_INFO from a realplayer13 development pilot (logs of segment server), writes the
             fitted degradation (degrade_fit.json) that `train --variant aug` and the `_deg` arms then use

--dry   : at most 5 development windows per stage (5 rp9 windows to play, 5 TRAIN windows for a toy training);
          writes under results_tcpinfo_planner/dry/ and measures the timings the --full estimate uses.
--full  : prints the estimated runtime and the exact detached command; add --go to actually run (the command does).
Development data only: r13.DEV_SPLITS (rp9 = the burned RP9 week, dev6, devcheck); TRAIN positions of the parity
recipe (never TRAIN-select 8000..9999). Nothing sealed is read; the main checkout is only imported from.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
MAIN = Path(os.environ.get("TCPPLAN_REPO", "/home/user/fc-abr"))        # read-only: code, models and windows
PIPE = MAIN / "pipeline"
for p in (str(MAIN / "abr_v2" / "src"), str(PIPE), str(HERE)):
    if p in sys.path:
        sys.path.remove(p)
    sys.path.insert(0, p)

RES = HERE / "results_tcpinfo_planner"
DRY_N = 5
TRAIN_SPLIT = "train6"
PARITY_TRAIN = [(0, 8000), (10000, 27200)]       # ttp8_train 'parity' recipe positions; 8000..9999 never used
PARITY_VAL = (27200, 30000)
FULL = {"train_windows": 4000, "val_windows": 400, "epochs": 6, "play_splits": ["rp9"]}   # dev6/devcheck: see CACHES
SHOW = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "startup_s", "bitrate_mbps", "ssim_db", "p1203", "abandons")
KEY_METRICS = ("qoe_lin", "rebuffer_s", "stall_count", "longest_stall_s", "stalled", "p1203", "bitrate_mbps", "ssim_db")
VARIANTS = ("clean", "aug")
_S: dict[str, Any] = {}


def say(*a: Any) -> None:
    print(*a, flush=True)


# ------------------------------------------------------------------------------------------------ helpers
def ttp8_path(k: int) -> Path:
    return PIPE / "p8_models" / f"ttp8_parity_s{5 + k}.npz"


def net_path(out: Path, variant: str, k: int) -> Path:
    return out / "nets" / f"ttp_tcp_{variant}_s{k}.npz"


def degrade_cfg() -> Any:
    from tcpplan_core import DegradeCfg
    f = RES / "degrade_fit.json"
    if f.exists():
        return DegradeCfg(**json.loads(f.read_text()))
    return DegradeCfg()


def train_positions(n_tr: int, n_va: int) -> tuple[list[int], list[int]]:
    pool = [q for lo, hi in PARITY_TRAIN for q in range(lo, hi)]
    assert not set(pool) & set(range(8000, 10000))
    return pool[:n_tr], list(range(PARITY_VAL[0], PARITY_VAL[0] + n_va))


CACHES = {"rp9": "windows6_rp9.npz", "dev6": "windows6_dev6.npz", "devcheck": "windows6_devcheck.npz"}


def have_split(sp: str) -> bool:
    """dev6 / devcheck need their window caches (not on the machine that wrote this script: rebuild with puffer6)."""
    return (MAIN / "datasets" / "puffer" / CACHES[sp]).exists()


def play_positions(split: str, dry: bool) -> list[int]:
    import r13
    n = r13.n_windows(split)
    if dry:                  # 5 windows at the 5/10/15/20/25th percentile of mean capacity: where decisions matter
        import numpy as np
        cap = np.load(MAIN / "datasets" / "puffer" / CACHES[split])["cap"][:n].mean(axis=1)
        order = np.argsort(cap)
        return sorted(int(order[int(q * (n - 1))]) for q in (0.05, 0.10, 0.15, 0.20, 0.25))[:DRY_N]
    return list(range(n))


# ------------------------------------------------------------------------------------------------ arms
def arm_table(dry: bool, seeds: list[int], pool: bool) -> dict[str, dict[str, Any]]:
    """label -> {variant, source, seed}; variant 'ctrl' = r11c, 'pool' = a comparator."""
    t: dict[str, dict[str, Any]] = {}
    for k in seeds:
        t[f"ctrl_s{k}"] = {"variant": "ctrl", "src": "sim", "seed": k}
        if dry:
            t[f"zero_sim_s{k}"] = {"variant": "zero", "src": "sim", "seed": k}
            t[f"rand_sim_s{k}"] = {"variant": "rand", "src": "sim", "seed": k}      # wiring probe: random TCP weights
            t[f"rand_deg_s{k}"] = {"variant": "rand", "src": "deg", "seed": k}
        for v in VARIANTS:
            for src in ("sim", "deg"):
                t[f"{v}_{src}_s{k}"] = {"variant": v, "src": src, "seed": k}
    if pool:
        import specs13
        for c in specs13.POOL:
            t[f"pool_{c}"] = {"variant": "pool", "src": "sim", "comp": c}
    return t


def build_arm(a: dict[str, Any], out: Path) -> Any:
    import cand13
    import specs13
    from tcpplan_core import load_ttp, upgrade
    if a["variant"] == "pool":
        return specs13.build(specs13.pool()[a["comp"]])
    pol = specs13.build(cand13.specs("r11c")[f"ml_s{a['seed']}"])
    if a["variant"] == "ctrl":
        return pol
    return upgrade(pol, load_ttp(str(net_path(out, a["variant"], a["seed"]))))


def _init(split: str, pos: list[int], arms: dict[str, dict[str, Any]], out: str, cfg_json: str) -> None:
    import torch

    import r13
    import specs13
    from tcpplan_core import DegradeCfg
    torch.set_num_threads(1)
    o = Path(out)
    _S.update(wins=r13.r9.windows(split, pos), pols={k: build_arm(a, o) for k, a in arms.items()}, arms=arms,
              tcp=specs13.tcp_stats(), cfg=DegradeCfg(**json.loads(cfg_json)), pos=pos)


def _one(j: int) -> dict[str, Any]:
    import r13
    from abr.config import Config
    from abr.policy.fugu13 import SimTCP
    from tcpplan_core import DegradedTCP, needs_tcp
    w, lad, tcp = _S["wins"][j], Config().ladder, _S["tcp"]
    m, secs = {}, {}
    for k, pol in _S["pols"].items():
        a = _S["arms"][k]
        t0 = time.perf_counter()
        pl = needs_tcp(pol)
        if pl is not None:                       # the TCP-aware planner: bind a source for THIS window
            src: Any = SimTCP(w, lad, tcp["cwnd_over_bdp"], tcp["inflight_over_cwnd"])
            if a["src"] == "deg":
                src = DegradedTCP(src, _S["cfg"], seed=1000 * _S["pos"][j] + a["seed"])
            pl.bind(src)
        m[k] = r13.play_one(pol, w, tcp)         # binds Fugu's SimTCP itself where needed; the planner is bound above
        secs[k] = time.perf_counter() - t0
    return {"j": j, "name": w.name, "m": m, "secs": secs}


def done_windows(path: Path) -> set[int]:
    if not path.exists():
        return set()
    return {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()}


def play(split: str, pos: list[int], arms: dict[str, dict[str, Any]], out: Path, workers: int) -> None:
    import r13
    if split not in r13.DEV_SPLITS:
        raise SystemExit(f"development splits only ({r13.DEV_SPLITS}), not {split!r}")
    d = out / split
    d.mkdir(parents=True, exist_ok=True)
    (d / "positions.json").write_text(json.dumps(pos))
    done = {k: done_windows(d / f"{k}.jsonl") for k in arms}
    todo = [j for j, i in enumerate(pos) if any(i not in done[k] for k in arms)]
    sl = os.environ.get("R14_SLICE")   # "k/N": this process plays only every N-th pending window from k (parallel runners)
    if sl:
        k_, n_ = (int(x) for x in sl.split("/"))
        todo = todo[k_::n_]
        say(f"[play {split}] slice {sl}: {len(todo)} pending windows for this process")
    if not todo:
        say(f"[play {split}] every arm complete on {len(pos)} windows")
        return
    missing = {k: a for k, a in arms.items() if any(pos[j] not in done[k] for j in todo)}
    fhs = {k: (d / f"{k}.jsonl").open("a") for k in missing}
    tfh = (d / "timing.jsonl").open("a")
    cfg = json.dumps(__import__("dataclasses").asdict(degrade_cfg()))
    t_start = time.time()
    try:
        with ProcessPoolExecutor(workers, initializer=_init, initargs=(split, pos, missing, str(out), cfg)) as ex:
            for n, r in enumerate(ex.map(_one, todo, chunksize=1), 1):
                i = pos[r["j"]]
                for k in missing:
                    if i not in done[k]:
                        fhs[k].write(json.dumps({"i": i, "name": r["name"], "m": r["m"][k]}) + "\n")
                        fhs[k].flush()
                        done[k].add(i)
                tfh.write(json.dumps({"i": i, "secs": r["secs"]}) + "\n")
                tfh.flush()
                el = time.time() - t_start
                say(f"[play {split}] window {i} ({n}/{len(todo)}) {el:.0f} s, eta {el / n * (len(todo) - n):.0f} s")
    finally:
        for fh in fhs.values():
            fh.close()
        tfh.close()


# ------------------------------------------------------------------------------------------------ prepare / train
def stage_prepare(out: Path, seeds: list[int]) -> None:
    from tcpplan_core import save_npz, zero_init_from_ttp8
    (out / "nets").mkdir(parents=True, exist_ok=True)
    for k in seeds:
        p = net_path(out, "zero", k)
        if not p.exists():
            save_npz(p, zero_init_from_ttp8(ttp8_path(k)))
        pr = net_path(out, "rand", k)
        if not pr.exists() and out.name == "dry":                  # wiring probe, dry run only
            import numpy as np
            from tcpplan_core import N_BLK, N_HIST
            d = {a: b for a, b in np.load(p).items()}
            rg = np.random.default_rng(3 + k)
            for i in range(int(d["n_steps"])):
                d[f"w{i}_0"][N_HIST:N_HIST + N_BLK] = rg.normal(0, 0.6, (N_BLK, d[f"w{i}_0"].shape[1]))
            save_npz(pr, d)
    say(f"[prepare] zero-initialised TCP-aware TTPs for seeds {seeds}: {net_path(out, 'zero', seeds[0]).parent}")


def stage_train(out: Path, seeds: list[int], n_tr: int, n_va: int, epochs: int, workers: int) -> dict[str, Any]:
    import numpy as np

    from tcpplan_core import finetune, gen_examples, save_npz
    tr_pos, va_pos = train_positions(n_tr, n_va)
    cache = out / "examples.npz"
    t0 = time.time()
    if cache.exists():
        z = np.load(cache)
        tr = {k[3:]: z[k] for k in z.files if k.startswith("tr_")}
        va = {k[3:]: z[k] for k in z.files if k.startswith("va_")}
        say(f"[train] rollouts from cache {cache} ({len(tr['y'])} train / {len(va['y'])} val examples)")
    else:
        say(f"[train] rollouts on {len(tr_pos)} train + {len(va_pos)} validation {TRAIN_SPLIT} windows "
            f"(3 behaviours each, SimTCP bound), {workers} workers")
        tr = gen_examples(TRAIN_SPLIT, tr_pos, workers)
        va = gen_examples(TRAIN_SPLIT, va_pos, workers)
        np.savez(cache, **{f"tr_{k}": v for k, v in tr.items()}, **{f"va_{k}": v for k, v in va.items()})
    gen_s = time.time() - t0
    report: dict[str, Any] = {"n_train_windows": len(tr_pos), "n_val_windows": len(va_pos), "n_train": int(len(tr["y"])),
                              "n_val": int(len(va["y"])), "gen_seconds": gen_s, "epochs": epochs, "nets": {}}
    cfg = degrade_cfg()
    report["degrade_cfg"] = __import__("dataclasses").asdict(cfg)
    stage_prepare(out, seeds)
    for v in VARIANTS:
        for k in seeds:
            p = net_path(out, v, k)
            if p.exists():
                continue
            t1 = time.time()
            say(f"[train] {v} seed {k}")
            d0 = {a: b for a, b in np.load(net_path(out, "zero", k)).items()}
            d, rep = finetune(d0, tr, va, cfg if v == "aug" else None, epochs, seed=1400 + k, log=say)
            save_npz(p, d)
            report["nets"][f"{v}_s{k}"] = {**rep, "seconds": time.time() - t1}
    old = out / "train_report.json"
    if old.exists() and not report["nets"]:                  # everything was trained by an earlier (resumed) run
        return json.loads(old.read_text())
    (out / "train_report.json").write_text(json.dumps(report, indent=1, default=float))
    say(f"[train] done; report {out / 'train_report.json'}")
    return report


# ------------------------------------------------------------------------------------------------ marginals / selftest
def stage_marginals(out: Path) -> dict[str, Any]:
    """SimTCP's raw fields on the rollouts vs the REAL moments of Puffer TRAIN stored in fugu_ttp.json (the TTP's
    input normalisation, computed over 2022-01 sends) and tcp_stats.json (medians)."""
    import numpy as np
    z = np.load(out / "examples.npz")
    raw = z["tr_raw"][:, :5]
    nets = json.loads((PIPE / "p13" / "fugu_ttp.json").read_text())["nets"]
    m = np.median(np.asarray(nets[0]["obs_mean"]).reshape(-1)[:56].reshape(8, 7), axis=0)   # per past chunk: 7 fields
    s = np.median(np.asarray(nets[0]["obs_std"]).reshape(-1)[:56].reshape(8, 7), axis=0)    # (median over the 8 slots)
    st = json.loads((PIPE / "p13" / "tcp_stats.json").read_text())["detail"]
    names = ["rate pkts/s", "cwnd", "in_flight", "min_rtt s", "rtt s"]
    res: dict[str, Any] = {"n": int(len(raw)), "fields": {}}
    say(f"[marginals] SimTCP on {len(raw)} rollout decisions (TRAIN windows) vs Puffer TRAIN real (2022-01 sends)")
    say(f"  {'field':12s} {'sim mean':>10s} {'real mean':>10s} {'ratio':>6s} | {'sim std':>10s} {'real std':>10s} {'ratio':>6s}")
    for j, nme in enumerate(names):
        sm, ss = float(raw[:, j].mean()), float(raw[:, j].std())
        res["fields"][nme] = {"sim_mean": sm, "real_mean": float(m[j]), "sim_std": ss, "real_std": float(s[j])}
        say(f"  {nme:12s} {sm:10.3f} {m[j]:10.3f} {sm / m[j]:6.2f} | {ss:10.3f} {s[j]:10.3f} {ss / s[j]:6.2f}")
    res["cwnd_median_sim"], res["cwnd_median_real"] = float(np.median(raw[:, 1])), float(st["cwnd_median"])
    res["rtt_over_minrtt_median_sim"] = float(np.median(raw[:, 4] / np.maximum(raw[:, 3], 1e-6)))
    res["rtt_over_minrtt_median_real"] = float(st["rtt_over_minrtt_median"])
    res["inflight_zero_share_sim"] = float(np.mean(raw[:, 2] <= 0))
    res["inflight_zero_share_real"] = float(st["inflight_zero_share"])
    say(f"  cwnd median sim {res['cwnd_median_sim']:.0f} vs real {res['cwnd_median_real']:.0f} (sim cwnd = 4.5 x BDP "
        f"BY CONSTRUCTION from this very statistic: circular, not a validation)")
    say(f"  rtt/min_rtt median sim {res['rtt_over_minrtt_median_sim']:.3f} vs real {res['rtt_over_minrtt_median_real']:.3f}")
    say(f"  in_flight==0 share sim {res['inflight_zero_share_sim']:.3f} vs real {res['inflight_zero_share_real']:.3f} "
        f"(also by construction: ratio 0)")
    say("  Reading: rate/min_rtt/rtt are the non-circular rows; real means are over ALL Puffer sends (every connection "
        "type, bitrates and policies), the rollouts over the filtered window pool: compare orders of magnitude, "
        "not decimals.")
    (out / "marginals.json").write_text(json.dumps(res, indent=1))
    return res


def stage_selftest(out: Path, wins: list[Any]) -> dict[str, Any]:
    """The validator on SYNTHETIC rows: sim estimate at made-up request times, 'real' = sim degraded with a known
    config. It must recover the injected bias, sigmas and lag. (Plumbing test; it validates nothing about TCP.)"""
    import numpy as np

    import specs13
    from abr.config import Config
    from tcpplan_core import (DegradeCfg, compare_sim_to_real, degrade_arrays, fit_degrade, sim_at_real_times,
                              validated)
    truth = DegradeCfg(rate_bias=0.18, rate_sigma=0.40, rate_prev_mix=0.3, cwnd_sigma=0.7, rtt_sigma=0.15,
                       p_inflight_zero=0.95)
    lad, tcps, rng = Config().ladder, specs13.tcp_stats(), np.random.default_rng(5)
    real, sim = [], []
    for w in wins:
        send = [k * 4.004 + float(rng.uniform(0, 0.3)) for k in range(49)]
        t_dec = [0.0] + [s - 0.05 for s in send[1:]]
        s5 = sim_at_real_times(w, lad, tcps, send, t_dec)
        for k in range(len(s5)):
            raw = np.array([[*s5[k], *s5[max(k - 1, 0)], *s5[max(k - 2, 0)]]])
            r = degrade_arrays(raw, truth, rng)[0, :5]
            real.append(tuple(float(x) for x in r))
            sim.append(s5[k])
    # the lag regression needs consecutive rows of ONE session: compare per session, pool the log ratios
    cmp = compare_sim_to_real(real, sim)
    cmp["rate_weight_on_current"] = float(np.mean([compare_sim_to_real(real[i:i + 49], sim[i:i + 49])
                                                   .get("rate_weight_on_current", np.nan)
                                                   for i in range(0, len(real), 49)]))
    fit = fit_degrade(cmp, "selftest")
    say("[selftest] injected vs recovered (synthetic rows, "
        f"{len(real)} segments over {len(wins)} windows):")
    for f in ("rate_bias", "rate_sigma", "rate_prev_mix", "cwnd_sigma", "rtt_sigma", "p_inflight_zero"):
        say(f"  {f:16s} injected {getattr(truth, f):7.3f}   recovered {getattr(fit, f):7.3f}")
    v = validated(cmp)
    say(f"[selftest] acceptance rule applied to the synthetic rows (rate bias x1.2 and the default rtt x1.48 injected): "
        f"{v['checks']} -> all={v['all']}")
    (out / "selftest.json").write_text(json.dumps({"truth": __import__("dataclasses").asdict(truth),
                                                   "fit": __import__("dataclasses").asdict(fit), "cmp": cmp,
                                                   "validated": v}, indent=1, default=float))
    return {"truth": truth, "fit": fit}


def stage_validate_pilot(path: Path, out: Path, split: str = "rp9", nets_dir: Path | None = None) -> dict[str, Any]:
    """Real TCP_INFO (segment server, realplayer13 pilot logs) vs SimTCP evaluated at the session's own request and
    decision times on the same window's trace: field-wise log ratios, the fitted degradation (``degrade_fit.json``,
    read by the aug nets and the _deg arms) and the acceptance rule. Then, if nets exist, the OFFLINE test: the
    cross-entropy of the zero-init (= r11c's TTP) and the tuned TCP-aware TTPs on the pilot's real downloads."""
    import gzip
    from dataclasses import asdict

    import numpy as np

    import r13
    import specs13
    from abr.config import Config
    from tcpplan_core import (compare_sim_to_real, fit_degrade, fugu5_of as fugu5, offline_report, real_examples,
                              sim_at_real_times, validated)
    lad, tcps = Config().ladder, specs13.tcp_stats()
    idx, logs = [], []
    with gzip.open(path, "rt") as fh:
        for line in fh:
            e = json.loads(line)
            idx.append(e["i"])
            logs.append(e["logs"])
    wins = {i: w for i, w in zip(idx, r13.r9.windows(split, idx), strict=True)}
    real_all, sim_all, per_session, exs = [], [], [], []
    for i, lg in zip(idx, logs):
        for slot, rec in lg.items():
            ps = {int(r["k"]): r for r in rec["log"]}
            sv = {int(r["seg"]): r["tcp"] for r in rec["server"] if r.get("tcp")}
            ks = sorted(k for k in ps if k in sv)
            if len(ks) < 8:
                continue
            send = [float(ps[k]["request_t"]) for k in range(ks[-1] + 1) if k in ps]
            t_dec = [0.0] + [float(ps[k - 1]["end_t"]) for k in range(1, ks[-1] + 1) if k in ps and k - 1 in ps]
            if len(send) != len(t_dec) or len(send) != ks[-1] + 1:
                continue
            sim = sim_at_real_times(wins[i], lad, tcps, send, t_dec)
            r5 = [fugu5(sv[k]) for k in ks]
            s5 = [sim[k] for k in ks]
            real_all += r5
            sim_all += s5
            per_session.append((r5, s5))
            exs.append(real_examples(rec["log"], rec["server"], lad))
    if len(real_all) < 100:
        raise SystemExit(f"only {len(real_all)} paired segments in {path}: the pilot needs >= 100")
    cmp = compare_sim_to_real(real_all, sim_all)
    ws = [compare_sim_to_real(r, s).get("rate_weight_on_current") for r, s in per_session if len(r) > 6]
    cmp["rate_weight_on_current"] = float(np.nanmedian([x for x in ws if x is not None]))
    fit = fit_degrade(cmp, str(path))
    v = validated(cmp)
    res: dict[str, Any] = {"pilot": str(path), "n_sessions": len(per_session), "cmp": cmp, "validated": v,
                           "fit": asdict(fit)}
    say(f"[validate] {len(per_session)} sessions, {cmp['n']} paired segments")
    for f in ("rate", "cwnd", "min_rtt", "rtt"):
        c = cmp[f]
        say(f"  {f:8s} real/sim median ratio {c['median_ratio']:.2f}  robust sigma(log) {c['robust_sigma']:.2f}  "
            f"p10..p90 of log ratio [{c['p10']:+.2f}, {c['p90']:+.2f}]")
    say(f"  in_flight==0 share real {cmp['in_flight']['real_zero_share']:.3f} sim {cmp['in_flight']['sim_zero_share']:.3f}; "
        f"rate rank correlation {cmp['rate_rank_corr']:.2f}; weight of the current estimate in the real rate "
        f"{cmp['rate_weight_on_current']:.2f}")
    say(f"  acceptance rule {v['checks']} -> {'ACCEPTED as a stand-in for real TCP_INFO' if v['all'] else 'NOT accepted'}")
    nets_dir = nets_dir or out / "nets"
    ex = {k: np.concatenate([e[k] for e in exs if len(e["y"])]) for k in exs[0]} if any(len(e["y"]) for e in exs) else None
    if ex is not None and nets_dir.exists():
        lay = {}
        for v_ in ("zero", *VARIANTS):
            f = nets_dir / f"ttp_tcp_{v_}_s0.npz"
            if f.exists():
                lay[v_] = {a: b for a, b in np.load(f).items()}
        res["offline"] = offline_report(ex, lay)
        say(f"  offline, on {len(ex['y'])} real (decision, step) examples: cross-entropy and predicted/actual time "
            f"(top size third)")
        for k, o in res["offline"].items():
            say(f"    {k:6s} CE {o['ce_mean_over_steps']:.4f}  pred/actual {o['pred_over_actual_time_top_third']:.3f}")
    out.mkdir(parents=True, exist_ok=True)
    (out / "degrade_fit.json").write_text(json.dumps(asdict(fit)))
    (out / "validation_pilot.json").write_text(json.dumps(res, indent=1, default=float))
    say(f"[validate] wrote {out / 'degrade_fit.json'} and validation_pilot.json")
    return res


def write_synthetic_pilot(path: Path, wins: list[Any], idx: list[int]) -> None:
    """A STUB pilot log in the exact realplayer13 format (`<tag>.jsonl.logs.jsonl.gz`: per window i, per slot a player
    `log`, the segment server's `server` records with `tcp`), made from the simulator's estimate degraded by a known
    config. It only exercises the parser, the validator and the offline test end to end."""
    import gzip
    from dataclasses import asdict

    import numpy as np

    import specs13
    from abr.config import Config
    from tcpplan_core import DegradeCfg, degrade_arrays, sim_at_real_times
    truth = DegradeCfg(rate_bias=-0.35, rate_sigma=0.45, rate_prev_mix=0.3, cwnd_sigma=0.7, rtt_sigma=0.15,
                       rtt_bias=0.39, p_inflight_zero=0.95)
    lad, tcps, rng = Config().ladder, specs13.tcp_stats(), np.random.default_rng(11)
    with gzip.open(path, "wt") as fh:
        for i, w in zip(idx, wins):
            send = [k * 4.004 + float(rng.uniform(0, 0.3)) for k in range(49)]
            s5 = sim_at_real_times(w, lad, tcps, send, [0.0] + [t - 0.05 for t in send[1:]])
            log, server = [], []
            for k in range(49):
                rung = int(rng.integers(2, 7))
                kbit = float(lad.real_sizes[rung][k % len(lad.real_sizes[rung])])
                rate_kbps = max(s5[k][0] * 1500 * 8 / 1000.0 * float(np.exp(rng.normal(-0.3, 0.3))), 200.0)
                fetch = kbit / rate_kbps + 0.08
                log.append({"k": k, "decided": rung, "rung": rung, "bytes": int(kbit * 1000 / 8), "fetch_s": fetch,
                            "final_s": fetch, "ttfb_s": 0.08, "abandoned": False, "request_t": send[k],
                            "end_t": send[k] + fetch, "buffer_before_s": 8.0})
                raw = np.array([[*s5[k], *s5[max(k - 1, 0)], *s5[max(k - 2, 0)]]])
                r = degrade_arrays(raw, truth, rng)[0, :5]
                server.append({"rung": rung, "seg": k, "arrival": send[k], "bytes": int(kbit * 1000 / 8),
                               "hung_up": False, "tcp": {"cwnd": float(r[1]), "in_flight": float(r[2]),
                                                         "min_rtt_us": float(r[3] * 1e6), "rtt_us": float(r[4] * 1e6),
                                                         "delivery_rate_Bps": float(r[0] * 1500), "bytes_acked": 0.0}})
            fh.write(json.dumps({"i": i, "logs": {"ml": {"log": log, "server": server}}}) + "\n")
    path.with_suffix(".truth.json").write_text(json.dumps(asdict(truth)))


# ------------------------------------------------------------------------------------------------ score
def load_rows(split: str, out: Path, labels: list[str]) -> list[dict[str, Any]]:
    d = out / split
    pos = json.loads((d / "positions.json").read_text())
    rows: dict[int, dict[str, Any]] = {i: {"name": None, "m": {}} for i in pos}
    for lab in labels:
        p = d / f"{lab}.jsonl"
        if not p.exists():
            raise SystemExit(f"{lab}: no rows at {p}")
        got = {}
        for e in (json.loads(x) for x in p.read_text().splitlines() if x.strip()):
            got[e["i"]] = e
        miss = [i for i in pos if i not in got]
        if miss:
            raise SystemExit(f"{lab}: {len(miss)} of {len(pos)} windows missing")
        for i in pos:
            rows[i]["name"] = got[i]["name"]
            rows[i]["m"][lab] = got[i]["m"]
    return [rows[i] for i in pos]


def stage_score(split: str, out: Path, seeds: list[int], full_target: bool) -> dict[str, Any]:
    import numpy as np

    import claim13
    import specs13
    arms = arm_table(True, seeds, pool=full_target)
    labels = [k for k in arms if not k.startswith(("zero", "rand"))]
    rows = load_rows(split, out, labels)
    n = len(rows)
    say(f"[score] {split}: {n} windows, {len(labels)} arms")
    say(f"{'arm':20s} " + " ".join(f"{m:>11s}" for m in SHOW))
    means = {lab: {m: float(np.mean([r['m'][lab][m] for r in rows])) for m in SHOW} for lab in labels}
    for lab in labels:
        say(f"{lab:20s} " + " ".join(f"{means[lab][m]:11.4f}" for m in SHOW))
    res: dict[str, Any] = {"split": split, "n": n, "means": means, "paired_vs_ctrl": {}}
    say("\npaired difference to ctrl (variant - r11c, same seeds and windows; positive = better), mean over windows:")
    for v in ("clean_sim", "clean_deg", "aug_sim", "aug_deg"):
        d = {}
        for m in KEY_METRICS:
            sign = 1.0 if claim13.HIGHER.get(m) else -1.0
            a = np.mean([[r["m"][f"{v}_s{k}"][m] for r in rows] for k in seeds], axis=0)
            b = np.mean([[r["m"][f"ctrl_s{k}"][m] for r in rows] for k in seeds], axis=0)
            d[m] = float(sign * (a - b).mean())
        res["paired_vs_ctrl"][v] = d
        say(f"  {v:10s} " + " ".join(f"{m}={d[m]:+.4f}" for m in KEY_METRICS))
    if full_target and len(seeds) == 5:
        pool = {c: f"pool_{c}" for c in specs13.POOL}
        res["target"] = {}
        say("\nclaim13 simulator target per variant (units mean + s0..s4; descriptive here, alpha 0.05):")
        tt: dict[str, Any] = {}
        for v in ("ctrl", "clean_sim", "clean_deg", "aug_sim", "aug_deg"):
            t = claim13.sim_target(rows, [f"{v}_s{k}" for k in range(5)], pool, claim13.SEED_DECIDE)
            tt[v] = t
            say(f"  {v:10s} {t['passed']} of {t['of']}")
            res["target"][v] = {"passed": t["passed"], "of": t["of"]}
        res["acceptance"] = acceptance(tt)
        say("\nacceptance rule (brief section 4, on this split):")
        for v, a in res["acceptance"].items():
            say(f"  {v:10s} lost tests {a['lost']}  gained {len(a['gained'])}  weakest-10 mean p {a['weak_p_ctrl']:.4f} -> "
                f"{a['weak_p_var']:.4f}  => {'ACCEPT' if a['accept'] else 'REJECT'} on {split}")
    (out / split / "score.json").write_text(json.dumps(res, indent=1))
    say(f"[score] written {out / split / 'score.json'}")
    return res


def acceptance(tt: dict[str, Any]) -> dict[str, Any]:
    """A variant is acceptable on a split if it loses no test (any unit, any comparator) that ctrl passes and the
    10 weakest tests of ctrl (highest p among passes) do not get worse on average (lower p = stronger)."""
    def flat(t: dict[str, Any]) -> dict[str, dict[str, Any]]:
        return {f"{u}|{c}|{m}": x for u, uu in t["units"].items() for c, cc in uu["comparators"].items()
                for m, x in cc["tests"].items()}
    base = flat(tt["ctrl"])
    weak = sorted((k for k, x in base.items() if x["pass"]), key=lambda k: -base[k]["p"])[:10]
    out = {}
    for v, t in tt.items():
        if v == "ctrl":
            continue
        f = flat(t)
        lost = [k for k in base if base[k]["pass"] and not f[k]["pass"]]
        gained = [k for k in base if not base[k]["pass"] and f[k]["pass"]]
        wc = sum(base[k]["p"] for k in weak) / max(1, len(weak))
        wv = sum(f[k]["p"] for k in weak) / max(1, len(weak))
        out[v] = {"lost": lost, "gained": gained, "weak_p_ctrl": wc, "weak_p_var": wv,
                  "accept": not lost and wv <= wc}
    return out


# ------------------------------------------------------------------------------------------------ estimate / main
def bench_ft() -> float:
    """Seconds per (example, epoch) of one 43-64-64-21 network on this machine, a 40-minibatch measurement; x1.5 for the
    feature building and degradation around it."""
    import torch
    torch.set_num_threads(1)
    m = torch.nn.Sequential(torch.nn.Linear(43, 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(),
                            torch.nn.Linear(64, 21))
    opt = torch.optim.Adam(m.parameters(), 3e-4)
    x, y = torch.randn(512, 43), torch.randint(0, 21, (512,))
    t0 = time.perf_counter()
    for _ in range(40):
        loss = torch.nn.functional.cross_entropy(m(x), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
    return 1.5 * (time.perf_counter() - t0) / (40 * 512)


def estimate(split_sizes: dict[str, int], out: Path, workers: int) -> dict[str, float]:
    """Wall-time estimate of the full run from the dry run's measured timings (timing_dry.json)."""
    f = RES / "timing_dry.json"
    if not f.exists():
        say("no dry timing yet: run --dry first")
        return {}
    t = json.loads(f.read_text())
    arms = arm_table(False, [0, 1, 2, 3, 4], pool=True)
    per_win = 0.0
    for k, a in arms.items():
        kind = "ctrl" if a["variant"] in ("ctrl",) else ("pool" if a["variant"] == "pool" else "tcp")
        per_win += t["sec_per_window_arm"][kind]
    n_play = sum(split_sizes.values())
    play_h = per_win * n_play / workers / 3600
    gen_h = t["gen_sec_per_window"] * (FULL["train_windows"] + FULL["val_windows"]) / workers / 3600
    ft_h = bench_ft() * t["ex_per_window"] * FULL["train_windows"] * FULL["epochs"] * 2 * 5 / 3600
    say(f"estimated full run ({workers} workers): rollouts {gen_h:.1f} h + fine-tuning {ft_h:.1f} h (single process, "
        f"10 networks x 8 steps, per-step examples = 1/8 of the total) + play {play_h:.1f} h ({n_play} windows x {len(arms)} arms, {per_win:.1f} s/window)")
    tot = gen_h + ft_h + play_h
    say(f"  total about {tot:.1f} h wall; pilot validation separately: browser, ~1.5 h per 40 windows (see the .md)")
    return {"gen_h": gen_h, "ft_h": ft_h, "play_h": play_h, "total_h": tot}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry", action="store_true", help=f"at most {DRY_N} development windows per stage (works now)")
    ap.add_argument("--full", action="store_true", help="print the estimated runtime and the detached command")
    ap.add_argument("--go", action="store_true", help="with --full: actually run every stage (the detached command)")
    ap.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS", "3")))
    ap.add_argument("--validate-pilot", default="", help="a realplayer13 pilot .jsonl.logs.jsonl.gz with server TCP_INFO")
    ap.add_argument("--splits", default=",".join(FULL["play_splits"]))
    a = ap.parse_args()
    if a.validate_pilot:
        stage_validate_pilot(Path(a.validate_pilot), RES, nets_dir=RES / "nets")
        return
    sizes = {"rp9": 3000, "dev6": 1500, "devcheck": 1500}
    splits = [s for s in a.splits.split(",") if s]
    for sp in list(splits):
        if not have_split(sp):
            say(f"[note] split {sp}: window cache {CACHES[sp]} is missing here; skipped (rebuild it, then rerun the same line)")
            splits.remove(sp)
    if a.full and not a.go:
        say(f"[full] splits {splits}: {sum(sizes[s] for s in splits)} windows; train {FULL['train_windows']} + "
            f"{FULL['val_windows']} {TRAIN_SPLIT} windows, {FULL['epochs']} epochs")
        estimate({s: sizes[s] for s in splits}, RES, a.workers)
        say("detached launch (resumable: rerun the same line after any kill):")
        say(f"  cd /home/user/fc-abr/abr_v2 && nohup setsid python /home/user/fc-abr-r14/pipeline/r14/exp_tcpinfo_planner.py --full --go "
            f"--workers {a.workers} --splits {','.join(splits)} > /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner_full.log 2>&1 &")
        say("  watch: tail -f /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner_full.log")
        say("  order of evidence: run the browser capture pilot FIRST (--validate-pilot <logs>), so that the aug nets and "
            "the _deg arms use the fitted degradation instead of the placeholder.")
        return
    if not (a.dry or (a.full and a.go)):
        ap.error("choose --dry, --full or --validate-pilot")
    seeds = [0] if a.dry else [0, 1, 2, 3, 4]
    out = RES / "dry" if a.dry else RES
    out.mkdir(parents=True, exist_ok=True)
    import r13
    t_all = time.time()
    say(f"[exp_tcpinfo_planner] {'DRY' if a.dry else 'FULL'}: seeds {seeds}, out {out}, code/inputs from {MAIN}")
    n_tr, n_va, ep = (4, 1, 2) if a.dry else (FULL["train_windows"], FULL["val_windows"], FULL["epochs"])
    tr: dict[str, Any] = {}
    if os.environ.get("R14_PLAY_ONLY"):   # parallel runners: the nets were trained elsewhere and committed
        missing_nets = [str(net_path(out, v, k)) for v in VARIANTS for k in seeds if not net_path(out, v, k).exists()]
        if missing_nets:
            raise SystemExit(f"R14_PLAY_ONLY: nets missing: {missing_nets[:3]}...")
        say("[play-only] prepare/train/marginals skipped (nets present)")
    else:
        stage_prepare(out, seeds)
        # toy / full training
        ex_cache = out / "examples.npz"
        tr = stage_train(out, seeds, n_tr, n_va, ep, a.workers)
        stage_marginals(out)
        if os.environ.get("R14_TRAIN_ONLY"):
            say("[train-only] nets and marginals written; play skipped")
            return
    play_splits = ["rp9"] if a.dry else splits
    timing: dict[str, Any] = {}
    for sp in play_splits:
        pos = play_positions(sp, a.dry)
        if a.dry:
            wins = r13.r9.windows(sp, pos)
            stage_selftest(out, wins)
            syn = out / "synthetic_pilot.jsonl.logs.jsonl.gz"
            write_synthetic_pilot(syn, wins, pos)
            say("[selftest] end-to-end on a SYNTHETIC realplayer13-format pilot log (truth: rate x0.70, rtt x1.48, "
                "cwnd sigma 0.7):")
            stage_validate_pilot(syn, out, nets_dir=out / "nets")
        arms = arm_table(a.dry, seeds, pool=not a.dry or True)
        play(sp, pos, arms, out, a.workers)
        if a.dry:
            parity_check(sp, out)
            tm = [json.loads(x) for x in (out / sp / "timing.jsonl").read_text().splitlines() if x.strip()]
            agg: dict[str, list[float]] = {"ctrl": [], "tcp": [], "pool": []}
            for r in tm:
                for k, s in r["secs"].items():
                    agg["ctrl" if k.startswith("ctrl") else "pool" if k.startswith("pool") else "tcp"].append(s)
            timing["sec_per_window_arm"] = {k: float(sum(v) / max(1, len(v))) for k, v in agg.items()}
        if os.environ.get("R14_SLICE"):
            say(f"[play {sp}] slice run: scoring skipped (score after merging the slices)")
        else:
            stage_score(sp, out, seeds, full_target=not a.dry)
    if a.dry:
        n_ex = tr["n_train"] / tr["n_train_windows"]
        ep_s = max(1e-9, sum(v["seconds"] for v in tr["nets"].values())) / max(1, len(tr["nets"])) / \
            max(1, tr["n_train"] * tr["epochs"])
        timing.update(gen_sec_per_window=tr["gen_seconds"] / (tr["n_train_windows"] + tr["n_val_windows"]),
                      ex_per_window=n_ex, ft_sec_per_example_epoch=ep_s)
        RES.mkdir(parents=True, exist_ok=True)
        (RES / "timing_dry.json").write_text(json.dumps(timing, indent=1))
        say(f"[dry] timings stored in {RES / 'timing_dry.json'}")
        estimate({s: sizes[s] for s in FULL["play_splits"]}, RES, a.workers)
    say(f"[exp_tcpinfo_planner] done in {time.time() - t_all:.0f} s")


def parity_check(split: str, out: Path) -> None:
    """zero-init planner (SimTCP source) vs r11c on the same windows: every metric equal."""
    rows = load_rows(split, out, ["ctrl_s0", "zero_sim_s0"])
    worst = 0.0
    for r in rows:
        a, b = r["m"]["ctrl_s0"], r["m"]["zero_sim_s0"]
        for m in a:
            worst = max(worst, abs(a[m] - b[m]) / (abs(a[m]) + 1e-9))
    say(f"[parity] zero-init TCP-aware planner vs r11c seed 0 on {len(rows)} {split} windows: max relative metric "
        f"difference {worst:.2e} -> {'PASS' if worst < 1e-6 else 'FAIL'}")
    probe = load_rows(split, out, ["ctrl_s0", "rand_sim_s0", "rand_deg_s0"])
    diff = lambda x, y: sum(any(abs(r["m"][x][m] - r["m"][y][m]) > 1e-9 for m in r["m"][x]) for r in probe)  # noqa: E731
    say(f"[wiring probe] planner with random TCP weights: {diff('ctrl_s0', 'rand_sim_s0')} of {len(probe)} windows differ "
        f"from r11c (SimTCP source); {diff('rand_sim_s0', 'rand_deg_s0')} differ between SimTCP and degraded SimTCP "
        f"(the TCP block reaches the plan, and the source matters)")
    if worst >= 1e-6:
        raise SystemExit("parity failed: the TCP-aware planner with zero TCP weights must equal r11c")


if __name__ == "__main__":
    main()
