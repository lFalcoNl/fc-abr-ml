"""
u2_gate.py -- FC-ABR 2.0 U2 held-out gate (seed 999, unseen offsets {17,41,73,101}, n=40).

Compares the LearnedSelectorPolicy (masked in-set selector) against the greedy-top
baseline (SoftPrecursorFCABRPolicy, identical tau/H/delta/LCB) on committed linear QoE
at mu=16 and mu=4.3, rebuffer, and mean bitrate. Verifies the safety mask held (0 actions
outside the certified-safe set, two independent ways) and that certificate-violation
(rebuffer) behavior is no worse than greedy. Reports the train-vs-999 overfit gap.

Pre-registered PRIMARY gate (p11_constrained_selector.md):
  learned QoE@16 > greedy QoE@16  AND  learned rebuffer <= greedy rebuffer.  Target +0.1.
KILL if not met: greedy-top is in-set optimal; ship the soft certificate alone.

Integrity: the LCB is recalibrated on {123} at delta=0.2 exactly as eval_soft.py /
p7_control_mu16.py; the selector was trained only on {7,42,123}; seed 999 is loaded only
here for scoring; the eight eval seeds are never loaded.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
import torch

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PEN = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_HERE, _FCABR, _PEN):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import load_video_sizes, VIDEO_BIT_RATE_KBPS, M_IN_K  # noqa: E402
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from soft_certificate import SoftPrecursorFCABRPolicy  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import run, UNSEEN_OFFSETS  # noqa: E402

from u2_selector import LearnedSelectorPolicy, load_selector  # noqa: E402

DELTA, TAU, HORIZON, MAX_UP = 0.20, 1.0, 5, 3
REBUF_TOL = 1e-3


# ---- committed QoE recomputation (identical to eval_soft.py / p7_control_mu16.py) ----
def qoe(eps, mu):
    out = []
    for ep in eps:
        pc = ep["per_chunk"]; t = 0.0; pq = 0
        for c in pc:
            q = VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K
            qp = VIDEO_BIT_RATE_KBPS[pq] / M_IN_K
            t += q - mu * c["rebuf"] - abs(q - qp); pq = c["quality"]
        out.append(t / len(pc))
    return float(np.mean(out))


def rb(eps):
    return float(np.mean([sum(c["rebuf"] for c in ep["per_chunk"]) for ep in eps]))


def mbps(eps):
    return float(np.mean([np.mean([VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K
                                   for c in ep["per_chunk"]]) for ep in eps]))


def chunk_rebuf_rate(eps):
    """Fraction of mid-stream chunks (k>=1) that rebuffered at all."""
    n = viol = 0
    for ep in eps:
        for c in ep["per_chunk"]:
            if c["k"] == 0:
                continue
            n += 1
            if c["rebuf"] > REBUF_TOL:
                viol += 1
    return (viol / n) if n else 0.0, n


def verify_mask_from_logs(eps):
    """Independent mask-hold check from the learned policy's per-decision cert_log:
    every chosen rung must lie in the certified-safe prefix [0..certified_top]
    (or be the rung-0 fallback when the safe set is empty)."""
    total = viol = empty = 0
    for ep in eps:
        for e in ep.get("cert_log", []):
            total += 1
            size = e["safe_set_size"]; top = e["certified_top"]; ch = e["chosen"]
            if size == 0:
                empty += 1
                if ch != 0:
                    viol += 1
            elif not (0 <= ch <= top):   # safe set is the monotone prefix [0..top]
                viol += 1
    return {"decisions": total, "mask_violations": viol, "empty_safe_fallbacks": empty}


def make_policies(vs, lcb_q, selector, scaler):
    lcb_g = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8); lcb_g.q = lcb_q
    lcb_l = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8); lcb_l.q = lcb_q
    greedy = SoftPrecursorFCABRPolicy(vs, lcb_g, horizon=HORIZON, max_up=MAX_UP, tau=TAU)
    learned = LearnedSelectorPolicy(vs, lcb_l, selector, scaler,
                                    horizon=HORIZON, max_up=MAX_UP, tau=TAU)
    return greedy, learned


def eval_pair(vs, lcb_q, selector, scaler, seeds, offsets):
    """Return metrics for greedy and learned over the given seeds x offsets."""
    env = PrecursorEnv(load_precursor_traces(allowed_seeds=seeds), vs,
                       random_start=False, seed=4242)
    greedy, learned = make_policies(vs, lcb_q, selector, scaler)
    ge = run(env, greedy, offsets)
    le = run(env, learned, offsets)
    return ge, le, learned


def metrics(eps):
    r16 = qoe(eps, 16.0); r43 = qoe(eps, 4.3); r = rb(eps); m = mbps(eps)
    cr, ncr = chunk_rebuf_rate(eps)
    return {"qoe16": r16, "qoe43": r43, "rebuf_s": r, "mbps": m,
            "chunk_rebuf_rate": cr, "mid_chunks": ncr, "n_episodes": len(eps)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selector", default=os.path.join(_HERE, "models_u2", "selector"))
    ap.add_argument("--config", default="A")
    ap.add_argument("--out", default=os.path.join(_HERE, "u2_gate.json"))
    args = ap.parse_args()

    vs = load_video_sizes()
    selector, scaler, sel_cfg = load_selector(args.selector)

    # LCB recalibration on {123} delta=0.2 -- identical to eval_soft / p7_control.
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)
    lcb_tmp = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8)
    lcb_q = cqr_lower_offset(lcb_tmp.model, lcb_tmp.scaler, Xp, yp, DELTA)
    print(f"LCB recalibrated on {{123}} delta={DELTA}: q={lcb_q:.5f} Mb/s")

    # ---- THE GATE: held-out seed 999, unseen offsets --------------------------
    ge, le, learned999 = eval_pair(vs, lcb_q, selector, scaler, (999,), UNSEEN_OFFSETS)
    g = metrics(ge); l = metrics(le)
    mask_live = {"cum_actions": learned999.cum_actions,
                 "cum_mask_violations": learned999.cum_mask_violations,
                 "cum_empty_safe": learned999.cum_empty_safe}
    mask_log = verify_mask_from_logs(le)
    gcr, _ = chunk_rebuf_rate(ge)
    lcr, _ = chunk_rebuf_rate(le)

    dqoe16 = l["qoe16"] - g["qoe16"]
    rebuf_ok = l["rebuf_s"] <= g["rebuf_s"] + 1e-9
    primary_pass = bool(dqoe16 > 0.0 and rebuf_ok)
    hits_target = bool(dqoe16 >= 0.1 and rebuf_ok)
    mask_held = bool(mask_live["cum_mask_violations"] == 0 and mask_log["mask_violations"] == 0)

    # ---- OVERFIT CHECK: same comparison on the TRAINING seeds -----------------
    tr_seeds = (7, 42, 123)
    ge_in, le_in, _ = eval_pair(vs, lcb_q, selector, scaler, tr_seeds, COLLECT_OFFSETS)
    ge_ho, le_ho, _ = eval_pair(vs, lcb_q, selector, scaler, tr_seeds, UNSEEN_OFFSETS)
    train_insample = {"greedy": metrics(ge_in), "learned": metrics(le_in),
                      "dqoe16": qoe(le_in, 16.0) - qoe(ge_in, 16.0)}
    train_heldoffset = {"greedy": metrics(ge_ho), "learned": metrics(le_ho),
                        "dqoe16": qoe(le_ho, 16.0) - qoe(ge_ho, 16.0)}

    verdict = "ADOPT" if primary_pass else "KILL"

    # ---- fold in the clairvoyant in-set-optimality diagnostic if present ------
    diag_path = os.path.join(_HERE, "u2_target_policy_diag.json")
    in_set_diag = None
    if os.path.exists(diag_path):
        dj = json.load(open(diag_path))
        in_set_diag = {
            "clairvoyant_target_beats_greedy": dj.get("clairvoyant_target_beats_greedy"),
            "dqoe16_target_minus_greedy": {k: v["dqoe16_target_minus_greedy"]
                                           for k, v in dj.get("by_offsets", {}).items()},
            "conclusion": dj.get("conclusion"),
        }

    report = {
        "experiment": "U2 constrained learned in-set selector",
        "config": args.config, "selector_cfg": sel_cfg,
        "delta": DELTA, "tau": TAU, "horizon": HORIZON, "max_up": MAX_UP,
        "lcb_q_mbps": lcb_q, "gate_seed": 999, "offsets": UNSEEN_OFFSETS,
        "n_per_policy": g["n_episodes"],
        "held_out_999": {"greedy": g, "learned": l,
                         "dqoe16": dqoe16, "dqoe43": l["qoe43"] - g["qoe43"],
                         "drebuf_s": l["rebuf_s"] - g["rebuf_s"],
                         "dmbps": l["mbps"] - g["mbps"]},
        "safety": {"mask_live": mask_live, "mask_from_logs": mask_log,
                   "mask_held": mask_held,
                   "greedy_chunk_rebuf_rate": gcr, "learned_chunk_rebuf_rate": lcr,
                   "greedy_rebuf_s": g["rebuf_s"], "learned_rebuf_s": l["rebuf_s"],
                   "rebuf_le_greedy": rebuf_ok},
        "overfit_check": {"train_insample": train_insample,
                          "train_heldoffset": train_heldoffset,
                          "held_out_999_dqoe16": dqoe16,
                          "note": "gain should not collapse from train-insample -> 999 "
                                  "if it is genuine generalization off {7,42,123}"},
        "in_set_optimality_diagnostic": in_set_diag,
        "gate": {"primary_pass": primary_pass, "hits_target_0.1": hits_target,
                 "mask_held": mask_held, "verdict": verdict,
                 "criterion": "learned QoE@16 > greedy QoE@16 AND learned rebuf <= greedy rebuf"},
    }
    json.dump(report, open(args.out, "w"), indent=2, default=float)

    # ---- console summary ------------------------------------------------------
    print("=" * 92)
    print(f"U2 HELD-OUT GATE  seed 999, offsets {UNSEEN_OFFSETS}, n={g['n_episodes']} "
          f"(config {args.config}, tau={TAU}, H={HORIZON}, delta={DELTA})")
    print("=" * 92)
    print(f"{'policy':<10}{'QoE@16':>9}{'QoE@4.3':>9}{'rebuf_s':>9}{'Mb/s':>7}"
          f"{'chunk_rebuf%':>13}")
    for nm, mm in (("greedy", g), ("learned", l)):
        print(f"{nm:<10}{mm['qoe16']:>9.3f}{mm['qoe43']:>9.3f}{mm['rebuf_s']:>9.3f}"
              f"{mm['mbps']:>7.2f}{100*mm['chunk_rebuf_rate']:>12.2f}%")
    print(f"\ndelta(learned-greedy):  QoE@16={dqoe16:+.3f}  QoE@4.3={l['qoe43']-g['qoe43']:+.3f}"
          f"  rebuf={l['rebuf_s']-g['rebuf_s']:+.3f}s  Mb/s={l['mbps']-g['mbps']:+.2f}")
    print(f"SAFETY: mask held = {mask_held}  (live viol={mask_live['cum_mask_violations']}/"
          f"{mask_live['cum_actions']}, log viol={mask_log['mask_violations']}/"
          f"{mask_log['decisions']}, empty-safe fallbacks={mask_log['empty_safe_fallbacks']})")
    print(f"        learned rebuf {l['rebuf_s']:.3f}s <= greedy {g['rebuf_s']:.3f}s : {rebuf_ok}")
    print(f"\nOVERFIT: dQoE@16  train-insample={train_insample['dqoe16']:+.3f}  "
          f"train-heldoffset={train_heldoffset['dqoe16']:+.3f}  held-out-999={dqoe16:+.3f}")
    print(f"\nPRIMARY gate pass = {primary_pass}  (hits +0.1 target = {hits_target})")
    print(f"VERDICT: {verdict}")
    print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
