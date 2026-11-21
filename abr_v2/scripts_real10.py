#!/usr/bin/env python3
"""Real-scenario study (REAL_STUDY_PROMPT.md). Runs in CI, where the public datasets can be fetched.

  scenarios          build the 10 scenarios and the split; write evidence/real10/scenarios.{md,json}
  dev <spec.json>    train the ML variants named in the spec on TRAIN recordings (3 seeds each), calibrate
                     on VALIDATION, score every competitor and variant on VALIDATION windows
  test <lock.json>   score the locked ML and every competitor on TEST windows, once

Env: WORKERS (default: all cores)
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path
from typing import Any

import numpy as np
from scipy import stats

from abr.config import Config
from abr.data.real_scenarios import WINDOW_S, build, manifest
from abr.data.real_traces import windows
from abr.data.traces import Trace
from abr.eval.extra_metrics import session_metrics
from abr.eval.simulator import SimConfig, simulate

REPO = Path(__file__).resolve().parent.parent
OUT = Path("evidence/real10")
COMPETITORS = ("dashjs_throughput", "bola", "dashjs_dynamic", "bba0", "hlsjs", "festive", "robustmpc")
DASHJS_STABLE_BUFFER_S = 12.0      # dash.js default stableBufferTime, BOLA's buffer target there
_G: dict[str, Any] = {}


def sha256(path: str | Path) -> str:
    """File digest."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def workers() -> int:
    """Worker processes."""
    return int(os.environ.get("WORKERS", str(os.cpu_count() or 2)))


def competitors() -> dict[str, Any]:
    """The seven real-world competitors with their published defaults (evidence/real10/BASELINES.md)."""
    from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
    from abr.policy.realworld import BBA0Policy, DynamicPolicy, FestivePolicy, HlsJsPolicy
    cfg = Config()
    lad = cfg.ladder
    tp = EWMAPolicy(lad)
    bola = BOLAPolicy(lad, buffer_target_s=DASHJS_STABLE_BUFFER_S)
    pols: dict[str, Any] = {
        "dashjs_throughput": tp, "bola": bola,
        "dashjs_dynamic": DynamicPolicy(lad, bola_target_s=DASHJS_STABLE_BUFFER_S),
        "bba0": BBA0Policy(lad), "hlsjs": HlsJsPolicy(lad), "festive": FestivePolicy(lad),
        "robustmpc": RobustMPCPolicy(lad, horizon=cfg.policy.horizon, mu=16.0),
    }
    return pols


def ml_policy(name: str, spec: dict[str, Any]) -> Any:
    """A risk-controlled ML controller from a spec {"net": path|"emp", "cfg": {...}}."""
    from abr.policy.riskctl import EmpiricalPredictor, NetPredictor, RiskConfig, RiskControlledMPC
    from abr.training.capacity import load_capacity
    use_rtt = spec.get("use_rtt", False)
    pred = EmpiricalPredictor() if spec["net"] == "emp" else NetPredictor(load_capacity(spec["net"])[0], use_rtt)
    return RiskControlledMPC(pred, Config().ladder, replace(RiskConfig(), **spec["cfg"]), name=name)


# --------------------------------------------------------------------------------------- scenarios

def cmd_scenarios() -> None:
    """Build and record the scenarios and the split (no controller runs)."""
    chosen, splits = build(REPO)
    OUT.mkdir(parents=True, exist_ok=True)
    man = manifest(chosen, splits)
    (OUT / "scenarios.json").write_text(json.dumps(man, indent=1))
    lines = ["# The 10 real scenarios (bandwidth-only difficulty; built before any controller ran)\n",
             "| level | scenario | description | recordings | windows | train/val/test windows | outage share "
             "(< 300 kbit/s) | CoV | median kbit/s | index |", "|---|---|---|---|---|---|---|---|---|---|"]
    for s in man["scenarios"]:
        w = s["windows_by_split"]
        lines.append(f"| {s['level']} | {s['key']} | {s['description']} | {s['recordings']} | {s['windows']} | "
                     f"{w['train']}/{w['val']}/{w['test']} | {100 * s['outage_share']:.1f}% | {s['cov']:.2f} | "
                     f"{s['median_kbps']:.0f} | {s['index']:.2f} |")
    (OUT / "scenarios.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)


def load_split() -> tuple[list[dict[str, Any]], dict[str, dict[str, list[Trace]]]]:
    """The committed scenarios and the split, rebuilt and checked against the committed manifest."""
    chosen, splits = build(REPO)
    man = manifest(chosen, splits)
    committed = json.loads((OUT / "scenarios.json").read_text())
    if man != committed:
        sys.exit("rebuilt scenarios differ from evidence/real10/scenarios.json; refusing to run")
    return man["scenarios"], splits


# --------------------------------------------------------------------------------------- training

def _bank_part(traces: list[Trace]) -> tuple[Any, Any]:
    from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
    from abr.policy.lookahead import build_bank
    cfg = Config()
    beh = [RobustMPCPolicy(cfg.ladder, horizon=cfg.policy.horizon, mu=16.0), BOLAPolicy(cfg.ladder),
           EWMAPolicy(cfg.ladder)]
    b = build_bank(traces, cfg.ladder, beh, True)
    return b.x, b.fut


def real_bank(train: list[Trace]) -> tuple[Any, Any]:
    """Decision situations of the TRAIN recordings (with RTT columns; dropped later if unused)."""
    w = workers()
    with ProcessPoolExecutor(w) as ex:
        parts = list(ex.map(_bank_part, [train[i::w] for i in range(w)]))
    return (np.concatenate([p[0] for p in parts]).astype(np.float32),
            np.concatenate([p[1] for p in parts]).astype(np.float32))


def train_forecaster(tag: str, x: Any, fut: Any, seed: int, epochs: int, hidden: int) -> str:
    """Fit one forecaster seed and save it under evidence/real10/models."""
    import torch

    from abr.training.capacity import save_capacity, train_capacity
    torch.set_num_threads(workers())
    net, meta = train_capacity(x, fut, epochs=epochs, seed=seed, block=500, hidden=hidden,
                               log=lambda s: print(f"[{tag} s{seed}] {s}", flush=True))
    (OUT / "models").mkdir(parents=True, exist_ok=True)
    path = OUT / "models" / f"{tag}_s{seed}.pt"
    save_capacity(str(path), net, meta)
    return str(path)


def _crc_init(spec: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _G["spec"] = spec


def _crc_run(args: tuple[Trace, int]) -> float:
    tr, z = args
    spec = dict(_G["spec"])
    spec["cfg"] = {**spec["cfg"], "z0": float(z), "online": False}
    pol = ml_policy("crc", spec)
    cfg = Config()
    simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
    return float(np.mean(pol.losses)) if pol.losses else 0.0


def calibrate_z0(spec: dict[str, Any], val: list[Trace], alpha: float) -> tuple[float, list[float]]:
    """Offline conformal risk control of the start level on validation windows."""
    from abr.policy.riskctl import TAUS
    zs = list(range(len(TAUS)))
    with ProcessPoolExecutor(workers(), initializer=_crc_init, initargs=(spec,)) as ex:
        losses = np.asarray(list(ex.map(_crc_run, [(t, z) for z in zs for t in val], chunksize=4)))
    losses = losses.reshape(len(zs), len(val))
    n = len(val)
    bound = (n * np.maximum.accumulate(losses.mean(axis=1)) + 1.0) / (n + 1.0)
    ok = [z for z in zs if bound[z] <= alpha]
    return float(max(ok)) if ok else 0.0, bound.tolist()


# --------------------------------------------------------------------------------------- scoring

def _score_init(specs: dict[str, dict[str, Any]], suite: list[tuple[str, Trace]]) -> None:
    import torch
    torch.set_num_threads(1)
    pols = competitors()
    for name, spec in specs.items():
        pols[name] = ml_policy(name, spec)
    _G["pols"], _G["suite"] = pols, suite


def _score_ep(i: int) -> dict[str, Any]:
    cfg = Config()
    group, tr = _G["suite"][i]
    row: dict[str, Any] = {"group": group, "name": tr.name, "m": {}}
    for name, pol in _G["pols"].items():
        s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
        row["m"][name] = session_metrics(s, tr, with_p1203=_G.get("p1203", True))
        if hasattr(pol, "losses"):
            row["m"][name]["stall_share_played"] = float(np.mean(pol.losses)) if pol.losses else 0.0
    return row


def score(specs: dict[str, dict[str, Any]], suite: list[tuple[str, Trace]]) -> list[dict[str, Any]]:
    """Every competitor and ML spec on every window of the suite."""
    with ProcessPoolExecutor(workers(), initializer=_score_init, initargs=(specs, suite)) as ex:
        return list(ex.map(_score_ep, range(len(suite)), chunksize=1))


def suite_of(scen: list[dict[str, Any]], splits: dict[str, dict[str, list[Trace]]], part: str
             ) -> list[tuple[str, Trace]]:
    """(scenario, window) pairs of one split part."""
    return [(s["key"], w) for s in scen for w in windows(splits[s["key"]][part], WINDOW_S)]


def summary(rows: list[dict[str, Any]], names: list[str], scen: list[dict[str, Any]]) -> str:
    """Mean QoE per scenario and level, and how many scenarios each ML variant wins against all competitors."""
    keys = [s["key"] for s in scen]
    lvl = {s["key"]: s["level"] for s in scen}
    mean = {n: {k: float(np.mean([r["m"][n]["qoe"] for r in rows if r["group"] == k])) for k in keys} for n in names}
    lines = ["| controller | " + " | ".join(f"{k} ({lvl[k]})" for k in keys) + " | pooled |",
             "|---|" + "---|" * (len(keys) + 1)]
    for n in names:
        pooled = float(np.mean([r["m"][n]["qoe"] for r in rows]))
        lines.append(f"| {n} | " + " | ".join(f"{mean[n][k]:.3f}" for k in keys) + f" | {pooled:.3f} |")
    best_comp = {k: max(COMPETITORS, key=lambda c: mean[c][k]) for k in keys}
    lines.append("")
    for n in names:
        if n in COMPETITORS:
            continue
        wins = [k for k in keys if mean[n][k] > mean[best_comp[k]][k]]
        lines.append(f"{n}: beats the best competitor in {len(wins)}/{len(keys)} scenarios")
    return "\n".join(lines)


def bootstrap_ci(d: Any, n: int = 10000, seed: int = 0) -> tuple[float, float]:
    """95% percentile bootstrap interval of a mean."""
    rng = np.random.default_rng(seed)
    d = np.asarray(d)
    means = d[rng.integers(0, len(d), size=(n, len(d)))].mean(axis=1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def effect_table(rows: list[dict[str, Any]], ml: str) -> str:
    """Pooled effect sizes of the ML vs each competitor: mean diff, 95% bootstrap CI, % of baseline, wins."""
    lines = ["| competitor | competitor QoE | diff | 95% CI | % of competitor | sessions won | p (t) | p (Wilcoxon) |",
             "|---|---|---|---|---|---|---|---|"]
    for c in COMPETITORS:
        d = np.asarray([r["m"][ml]["qoe"] - r["m"][c]["qoe"] for r in rows])
        base = float(np.mean([r["m"][c]["qoe"] for r in rows]))
        lo, hi = bootstrap_ci(d)
        pct = f"{100 * d.mean() / abs(base):+.0f}%" if abs(base) > 0.05 else "n/a"
        pw = float(stats.wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
        lines.append(f"| {c} | {base:.3f} | {d.mean():+.3f} | [{lo:+.3f}, {hi:+.3f}] | {pct} | "
                     f"{(d > 0).sum()}/{len(d)} | "
                     f"{stats.ttest_1samp(d, 0.0).pvalue:.2g} | {pw:.2g} |")
    return "\n".join(lines)


# --------------------------------------------------------------------------------------- stall budget

def _stream_run(args: tuple[dict[str, Any], list[Trace]]) -> dict[str, Any]:
    """One client's stream: the windows played back to back, the risk levels carried across sessions."""
    from dataclasses import asdict

    import torch

    from abr.policy.riskctl import REGIME_NAMES, Z_MIN, RiskConfig
    torch.set_num_threads(1)
    spec, wins = args
    spec = {**spec, "cfg": {**spec["cfg"], "carry_z": True}}
    pol = ml_policy("stream", spec)
    cfg = Config()
    losses: dict[str, list[float]] = {g: [] for g in ("global", *REGIME_NAMES)}
    floor = {g: 0 for g in losses}
    qoe = []
    for tr in wins:
        sess = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
        qoe.append(session_metrics(sess, tr, with_p1203=False)["qoe"])
        losses["global"] += pol.losses
        for g in REGIME_NAMES:
            losses[g] += pol.regime_losses[g]
        for g in floor:
            floor[g] += pol.floor_stalls[g]
    c = {**asdict(RiskConfig()), **spec["cfg"]}
    out = {}
    for g, ls in losses.items():
        n = len(ls)
        if n == 0:
            continue
        share = float(np.mean(ls))
        eta = c["eta"] if g == "global" or c.get("eta_regime") is None else c["eta_regime"]
        slack = (c["z0"] - Z_MIN) / (eta * n)
        bound = c["alpha"] + slack + floor[g] / n
        out[g] = {"segments": n, "stall_share": share, "alpha": c["alpha"], "start_slack": slack,
                  "floor_stalls": floor[g], "bound": bound, "holds": share <= bound + 1e-12}
    out["global"]["mean_qoe"] = float(np.mean(qoe))
    return out


def stream_check(spec: dict[str, Any], scen: list[dict[str, Any]], splits: dict[str, dict[str, list[Trace]]],
                 part: str) -> tuple[dict[str, Any], str]:
    """Realised stall share against the bound, per scenario stream and per regime, plus one pooled stream."""
    streams = {s["key"]: windows(splits[s["key"]][part], WINDOW_S) for s in scen}
    streams["all scenarios, one client"] = [w for s in scen for w in streams[s["key"]]]
    with ProcessPoolExecutor(workers()) as ex:
        res = dict(zip(streams, ex.map(_stream_run, [(spec, w) for w in streams.values()]), strict=True))
    lines = ["| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound "
             "| holds | mean session QoE |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k, gs in res.items():
        for g, r in gs.items():
            q = f"{r['mean_qoe']:.3f}" if "mean_qoe" in r else ""
            lines.append(f"| {k} | {g} | {r['segments']} | {r['stall_share']:.4f} | {r['alpha']:.3f} | "
                         f"{r['start_slack']:.4f} | {r['floor_stalls']} | {r['bound']:.4f} | "
                         f"{'yes' if r['holds'] else 'NO'} | {q} |")
    return res, "\n".join(lines)


# --------------------------------------------------------------------------------------- dev

def cmd_dev(spec_path: str) -> None:
    """Train, calibrate and score ML variants on VALIDATION (development only)."""
    spec = json.loads(Path(spec_path).read_text())
    scen, splits = load_split()
    t0 = time.time()
    train = [t for s in scen for t in splits[s["key"]]["train"]]
    val_suite = suite_of(scen, splits, "val")
    val = [w for _, w in val_suite]
    print(f"[dev] {len(train)} training recordings, {len(val_suite)} validation windows", flush=True)
    needs_bank = any(v.get("net") is None and "reuse" not in v for v in spec["variants"])
    x, fut = real_bank(train) if needs_bank else (np.zeros((0, 11), np.float32), None)
    print(f"[dev] bank {x.shape[0]} situations ({time.time() - t0:.0f}s)", flush=True)
    specs: dict[str, dict[str, Any]] = {}
    log: dict[str, Any] = {"spec": spec, "variants": {}}
    trained: dict[str, list[str]] = {}
    for v in spec["variants"]:
        tag = v["tag"]
        use_rtt = v.get("use_rtt", False)
        xv = x if use_rtt else x[:, :9]
        cfg = v["cfg"]
        if v.get("net") == "emp":
            nets = ["emp"]
        elif v.get("net") is not None:     # a committed forecaster from an earlier run
            nets = [v["net"]]
        elif "reuse" in v:            # same forecasters as an earlier variant (ablations of the controller)
            nets = [trained[v["reuse"]][i] for i in v.get("seed_idx", range(len(trained[v["reuse"]])))]
        else:
            nets = [train_forecaster(tag, xv, fut, s, v.get("epochs", 12), v.get("hidden", 128))
                    for s in v.get("seeds", [0, 1, 2])]
            trained[tag] = nets
        for i, net in enumerate(nets):
            sp = {"net": net, "use_rtt": use_rtt, "cfg": cfg}
            if v.get("calibrate", True):
                z0, bound = calibrate_z0(sp, val, cfg.get("alpha", 0.015))
                sp["cfg"] = {**cfg, "z0": z0}
                log["variants"][f"{tag}#{i}"] = {"z0": z0, "crc_bound": bound}
            specs[f"{tag}#{i}"] = sp
    rows = score(specs, val_suite)
    names = list(COMPETITORS) + list(specs)
    txt = summary(rows, names, scen)
    log["streams"] = {}
    for name in spec.get("stream_check", []):
        log["streams"][name], stxt = stream_check(specs[name], scen, splits, "val")
        txt += f"\n\n## Stall budget streams of {name} (validation)\n\n" + stxt
    out = OUT / "dev" / spec["name"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "rows.json").write_text(json.dumps({"rows": rows, "specs": specs, "log": log}, indent=0))
    (out / "summary.md").write_text(f"# Development run {spec['name']} (VALIDATION windows only)\n\n{txt}\n")
    print(txt, flush=True)
    print(f"[dev] done in {time.time() - t0:.0f}s", flush=True)


# --------------------------------------------------------------------------------------- test

def cmd_test(lock_path: str) -> None:
    """Score the locked ML on TEST windows, once."""
    sys.path.insert(0, str(REPO / "abr_v2"))
    from scripts_hard_report import report
    lock = json.loads(Path(lock_path).read_text())
    for path, digest in lock["sha256"].items():
        if sha256(path) != digest:
            sys.exit(f"{path} does not match the committed digest; refusing to score")
    res = OUT / "test" / "rows.json"
    if res.exists():
        sys.exit("the test split has already been scored")
    scen, splits = load_split()
    test_suite = suite_of(scen, splits, "test")
    specs = {lock["ml_name"]: lock["ml"], **lock.get("ablations", {})}
    rows = score(specs, test_suite)
    ml = lock["ml_name"]
    level = {s["key"]: s["level"] for s in scen}
    by_level = [{**r, "group": level[r["group"]]} for r in rows]   # pre-registered test scopes: levels + pooled
    txt = report(by_level, ml, list(COMPETITORS), list(lock.get("ablations", {})), groups=("easy", "medium", "hard"),
                 pooled_label="pooled")
    txt += "\n\n## Pooled effect sizes\n\n" + effect_table(rows, ml)
    txt += "\n\n## Summary\n\n" + summary(rows, list(COMPETITORS) + list(specs), scen)
    sres, stxt = stream_check(lock["ml"], scen, splits, "test")
    txt += "\n\n## Stall budget per client stream and per regime (risk levels carried across sessions)\n\n" + stxt
    sres = {ml: sres}
    for name, sp in lock.get("stream_checks", {}).items():
        sres[name], stxt = stream_check(sp, scen, splits, "test")
        txt += f"\n\n## Stream check: {name}\n\n" + stxt
    res.parent.mkdir(parents=True, exist_ok=True)
    res.write_text(json.dumps({"lock": lock, "rows": rows, "streams": sres}, indent=0))
    (OUT / "test" / "report.md").write_text("# Real-scenario TEST (scored once)\n\n" + txt + "\n")
    print(txt, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "scenarios":
        cmd_scenarios()
    elif cmd == "dev":
        cmd_dev(sys.argv[2])
    elif cmd == "test":
        cmd_test(sys.argv[2])
    else:
        sys.exit(f"unknown command {cmd}")
