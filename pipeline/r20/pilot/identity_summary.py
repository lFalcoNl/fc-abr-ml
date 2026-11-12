#!/usr/bin/env python3
"""Summary of the offline identity replay (replay_identity.py outputs) -> IDENTITY_REPLAY.json:
  ml_vs_logged      : kit decider, arm ml (R19n), vs the logged R19 browser decisions (target 0 mismatches);
  r20b_vs_module    : kit decider, arm r20b, vs the simulator tree's module (same rebuilt states; target 0);
  r20b_vs_ml        : share of states where r20b's decision differs from R19n's (kit decider, same states);
  r20b_activity     : share of r20b decisions with the R20 rule in force (a not None) and with a > 0;
  latency_r20b_ms   : wall time of one /decide answer of the r20b arm in the kit decider (p50 / p99 / max / n), single thread.
    python3 pipeline/r20/pilot/identity_summary.py --ml ml_0.json ml_1.json --r20b r20b_dec.json --module r20b_mod.json --out IDENTITY_REPLAY.json
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

import numpy as np


def load(paths: list[str]) -> tuple[dict, list[dict]]:
    s, metas = {}, []
    for p in paths:
        d = json.loads(Path(p).read_text())
        s.update(d["sessions"])
        metas.append(d["meta"])
    return s, metas


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ml", nargs="+", required=True)
    ap.add_argument("--r20b", nargs="+", required=True)
    ap.add_argument("--module", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ml, mm = load(a.ml)
    rb, rm = load(a.r20b)
    mo, mom = load(a.module)
    # ml vs logged
    n = bad = 0
    byk, sess_bad, nohist, examples = Counter(), 0, 0, []
    for w, v in ml.items():
        if "k" not in v:
            nohist += 1
            continue
        sb = False
        for k, r, l in zip(v["k"], v["rung"], v["logged"]):
            n += 1
            if r != l:
                bad += 1; byk[k] += 1; sb = True
                if len(examples) < 20:
                    examples.append([int(w), k, r, l])
        sess_bad += sb
    first_bad = Counter()
    for w, v in ml.items():
        if "k" in v:
            fk = next((k for k, r, l in zip(v["k"], v["rung"], v["logged"]) if r != l), None)
            if fk is not None:
                first_bad[fk] += 1
    out = {"ml_vs_logged": {"sessions": sum("k" in v for v in ml.values()), "sessions_without_history": nohist, "decisions": n, "mismatches": bad,
                            "sessions_with_a_mismatch": sess_bad, "mismatches_by_k": dict(sorted(byk.items())), "first_mismatch_k": dict(sorted(first_bad.items())),
                            "examples_w_k_replayed_logged": examples, "meta": mm}}
    # r20b vs module, r20b vs ml, activity, latency
    n2 = bad2 = 0
    nd = ndiff = nf = na = 0
    ms = []
    ex2 = []
    for w, v in rb.items():
        if "k" not in v:
            continue
        m = mo.get(w)
        if m is None or "k" not in m:
            continue
        for k, r, r2, a1, a2 in zip(v["k"], v["rung"], m["rung"], v["a"], m["a"]):
            n2 += 1
            if r != r2 or a1 != a2:
                bad2 += 1
                if len(ex2) < 20:
                    ex2.append([int(w), k, r, r2, a1, a2])
        q = ml.get(w)
        if q and "k" in q:
            for r, r19 in zip(v["rung"], q["rung"]):
                nd += 1; ndiff += r != r19
        nf += sum(x is not None for x in v["a"]); na += sum(x is not None and x > 0 for x in v["a"])
        ms += v["ms"][1:]          # the first decision of a session is k = 1 (start-up); all others are timed
    nrb = sum(len(v["a"]) for v in rb.values() if "a" in v)
    out["r20b_vs_module"] = {"decisions": n2, "mismatches_rung_or_a": bad2, "examples_w_k_kit_module_akit_amodule": ex2, "meta_kit": rm, "meta_module": mom}
    out["r20b_vs_ml"] = {"decisions": nd, "differ": ndiff, "share_differ": ndiff / nd if nd else None,
                         "note": "open loop on the logged R19 states: the r20b decision on the state R19n actually reached; not a closed-loop session"}
    out["r20b_activity"] = {"decisions": nrb, "in_force": nf, "a_pos": na, "share_in_force": nf / nrb if nrb else None, "share_a_pos": na / nrb if nrb else None}
    msa = np.array(ms)
    out["latency_r20b_ms"] = {"n": int(len(msa)), "p50": float(np.percentile(msa, 50)), "p99": float(np.percentile(msa, 99)), "max": float(msa.max()),
                              "mean": float(msa.mean()), "note": "wall time of decider14.answer() for a /decide call, arm r20b, one thread, k >= 2 of every replayed session"}
    allms = [x for v in ml.values() if "ms" in v for x in v["ms"][1:]]
    out["latency_ml_ms"] = {"n": len(allms), "p50": float(np.percentile(allms, 50)), "p99": float(np.percentile(allms, 99)), "max": float(max(allms))}
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if not kk.startswith("meta") and not kk.startswith("examples") and kk not in ("mismatches_by_k", "first_mismatch_k")} for k, v in out.items()}, indent=1))


if __name__ == "__main__":
    main()
