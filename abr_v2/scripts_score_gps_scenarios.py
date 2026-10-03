#!/usr/bin/env python3
"""Score every controller on the ten GPS scenarios (easy to hard) and on the whole 183-window
GPS pool they were drawn from (evidence/gps_scenarios/scenarios.json, committed eb0711a before
any scoring). Faithful linear QoE, mu = 16. No training, no tuning: existing checkpoints only.

Roster: ewma, bola, robustmpc, fcabr_safe, pensieve + comyco (v8 roster, original split),
pensieve_v11 (retrained on the expanded Norway split, seed 123, plateaued), and our controller
as fcabr_v8 (the committed fallback), fcabr_v10, fcabr_v11 (seed 7, never formally selected).
Plus the clairvoyant beam ceiling (perfect future knowledge) as the reference.

Usage (abr_v2/): PYTHONPATH=src python scripts_score_gps_scenarios.py evidence/gps_scenarios
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from abr.cli import _roster
from abr.config import Config
from abr.data.real_traces import eval_suite, load_extra, windows
from abr.eval.ceiling import best_schedule
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.policy.pensieve import PensievePolicy
from abr.training.pensieve_rl import load_pensieve

BEAM = 64
ART = Path("artifacts")


def _key(name: str) -> str:
    """Loader name -> scenario-file name (the 5G loader keeps the Static/ or Driving/ folder)."""
    if name.startswith("ireland_5g/"):
        return "ireland_5g/" + name.split("/")[-1]
    return name


def _traces(root: Path) -> dict[str, object]:
    ext = [t for t in load_extra(root) if t.name.startswith("ireland_5g/")]
    return {_key(t.name): t for t in eval_suite(root) + windows(ext, 240)}


def _roster_all(cfg: Config) -> dict[str, object]:
    r = _roster(cfg, ART / "v8" / "model.pt")
    r["fcabr_v8"] = r.pop("fcabr_full")
    r["fcabr_v10"] = _roster(cfg, ART / "v10_final" / "model.pt")["fcabr_full"]
    r["fcabr_v11"] = _roster(cfg, ART / "v11" / "seed7" / "model.pt")["fcabr_full"]
    net, _ = load_pensieve(str(ART / "v11_baselines" / "pensieve_s123.pt"))
    r["pensieve_v11"] = PensievePolicy(net, cfg.ladder, name="pensieve_v11")
    return r


def _score(win: str) -> dict:
    cfg = Config()
    trace = _traces(Path(".").resolve().parent)[win]
    simc = SimConfig(policy=cfg.policy)
    row = {"window": win, "q": {}, "bitrate": {}, "rebuffer_s": {}, "startup_s": {}, "switches": {}}
    for name, pol in _roster_all(cfg).items():
        s = simulate(pol, trace, cfg.ladder, simc)
        q = linear_qoe(s, cfg.eval.mu_primary)
        row["q"][name], row["bitrate"][name] = q.qoe, q.mean_bitrate_mbps
        row["rebuffer_s"][name], row["startup_s"][name] = q.total_rebuffer_s, s.startup_s
        row["switches"][name] = q.switches
    c = linear_qoe(best_schedule(trace, cfg.ladder, cfg.policy, cfg.eval.mu_primary, BEAM),
                   cfg.eval.mu_primary)
    row["q"]["ceiling"] = max(c.qoe, max(row["q"].values()))
    row["bitrate"]["ceiling"], row["rebuffer_s"]["ceiling"] = c.mean_bitrate_mbps, c.total_rebuffer_s
    print(win, " ".join(f"{k}={v:.2f}" for k, v in row["q"].items()), flush=True)
    return row


def main() -> None:
    out = Path(sys.argv[1])
    sc = json.loads((out / "scenarios.json").read_text())
    have = set(_traces(Path(".").resolve().parent))
    pool = [c["window"] for c in sc["pool"]]
    missing = [w for w in pool if w not in have]
    if missing:
        print(f"WARNING: {len(missing)} pool windows not produced by the loader: {missing[:5]}")
    todo = [w for w in pool if w in have]
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "5"))) as ex:
        rows = list(ex.map(_score, todo))
    meta = {c["window"]: c for c in sc["pool"]}
    for r in rows:
        m = meta[r["window"]]
        r.update({k: m[k] for k in ("network", "mode", "recording", "difficulty", "median_mbps")})
    levels = {s["window"]: s["level"] for s in sc["scenarios"]}
    for r in rows:
        r["level"] = levels.get(r["window"])
    (out / "scores.json").write_text(json.dumps({"beam": BEAM, "missing": missing, "rows": rows}, indent=1))


if __name__ == "__main__":
    main()
