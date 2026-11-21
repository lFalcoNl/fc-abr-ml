#!/usr/bin/env python3
"""Record Pensieve-family input tensors per decision for the browser input-builder parity check.
For each decision: the goodput folded in (if any), the buffer, the last played rung, and the four
input tensors Python feeds the network; browser_parity_learned.mjs rebuilds them with
frontend/public/abr/learnedBaselinePolicy.js. (ONNX vs PyTorch parity is checked at export.)
Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_browser_parity_learned.py out.json
"""
import json, sys
from pathlib import Path
from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.simulator import SimConfig, simulate
from abr.policy.pensieve import PensievePolicy
from abr.training.pensieve_rl import load_pensieve

cfg = Config(); lad = cfg.ladder
_, va = selected_train_val_suites(Path(".").resolve().parent)
traces = build_suite((300,), duration_s=240) + va[:6]
net, _ = load_pensieve("artifacts/v12_baselines/pensieve.pt")
out = []
for t in traces:
    p = PensievePolicy(net, lad)
    rec = []
    orig_tensors = p._obs.tensors
    def tensors(state, rec=rec, p=p):
        ts = orig_tensors(state)
        rec.append({"fold_tp": state.throughput_history_kbps[-1] if (p._pending_rung is not None and state.throughput_history_kbps) else None,
                    "pending": p._pending_rung, "buffer_s": state.buffer_s, "last_rung": state.last_rung,
                    "tp": ts[0][0].tolist(), "dl": ts[1][0].tolist(), "sizes": ts[2][0].tolist(), "scalars": ts[3][0].tolist()})
        return ts
    p._obs.tensors = tensors
    simulate(p, t, lad, SimConfig(policy=cfg.policy))
    out.append({"trace": t.name, "steps": rec})
Path(sys.argv[1]).write_text(json.dumps(out))
print(f"recorded {sum(len(s['steps']) for s in out)} decisions")
