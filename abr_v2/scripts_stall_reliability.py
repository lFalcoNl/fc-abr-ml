#!/usr/bin/env python3
"""Reliability of the stall-risk head on HELD-OUT data. A report only: no decision uses it.

For every decision the controller makes, take the head's predicted stall risk for the rung it
chose, and the realised outcome: whether a stall occurs within the certificate's horizon (the
next H segments) on the trajectory actually taken. Report a 10-bin reliability table, the
expected calibration error, and the AUC.
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, "src")
import abr.eval.simulator as simmod  # noqa: E402
from abr.cli import _roster  # noqa: E402
from abr.config import Config  # noqa: E402
from abr.data.real_traces import eval_suite  # noqa: E402
from abr.data.scenarios import build_suite  # noqa: E402

REB: list[float] = []
_orig = simmod.player_step


def _rec(ps, trace, ladder, rung):
    r = _orig(ps, trace, ladder, rung); REB.append(r.rebuffer_s); return r


def main():
    art = Path(sys.argv[1]); cfg = Config(); H = cfg.policy.horizon
    pol = _roster(cfg, art / "model.pt")["fcabr_full"]
    risks, outs = [], []
    orig_decide = pol.decide

    def spy(state):
        rung = orig_decide(state)
        if state.features is not None:
            with torch.no_grad():
                o = pol._model(torch.from_numpy(np.ascontiguousarray(state.features)).unsqueeze(0).float())
            risks.append(float(o.stall_risk[0, rung]))
        else:
            risks.append(float("nan"))
        return rung
    pol.decide = spy
    simmod.player_step = _rec
    try:
        for t in build_suite(cfg.seeds.eval, duration_s=240) + eval_suite(Path(".").resolve().parent):
            REB.clear(); start = len(risks)
            simmod.simulate(pol, t, cfg.ladder, simmod.SimConfig(policy=cfg.policy))
            reb = list(REB)
            for i in range(len(reb)):
                outs.append(1.0 if any(x > 1e-6 for x in reb[i:i + H]) else 0.0)
            assert len(outs) == len(risks), "decision/outcome misalignment"
    finally:
        simmod.player_step = _orig
    r, y = np.asarray(risks), np.asarray(outs); ok = np.isfinite(r); r, y = r[ok], y[ok]
    bins = np.clip((r * 10).astype(int), 0, 9); table = []; ece = 0.0
    for b in range(10):
        m = bins == b
        if m.sum():
            table.append({"bin": f"{b/10:.1f}-{(b+1)/10:.1f}", "n": int(m.sum()),
                          "predicted": float(r[m].mean()), "observed": float(y[m].mean())})
            ece += m.sum() / len(r) * abs(r[m].mean() - y[m].mean())
    order = np.argsort(r); ranks = np.empty(len(r)); ranks[order] = np.arange(1, len(r) + 1)
    n1, n0 = y.sum(), len(y) - y.sum()
    auc = float((ranks[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)) if n1 and n0 else float("nan")
    out = {"model": str(art), "decisions": int(len(r)), "base_rate": float(y.mean()), "ece": float(ece), "auc": auc, "table": table}
    print(json.dumps(out, indent=1)); (art / "stall_reliability.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
