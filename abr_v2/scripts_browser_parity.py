#!/usr/bin/env python3
"""Record decision sequences of the Python classics for the browser parity check.

For each controller (ewma, bola with the roster's 11 s target, robustmpc) and each session (the
ten environment types on development seeds 300..302 plus 12 real validation windows), every call
to decide() is recorded with exactly the inputs the JavaScript cores take, and the Python output.
abr_v2/browser_parity.mjs replays them through frontend/public/abr/simPortPolicies.js.
Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_browser_parity.py out.json
"""
import json, sys
from pathlib import Path
from abr.cli import BOLA_TARGET_S
from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.simulator import SimConfig, simulate
from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy

cfg = Config()
lad = cfg.ladder
_, va = selected_train_val_suites(Path(".").resolve().parent)
traces = build_suite((300, 301, 302), duration_s=240) + va[:12]
make = {"ewma": lambda: EWMAPolicy(lad), "bola": lambda: BOLAPolicy(lad, buffer_target_s=BOLA_TARGET_S),
        "robust_mpc": lambda: RobustMPCPolicy(lad, horizon=cfg.policy.horizon, mu=cfg.eval.mu_primary)}
out = {"ladder": list(lad.bitrates_kbps), "seq": []}
for kind, mk in make.items():
    for t in traces:
        p = mk()
        rec = []
        orig = p.decide
        def wrapped(state, orig=orig, rec=rec):
            r = orig(state)
            rec.append({"s": {"throughput_kbps": state.throughput_kbps,
                              "history_kbps": list(state.throughput_history_kbps or ()),
                              "buffer_s": state.buffer_s, "last_rung": state.last_rung}, "rung": int(r)})
            return r
        p.decide = wrapped
        simulate(p, t, lad, SimConfig(policy=cfg.policy))
        out["seq"].append({"kind": kind, "trace": t.name, "steps": rec})
Path(sys.argv[1]).write_text(json.dumps(out))
print(f"recorded {sum(len(s['steps']) for s in out['seq'])} decisions in {len(out['seq'])} sequences")
