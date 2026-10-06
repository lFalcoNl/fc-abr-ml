#!/usr/bin/env python3
"""Real-trace study of the risk-controlled ABR (REAL_RISKCTL_RULE.md). Runs end to end in CI, where the
public datasets can be downloaded.

  prepare <outdir>   real TRAINING recordings -> world bank -> capacity forecaster -> offline conformal
                     risk control of z0 on the real VALIDATION windows; writes the frozen lock with sha256
  report  <outdir>   scores every controller on the held-out real suites (Norway 3G + Belgium 4G eval
                     recordings, and the Irish 5G recordings), once, plus the stream test of the stall bound

The split is the repository's frozen one (abr.data.real_traces): eval recordings never enter training,
validation recordings are carved from the training recordings. Nothing is tuned on the held-out suites.
Env: WORKERS (4), EPOCHS (12)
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

import numpy as np

from abr.config import Config
from abr.data.real_traces import (eval_suite, load_all, load_extra, recording_of, split_by_recording,
                                  train_val_suites, windows)
from abr.data.traces import Trace
from abr.eval.extra_metrics import session_metrics
from abr.eval.simulator import SimConfig, simulate

REPO = Path(__file__).resolve().parent.parent
ALPHA = 0.015
BASE_CFG = {"mode": "chance", "alpha": ALPHA, "eta": 0.5, "online": True, "horizon": 5, "max_step": 2,
            "mu": 16.0}
SYN_LOCK = "evidence/hard/lock_v2.json"
_G: dict = {}


def sha256(path: str | Path) -> str:
    """Digest of a file."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def real_split() -> tuple[list[Trace], list[Trace]]:
    """(training recordings for the bank, validation windows for calibration); eval recordings excluded."""
    train_rec, _held = split_by_recording(load_all(REPO), n_eval=20)
    _tr_w, val_w = train_val_suites(REPO)
    val_recs = {recording_of(t.name) for t in val_w}
    return [t for t in train_rec if t.name not in val_recs], val_w


def _bank_part(traces: list[Trace]):
    from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
    from abr.policy.lookahead import build_bank
    cfg = Config()
    beh = [RobustMPCPolicy(cfg.ladder, horizon=cfg.policy.horizon, mu=16.0), BOLAPolicy(cfg.ladder),
           EWMAPolicy(cfg.ladder)]
    b = build_bank(traces, cfg.ladder, beh, True)
    return b.x, b.fut


def _crc_init(net: str):
    import torch

    from abr.policy.riskctl import NetPredictor, RiskConfig, RiskControlledMPC
    from abr.training.capacity import load_capacity
    torch.set_num_threads(1)
    pred = NetPredictor(load_capacity(net)[0])
    _G["mk"] = lambda z: RiskControlledMPC(pred, Config().ladder,
                                           replace(RiskConfig(), **{**BASE_CFG, "z0": float(z), "online": False}))


def _crc_run(args):
    tr, z = args
    pol = _G["mk"](z)
    cfg = Config()
    simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
    return float(np.mean(pol.losses)) if pol.losses else 0.0


def cmd_prepare(out: Path) -> None:
    """Fit the real-data forecaster and calibrate its start level; freeze both."""
    import torch

    from abr.policy.riskctl import TAUS
    from abr.training.capacity import save_capacity, train_capacity
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    train_rec, val_w = real_split()
    print(f"[real] training recordings {len(train_rec)}, validation windows {len(val_w)}", flush=True)
    w = int(os.environ.get("WORKERS", "4"))
    with ProcessPoolExecutor(w) as ex:
        parts = list(ex.map(_bank_part, [train_rec[i::w] for i in range(w)]))
    x = np.concatenate([p[0] for p in parts]).astype(np.float32)
    fut = np.concatenate([p[1] for p in parts]).astype(np.float32)
    print(f"[real] bank {x.shape[0]} situations ({time.time() - t0:.0f}s)", flush=True)
    torch.set_num_threads(w)
    net, meta = train_capacity(x, fut, epochs=int(os.environ.get("EPOCHS", "12")), seed=0,
                               block=500, log=lambda s: print(s, flush=True))
    meta.update(train_recordings=sorted(t.name for t in train_rec), situations=int(x.shape[0]))
    net_path = out / "capacity_real_s0.pt"
    save_capacity(str(net_path), net, meta)
    zs = list(range(len(TAUS)))
    with ProcessPoolExecutor(w, initializer=_crc_init, initargs=(str(net_path),)) as ex:
        losses = np.asarray(list(ex.map(_crc_run, [(t, z) for z in zs for t in val_w], chunksize=4)))
    losses = losses.reshape(len(zs), len(val_w))
    n = len(val_w)
    bound = (n * np.maximum.accumulate(losses.mean(axis=1)) + 1.0) / (n + 1.0)
    ok = [z for z in zs if bound[z] <= ALPHA]
    z0 = float(max(ok)) if ok else 0.0
    lock = {"alpha": ALPHA, "z0_real": z0, "crc_feasible": bool(ok), "crc_bound": bound.tolist(),
            "val_stall_share": losses.mean(axis=1).tolist(), "n_val": n,
            "net_real": str(net_path), "sha256": {str(net_path): sha256(net_path)},
            "val_windows": [t.name for t in val_w], "elapsed_s": time.time() - t0}
    (out / "lock_real.json").write_text(json.dumps(lock, indent=1))
    print(f"[real] z0 {z0} (feasible {bool(ok)}), sha256 {lock['sha256'][str(net_path)]}", flush=True)
    print("[real] CRC bound by level:", [round(b, 4) for b in bound], flush=True)


def _controllers(real_lock: dict) -> dict:
    import torch

    from abr.cli import _roster
    from abr.policy.pensieve import PensievePolicy, RttInputs
    from abr.policy.riskctl import EmpiricalPredictor, NetPredictor, RiskConfig, RiskControlledMPC
    from abr.training.capacity import load_capacity
    from abr.training.pensieve_rl import load_pensieve
    torch.set_num_threads(1)
    cfg = Config()
    r = _roster(cfg, None)
    pols = {k: r[k] for k in ("ewma", "bola", "robustmpc", "fcabr_safe")}
    syn = json.loads((REPO / "abr_v2" / SYN_LOCK).read_text())
    real_pred = NetPredictor(load_capacity(real_lock["net_real"])[0])
    syn_pred = NetPredictor(load_capacity(syn["ml"]["net"])[0])
    z_real, z_syn = real_lock["z0_real"], float(syn["ml"]["cfg"]["z0"])
    pols["riskctl_real"] = RiskControlledMPC(real_pred, cfg.ladder, replace(RiskConfig(), **BASE_CFG, z0=z_real),
                                             name="riskctl_real")
    pols["riskctl_syn_zeroshot"] = RiskControlledMPC(syn_pred, cfg.ladder,
                                                     replace(RiskConfig(), **BASE_CFG, z0=z_syn),
                                                     name="riskctl_syn_zeroshot")
    pols["riskctl_classical_forecast"] = RiskControlledMPC(EmpiricalPredictor(), cfg.ladder,
                                                           replace(RiskConfig(), **BASE_CFG, z0=z_real),
                                                           name="riskctl_classical_forecast")
    net, _ = load_pensieve(syn["reference"]["pensieve_rtt"])
    pols["pensieve_rtt"] = PensievePolicy(net, cfg.ladder, name="pensieve_rtt", extra_fn=RttInputs())
    return pols


def _init(real_lock: dict, suite: list[tuple[str, Trace]]) -> None:
    _G["pols"] = _controllers(real_lock)
    _G["suite"] = suite


def _ep(i: int) -> dict:
    cfg = Config()
    group, tr = _G["suite"][i]
    row: dict = {"group": group, "name": tr.name, "m": {}}
    for name, pol in _G["pols"].items():
        s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
        row["m"][name] = session_metrics(s, tr)
    return row


def _stream(args):
    real_lock, which, online, suite = args
    import torch

    from abr.policy.riskctl import Z_MIN, NetPredictor, RiskConfig, RiskControlledMPC
    from abr.training.capacity import load_capacity
    torch.set_num_threads(1)
    cfg = Config()
    syn = json.loads((REPO / "abr_v2" / SYN_LOCK).read_text())
    net, z0 = ((real_lock["net_real"], real_lock["z0_real"]) if which == "riskctl_real"
               else (syn["ml"]["net"], float(syn["ml"]["cfg"]["z0"])))
    pol = RiskControlledMPC(NetPredictor(load_capacity(net)[0]), cfg.ladder,
                            replace(RiskConfig(), **{**BASE_CFG, "online": online, "z0": z0, "carry_z": True}))
    losses: list[float] = []
    for _, tr in suite:
        simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
        losses += pol.losses
    t = len(losses)
    bound = ALPHA + (z0 - Z_MIN) / (BASE_CFG["eta"] * t)
    return {"controller": which, "online": online, "segments": t, "stall_share": float(np.mean(losses)),
            "bound_without_last_term": bound, "within_bound": bool(np.mean(losses) <= bound) if online else None}


def cmd_report(out: Path) -> None:
    """Score the held-out real suites once."""
    sys.path.insert(0, str(REPO / "abr_v2"))
    from scripts_hard_report import report
    real_lock = json.loads((out / "lock_real.json").read_text())
    for path, digest in real_lock["sha256"].items():
        if sha256(path) != digest:
            sys.exit(f"{path} does not match the prepared digest")
    res_path = out / "real_report.json"
    if res_path.exists():
        sys.exit(f"{res_path} exists: the held-out real suites are scored once")
    held = eval_suite(REPO)
    suite_a = [(t.name.split("/")[0], t) for t in held]
    ireland = [t for t in load_extra(REPO) if t.name.startswith("ireland_5g/")]
    suite_b = [("ireland_5g", t) for t in windows(ireland, 240)]
    w = int(os.environ.get("WORKERS", "4"))
    baselines = ["ewma", "bola", "robustmpc", "fcabr_safe"]
    texts, payload = [], {"lock": real_lock}
    for key, suite, groups in (("held_out_3g_4g", suite_a, ("norway_3g", "belgium_4g")),
                               ("ireland_5g", suite_b, ("ireland_5g",))):
        with ProcessPoolExecutor(w, initializer=_init, initargs=(real_lock, suite)) as ex:
            rows = list(ex.map(_ep, range(len(suite)), chunksize=2))
        payload[key] = rows
        for ml, abl in (("riskctl_real", ["riskctl_syn_zeroshot", "riskctl_classical_forecast", "pensieve_rtt"]),
                        ("riskctl_syn_zeroshot", ["riskctl_real", "riskctl_classical_forecast", "pensieve_rtt"])):
            texts.append(f"# {key}: {ml} vs the classical baselines\n\n"
                         + report(rows, ml, baselines, abl, groups=groups, pooled_label="pooled"))
    jobs = [(real_lock, c, o, suite_a + suite_b) for c in ("riskctl_real", "riskctl_syn_zeroshot")
            for o in (True, False)]
    with ProcessPoolExecutor(w) as ex:
        payload["stream"] = list(ex.map(_stream, jobs))
    texts.append("# Stall-budget stream test (held-out 3G/4G then 5G, one client, level carried)\n\n"
                 + "\n".join(json.dumps(r) for r in payload["stream"]))
    res_path.write_text(json.dumps(payload, indent=0))
    md = "\n\n".join(texts) + "\n"
    (out / "real_report.md").write_text(md)
    print(md, flush=True)


if __name__ == "__main__":
    cmd, outdir = sys.argv[1], Path(sys.argv[2])
    {"prepare": cmd_prepare, "report": cmd_report}[cmd](outdir)
