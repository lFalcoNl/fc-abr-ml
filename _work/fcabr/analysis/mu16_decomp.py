"""
mu16_decomp.py -- P1(d): matched-information decomposition at mu=R_max=16 and the
4.54-vs-4.57 reconciliation. Deterministic re-score of FROZEN assets (frozen LCB
heads, frozen actor.pt, frozen seed-999 traces): no Docker, no training, no browser.

Reproduces the frozen sim anchors (poc2_results.json, metric_sensitivity_mu16.txt)
as a correctness gate, then adds the throughput-only-LCB arm at mu=16 to give the
three-way decomposition:
    certificate-alone (thr-only LCB)  vs  certificate+telemetry (precursor LCB)  vs  Pensieve.

Writes _work/fcabr/analysis/results/mu16_decomp.json.
"""
from __future__ import annotations
import json, os, sys
import numpy as np
import torch

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PENS = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_FCABR, _PENS):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import load_video_sizes, VIDEO_BIT_RATE_KBPS, M_IN_K  # noqa: E402
from model import ActorNetwork  # noqa: E402
from evaluate import TorchActorPolicy  # noqa: E402
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import run, UNSEEN_OFFSETS, CLIFFS  # noqa: E402

HEADLINE = dict(delta=0.30, horizon=1, max_up=7)
LADDER_RMAX = 16.0  # committed scorer R_max = LADDER[-1]/1000


def qoe_at_mu(eps, mu):
    """Aggregate per-chunk QoE q(Mb/s) - mu*rebuf - |dq|, recomputed (matches
    metric_sensitivity.qoe_at_mu and the committed linear-QoE convention)."""
    vals = []
    for ep in eps:
        pc = ep["per_chunk"]
        tot = 0.0
        prevq = 0
        for c in pc:
            q = VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K
            qp = VIDEO_BIT_RATE_KBPS[prevq] / M_IN_K
            tot += q - mu * c["rebuf"] - abs(q - qp)
            prevq = c["quality"]
        vals.append(tot / len(pc))
    return float(np.mean(vals))


def rtt_premise_check(eps, horizon):
    """Empirical RTT-premise miscoverage: fraction of mid-play decisions whose
    rtt_ub (from the cert_log) was exceeded by the realised RTT within the horizon.
    The sim per_chunk does not store RTT, so this is measured where the cert_log
    carries rtt_ub_s and the env tel carries rtt; if unavailable returns None."""
    # sim episodes here don't carry future realised RTT per chunk -> not computable
    # from these fields; the browser sidecars carry rtt_meas vs rtt_ub (see gate).
    return None


def main():
    vs = load_video_sizes()
    actor = ActorNetwork()
    actor.load_state_dict(torch.load(os.path.join(_PENS, "actor.pt"), map_location="cpu"))
    actor.eval()

    # calibration data (seed 123) -> CQR offsets for both heads at headline delta
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)
    Xt, yt = to_xy(rows_cal, use_precursor=False)

    env = PrecursorEnv(load_precursor_traces(allowed_seeds=(999,)), vs,
                       random_start=False, seed=4242)

    lcb_p = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8)
    lcb_t = load_lcb(os.path.join(_FCABR, "models", "lcb_thr"), window=8)
    lcb_p.q = cqr_lower_offset(lcb_p.model, lcb_p.scaler, Xp, yp, HEADLINE["delta"])
    lcb_t.q = cqr_lower_offset(lcb_t.model, lcb_t.scaler, Xt, yt, HEADLINE["delta"])

    eps = {
        "precursor": run(env, PrecursorFCABRPolicy(vs, lcb_p, horizon=HEADLINE["horizon"],
                                                   max_up=HEADLINE["max_up"]), UNSEEN_OFFSETS),
        "thr": run(env, PrecursorFCABRPolicy(vs, lcb_t, horizon=HEADLINE["horizon"],
                                             max_up=HEADLINE["max_up"]), UNSEEN_OFFSETS),
        "pensieve": run(env, TorchActorPolicy(actor, True), UNSEEN_OFFSETS),
    }

    mus = [4.3, 15.0, 16.0]
    table = {arm: {f"mu_{mu}": round(qoe_at_mu(e, mu), 6) for mu in mus}
             for arm, e in eps.items()}

    # --- anchor verification (must reproduce frozen numbers) ---
    anchors = {
        "precursor_mu4.3": (table["precursor"]["mu_4.3"], 4.849195),
        "thr_mu4.3": (table["thr"]["mu_4.3"], 4.229073),
        "pensieve_mu4.3": (table["pensieve"]["mu_4.3"], 5.182200),
        "precursor_mu16": (table["precursor"]["mu_16.0"], 4.541),
        "pensieve_mu16": (table["pensieve"]["mu_16.0"], 4.301),
    }
    checks = {k: {"got": round(g, 6), "expected": e,
                  "match": abs(g - e) < (0.001 if e != round(e, 3) else 0.001)}
              for k, (g, e) in anchors.items()}
    all_match = all(v["match"] for v in checks.values())

    # --- reconciliation of 4.54 vs 4.57 ---
    reconcile = {
        "candidate_4.54": {"value": table["precursor"]["mu_16.0"],
                           "source": "precursor H1 QoE at mu=R_max=16 (seed 999, n=40)",
                           "is_headline_at_Rmax": True},
        "candidate_4.57": {"value": table["precursor"]["mu_15.0"],
                           "source": "precursor H1 QoE at mu=15 (neighbouring sweep row, "
                                     "metric_sensitivity_mu16.txt line mu=15.0=4.567); NOT mu=R_max",
                           "is_headline_at_Rmax": False},
        "also_4.571_in_select_results": {
            "value": 4.571327,
            "source": "select_results.json grid delta=0.3/max_up=7/H=2 at mu=4.3 on "
                      "TRAINING-seed grid n=120; a different config, seed set, and mu",
            "is_headline_at_Rmax": False},
        "reconciled_single_number": table["precursor"]["mu_16.0"],
        "reconciled_note": "The one sim headline QoE at the scorer's primary weight "
                           "mu=R_max=16 on held-out seed 999 is the precursor H1 value; "
                           "4.57 is the mu=15 neighbour, 4.571 is a training-grid mu=4.3 "
                           "value. Use 4.541.",
    }

    decomp_mu16 = {
        "certificate_alone_thr": table["thr"]["mu_16.0"],
        "certificate_plus_telemetry_precursor": table["precursor"]["mu_16.0"],
        "pensieve": table["pensieve"]["mu_16.0"],
        "telemetry_gain_thr_to_precursor": round(table["precursor"]["mu_16.0"]
                                                 - table["thr"]["mu_16.0"], 6),
        "precursor_minus_pensieve": round(table["precursor"]["mu_16.0"]
                                          - table["pensieve"]["mu_16.0"], 6),
    }

    out = {
        "config": HEADLINE, "seed": 999, "n_per_policy": len(eps["precursor"]),
        "mu_R_max": LADDER_RMAX,
        "qoe_table": table,
        "anchor_checks": checks, "all_anchors_match": all_match,
        "decomposition_mu16": decomp_mu16,
        "reconciliation_4.54_vs_4.57": reconcile,
    }
    os.makedirs(os.path.join(_HERE, "results"), exist_ok=True)
    p = os.path.join(_HERE, "results", "mu16_decomp.json")
    json.dump(out, open(p, "w"), indent=2, default=float)
    print(json.dumps({"all_anchors_match": all_match, "decomposition_mu16": decomp_mu16,
                      "reconciled": reconcile["reconciled_single_number"]}, indent=2))
    print("wrote", p)


if __name__ == "__main__":
    main()
