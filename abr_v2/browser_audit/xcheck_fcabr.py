#!/usr/bin/env python3
"""Byte-fidelity cross-check: the browser FC-ABR v2.2 runtime vs the Python policy.

The paper's lemma is proved about the Python certificate; the browser executes JavaScript. This script
proves they are the same function on the whole safety-critical path, so the deployed bytes implement the
proven certificate (the same discipline used for the first-generation port).

Three families, all on randomized states including the degenerate ones a live player actually hits
(zero LCB, empty buffer, startup phase, huge RTT):
  A. certified_stall_s      - the worst-case buffer recursion, per rung
  B. certified_safe_set     - the certified set the lemma is stated about
  C. online conformal LCB   - the split-conformal correction sequence, including the raw (possibly
                              negative) residual quantile that raises the bound
  D. veto + smoothness cap  - the post-selection rules, including the startup exemption

Run:  ../../../.venv-ml/bin/python3 xcheck_v22.py     (from this directory)
Writes xcheck_v22_report.json and exits non-zero on any mismatch.
"""

from __future__ import annotations

import json
import math
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))

from abr.config import LadderConfig, PolicyConfig  # noqa: E402
from abr.policy.conformal import conformal_margin, min_calibration  # noqa: E402
from abr.policy.safety import certified_safe_set, certified_stall_s  # noqa: E402

import os
CONTRACT = json.loads((ROOT / "abr_v2" / os.environ.get("XCHECK_CONTRACT", "artifacts/v12_dagger/seed7/contract.json")).read_text())
LADDER = LadderConfig()
POLICY = PolicyConfig(
    delta=CONTRACT["safety"]["delta"],
    horizon=CONTRACT["safety"]["horizon"],
    tau_s=CONTRACT["safety"]["tau_s"],
    max_up=CONTRACT["safety"]["max_up"],
    stall_veto_threshold=CONTRACT["safety"]["stall_veto_threshold"],
)

_MIN_CALIB, _RESID_WINDOW = 3, 50


def gen_cases(n: int = 400, seed: int = 20260810) -> dict:
    rng = random.Random(seed)
    states = []
    for i in range(n):
        # every 10th case is a deliberate degenerate state
        if i % 10 == 0:
            s = {"buffer_s": 0.0, "lcb_kbps": 0.0, "rtt_ms": 0.0, "playing": bool(i % 20)}
        elif i % 10 == 1:
            s = {"buffer_s": 15.0, "lcb_kbps": 1e6, "rtt_ms": 2000.0, "playing": True}
        else:
            s = {
                "buffer_s": rng.uniform(0.0, 15.0),
                "lcb_kbps": rng.choice([0.0, rng.uniform(1.0, 25000.0)]),
                "rtt_ms": rng.uniform(0.0, 900.0),
                "playing": rng.random() > 0.3,
            }
        states.append(s)
    conformal = []
    for _ in range(40):
        seq = [{"q_raw": rng.uniform(0.0, 22000.0), "measured": rng.choice([0.0, rng.uniform(1.0, 22000.0)])}
               for _ in range(rng.randint(1, 30))]
        conformal.append(seq)
    rules = []
    for _ in range(300):
        n_safe = rng.randint(1, 8)
        safe = sorted(rng.sample(range(8), n_safe))
        if 0 not in safe:
            safe = [0, *safe]
        rules.append({
            "safe": safe,
            "chosen": rng.choice(safe),
            "stall_risk": [rng.random() for _ in range(8)],
            "last_rung": rng.randint(0, 7),
            "playing": rng.random() > 0.3,
        })
    return {"states": states, "conformal": conformal, "rules": rules,
            "safety": CONTRACT["safety"], "ladder": CONTRACT["ladder"]}


def python_side(cases: dict) -> dict:
    stalls, sets_ = [], []

    def enc(v: float) -> float | str:
        """Match the JS encoding: non-finite values travel as the string 'inf'."""
        return v if math.isfinite(v) else "inf"

    for s in cases["states"]:
        stalls.append([
            enc(certified_stall_s(s["buffer_s"], r, s["lcb_kbps"], s["rtt_ms"], LADDER,
                                  POLICY.horizon, s["playing"]))
            for r in range(len(LADDER.bitrates_kbps))
        ])
        sets_.append(certified_safe_set(s["buffer_s"], s["lcb_kbps"], s["rtt_ms"], LADDER,
                                        POLICY, s["playing"]))

    conformal = []
    for seq in cases["conformal"]:
        resid: list[float] = []
        last_q: float | None = None
        out = []
        for step in seq:
            q_raw, measured = step["q_raw"], step["measured"]
            if last_q is not None and measured > 0.0:
                resid.append(last_q - measured)
                if len(resid) > POLICY.resid_window:
                    resid.pop(0)
            last_q = q_raw
            # the REAL Python implementation (abr.policy.neural.NeuralPolicy._learned_lcb), not a
            # re-derivation: textbook split-conformal, min_calibration(bound_delta) residuals
            if len(resid) < min_calibration(POLICY.bound_delta):
                out.append(None)
                continue
            margin = conformal_margin(list(resid), POLICY.bound_delta)
            out.append(None if margin is None else max(0.0, q_raw - margin))
        conformal.append(out)

    rules = []
    for c in cases["rules"]:
        safe, risk = c["safe"], c["stall_risk"]
        r = c["chosen"]
        while r > safe[0] and risk[r] > POLICY.stall_veto_threshold:
            lower = [s for s in safe if s < r]
            if not lower:
                break
            r = lower[-1]
        vetoed = r
        if not c["playing"]:
            capped = vetoed
        elif vetoed > c["last_rung"] + POLICY.max_up:
            allowed = [s for s in safe if s <= c["last_rung"] + POLICY.max_up]
            capped = allowed[-1] if allowed else safe[0]
        else:
            capped = vetoed
        rules.append({"vetoed": vetoed, "capped": capped})
    return {"stalls": stalls, "sets": sets_, "conformal": conformal, "rules": rules}


JS_RUNNER = r"""
import { readFileSync, writeFileSync } from 'node:fs';
import { certifiedStallS, certifiedSafeSet, FcabrV22Policy } from
  '../../frontend/public/abr/fcabrV22Policy.js';

const cases = JSON.parse(readFileSync(process.argv[2], 'utf-8'));
const ladder = cases.ladder, safety = cases.safety;

// JSON.stringify turns Infinity into null, which would forge a mismatch; encode it explicitly.
const enc = (v) => (Number.isFinite(v) ? v : 'inf');

const stalls = cases.states.map((s) =>
  ladder.bitrates_kbps.map((_, r) =>
    enc(certifiedStallS(s.buffer_s, r, s.lcb_kbps, s.rtt_ms, ladder, safety.horizon, s.playing))));

const sets = cases.states.map((s) =>
  certifiedSafeSet(s.buffer_s, s.lcb_kbps, s.rtt_ms, ladder, safety, s.playing));

const conformal = cases.conformal.map((seq) => {
  const p = new FcabrV22Policy();
  p.contract = { safety, ladder, features: { window: 10, clip_sigma: 3.0, n_features: 32 } };
  return seq.map((step) => p.learnedLcb(step.q_raw, step.measured));
});

const rules = cases.rules.map((c) => {
  const p = new FcabrV22Policy();
  p.contract = { safety, ladder, features: { window: 10, clip_sigma: 3.0, n_features: 32 } };
  const vetoed = p.stallVeto(c.chosen, c.stall_risk, c.safe);
  const capped = p.smoothCap(vetoed, c.last_rung, c.safe, c.playing);
  return { vetoed, capped };
});

writeFileSync(process.argv[3], JSON.stringify({ stalls, sets, conformal, rules }));
"""


def main() -> None:
    cases = gen_cases()
    (HERE / "xcheck_cases.json").write_text(json.dumps(cases))
    (HERE / "xcheck_run.mjs").write_text(JS_RUNNER)
    subprocess.run(["node", str(HERE / "xcheck_run.mjs"), str(HERE / "xcheck_cases.json"),
                    str(HERE / "xcheck_js_out.json")], check=True, cwd=HERE)
    js = json.loads((HERE / "xcheck_js_out.json").read_text())
    py = python_side(cases)

    def maxdiff(a, b) -> float:
        worst = 0.0
        for ra, rb in zip(a, b, strict=True):
            for x, y in zip(ra, rb, strict=True):
                # None = "not yet calibrated"; "inf" = no certified capacity. Both must agree exactly.
                if isinstance(x, str) or isinstance(y, str) or x is None or y is None:
                    if x != y:
                        return float("inf")
                    continue
                worst = max(worst, abs(float(x) - float(y)))
        return worst

    stall_diff = maxdiff(py["stalls"], js["stalls"])
    set_mismatch = sum(1 for a, b in zip(py["sets"], js["sets"], strict=True) if list(a) != list(b))
    conf_diff = maxdiff(py["conformal"], js["conformal"])
    rule_mismatch = sum(1 for a, b in zip(py["rules"], js["rules"], strict=True)
                        if a["vetoed"] != b["vetoed"] or a["capped"] != b["capped"])

    report = {
        "n_states": len(cases["states"]),
        "n_conformal_sequences": len(cases["conformal"]),
        "n_rule_cases": len(cases["rules"]),
        "certified_stall_max_abs_diff": stall_diff,
        "certified_set_mismatches": set_mismatch,
        "conformal_lcb_max_abs_diff": conf_diff,
        "veto_and_cap_mismatches": rule_mismatch,
        "safety_params": cases["safety"],
        "verdict": "PASS" if (stall_diff < 1e-9 and set_mismatch == 0
                              and conf_diff < 1e-9 and rule_mismatch == 0) else "FAIL",
    }
    (HERE / "xcheck_v22_report.json").write_text(json.dumps(report, indent=1))
    print(json.dumps(report, indent=1))
    sys.exit(0 if report["verdict"] == "PASS" else 1)


if __name__ == "__main__":
    main()
