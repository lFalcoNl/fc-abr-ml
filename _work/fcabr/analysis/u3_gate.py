"""
u3_gate.py -- held-out gate for the TEMPORAL (GRU) LCB vs the CURRENT quantile-MLP
LCB, both plugged UNCHANGED into SoftPrecursorFCABRPolicy.

Pre-registration: _work/preregistration/p12_temporal_lcb.md.
Held-out seed 999, unseen offsets {17,41,73,101}, n = 40, committed linear QoE,
MU_REBUF = 16, delta = 0.2. tau in {0 (hard cert), 1.0 (soft)}, H in {1, 5}.

Both LCBs are calibrated IDENTICALLY: CQR offset recomputed on seed-123 collect
rows at delta = 0.2 (exactly as eval_soft.py / p7_control_mu16.py). The GRU was
trained on {7,42,123}; the frozen MLP was trained on {7,42} (spec: the GRU gets the
extra calibration seed in training -- disclosed; if it still can't win the KILL is
only stronger).

GATE (pre-registered):
  * GUARANTEE: empirical LCB coverage on 999 >= 1 - delta = 0.8. A break REJECTS the
    temporal LCB regardless of QoE.
  * TIGHTNESS: mean certified top rung + mean bitrate, GRU vs MLP.
  * PRIMARY: QoE@16 up vs the MLP LCB at rebuffer <= MLP's. Target +0.1.
KILL if no held-out QoE gain at kept coverage: keep the current MLP LCB.

Eval seeds {8,29,47,61,13,37,71,91} are NEVER loaded (loader leakage guard active).
"""

from __future__ import annotations

import json
import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PEN = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_HERE, _FCABR, _PEN):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import numpy as _np  # noqa
from sim import load_video_sizes, VIDEO_BIT_RATE_KBPS, M_IN_K  # noqa: E402
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from soft_certificate import SoftPrecursorFCABRPolicy, certified_safe_set_soft  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import episode, run, cert_diag, UNSEEN_OFFSETS  # noqa: E402

from u3_temporal_lcb import (  # noqa: E402
    load_temporal_lcb, collect_seq, seqs_labels,
)

DELTA = 0.20
CONFIGS = [(1, 7), (5, 3)]     # (horizon H, max_up) -- same as eval_soft / p7
TAUS = [0.0, 1.0]              # hard certificate (tau=0) AND soft (tau=1.0)


# --------------------------------------------------------------------------- #
# Logging soft policy: byte-identical decisions to SoftPrecursorFCABRPolicy plus
# a per-decision certificate log (so cert_diag can measure coverage & cert-top).
# soft_certificate.py is NOT modified.
# --------------------------------------------------------------------------- #

class LoggingSoftPolicy(SoftPrecursorFCABRPolicy):
    def __call__(self, state, obs, last_quality):
        tel = obs.get("tel") if isinstance(obs, dict) else None
        if tel is not None and obs.get("delay", 0.0) > 0.0:
            self.lcb.observe(tel)
            self.i += 1
        bw_lcb = self.lcb.lcb()
        rtt_ub = self.lcb.rtt_ub() if hasattr(self.lcb, "rtt_ub") else 0.0
        b0 = float(obs["buffer"])
        sizes_h = self._horizon_sizes(self.i)
        safe = certified_safe_set_soft(b0, bw_lcb, rtt_ub, sizes_h, self.horizon, self.tau)
        safe_rungs = np.nonzero(safe)[0]
        top = int(safe_rungs.max()) if safe_rungs.size else 0
        chosen = top
        if self.smooth and top > last_quality + self.max_up:
            chosen = last_quality + self.max_up
        self.log.append({"i": self.i,
                         "bw_lcb_bps": float(bw_lcb) if bw_lcb is not None else None,
                         "rtt_ub_s": float(rtt_ub),
                         "certified_top": top,
                         "safe_set_size": int(safe_rungs.size),
                         "chosen": int(chosen)})
        return int(chosen)


# --------------------------------------------------------------------------- #
# Committed linear-QoE recomputation (no re-sim), same as eval_soft / p7
# --------------------------------------------------------------------------- #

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


def mean_cert_top(eps):
    """Mean certified top rung over mid decisions (non-None LCB)."""
    vals = []
    for ep in eps:
        for e in ep.get("cert_log", []):
            if e.get("bw_lcb_bps") is not None:
                vals.append(e["certified_top"])
    return float(np.mean(vals)) if vals else float("nan")


def metrics(eps, H):
    d = cert_diag(eps, H)
    return {"qoe16": qoe(eps, 16.0), "qoe43": qoe(eps, 4.3), "rebuf_s": rb(eps),
            "mbps": mbps(eps), "cert_top": mean_cert_top(eps),
            "coverage_nextchunk": d["coverage"], "coverage_horizon": d["horizon_coverage"],
            "coverage_n": d["coverage_n"], "violation_rate": d["violation_rate"]}


def main():
    vs = load_video_sizes()

    # --- identical CQR calibration data on seed 123 (both LCBs) --------------- #
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect_seq(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)         # MLP features
    seqs_cal, yc = seqs_labels(rows_cal)                  # GRU sequences
    assert np.allclose(yp, yc, atol=1e-12), "MLP/GRU calibration labels must match"

    # --- current MLP LCB: recalibrate q at delta=0.2 on {123} (as p7) -------- #
    mlp = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8)
    mlp.q = cqr_lower_offset(mlp.model, mlp.scaler, Xp, yp, DELTA)

    # --- temporal GRU LCB: recalibrate q at delta=0.2 on the SAME {123} rows -- #
    gru = load_temporal_lcb(os.path.join(_HERE, "models_u3", "temporal_lcb"), window=8)
    gru.recalibrate(seqs_cal, yc, DELTA)

    print(f"CQR offsets (delta={DELTA}, seed 123):  MLP q={mlp.q:.4f} Mb/s   "
          f"GRU q={gru.q:.4f} Mb/s")

    env = PrecursorEnv(load_precursor_traces(allowed_seeds=(999,)), vs,
                       random_start=False, seed=4242)

    # --- sanity: LoggingSoftPolicy(tau=0) == hard FC-ABR (faithful subclass) -- #
    hard = run(env, PrecursorFCABRPolicy(vs, mlp, horizon=1, max_up=7), UNSEEN_OFFSETS)
    soft0 = run(env, LoggingSoftPolicy(vs, mlp, horizon=1, max_up=7, tau=0.0), UNSEEN_OFFSETS)
    sanity = abs(qoe(hard, 16.0) - qoe(soft0, 16.0))
    print(f"SANITY LoggingSoft(tau=0) vs hard FC-ABR H1: |dQoE@16|={sanity:.5f} (must be ~0)")

    out = {"delta": DELTA, "seed": 999, "offsets": UNSEEN_OFFSETS,
           "mlp_q_mbps": mlp.q, "gru_q_mbps": gru.q,
           "sanity_tau0_vs_hard_dqoe16": sanity, "configs": {}}

    print("\n" + "=" * 100)
    print("HELD-OUT GATE  seed 999, unseen offsets, n=40  (MU_REBUF=16, delta=0.2)")
    print("=" * 100)
    header = (f"{'H':>2} {'tau':>4} {'LCB':>4} {'QoE@16':>8} {'QoE@4.3':>8} "
             f"{'rebuf_s':>8} {'Mb/s':>6} {'certTop':>8} {'cov_nc':>7} {'cov_H':>7} "
             f"{'dQoE16':>8}")
    print(header)

    verdict_rows = []
    for H, mu_up in CONFIGS:
        for tau in TAUS:
            eps_mlp = run(env, LoggingSoftPolicy(vs, mlp, horizon=H, max_up=mu_up, tau=tau), UNSEEN_OFFSETS)
            eps_gru = run(env, LoggingSoftPolicy(vs, gru, horizon=H, max_up=mu_up, tau=tau), UNSEEN_OFFSETS)
            m_mlp = metrics(eps_mlp, H)
            m_gru = metrics(eps_gru, H)
            dq16 = m_gru["qoe16"] - m_mlp["qoe16"]
            rebuf_ok = m_gru["rebuf_s"] <= m_mlp["rebuf_s"] + 1e-9
            cov_ok = m_gru["coverage_nextchunk"] >= (1.0 - DELTA) - 1e-9
            cov_ok_h = m_gru["coverage_horizon"] >= (1.0 - DELTA) - 1e-9
            key = f"H{H}_tau{tau}"
            out["configs"][key] = {"H": H, "max_up": mu_up, "tau": tau,
                                   "mlp": m_mlp, "gru": m_gru,
                                   "dqoe16": dq16, "dqoe43": m_gru["qoe43"] - m_mlp["qoe43"],
                                   "dmbps": m_gru["mbps"] - m_mlp["mbps"],
                                   "dcert_top": m_gru["cert_top"] - m_mlp["cert_top"],
                                   "gru_rebuf_le_mlp": bool(rebuf_ok),
                                   "gru_coverage_ge_0.8_nextchunk": bool(cov_ok),
                                   "gru_coverage_ge_0.8_horizon": bool(cov_ok_h)}
            verdict_rows.append((H, tau, dq16, rebuf_ok, cov_ok, cov_ok_h, m_gru, m_mlp))
            for lbl, m in (("MLP", m_mlp), ("GRU", m_gru)):
                dq = dq16 if lbl == "GRU" else 0.0
                print(f"{H:>2} {tau:>4.1f} {lbl:>4} {m['qoe16']:>8.3f} {m['qoe43']:>8.3f} "
                      f"{m['rebuf_s']:>8.3f} {m['mbps']:>6.2f} {m['cert_top']:>8.3f} "
                      f"{m['coverage_nextchunk']:>7.3f} {m['coverage_horizon']:>7.3f} "
                      f"{dq if lbl=='GRU' else 0.0:>8.3f}")

    # --- verdict --------------------------------------------------------------#
    all_cov_ok = all(r[4] for r in verdict_rows)          # next-chunk coverage kept
    all_cov_ok_h = all(r[5] for r in verdict_rows)        # horizon coverage kept
    # a QoE win = dQoE16>0 at rebuffer<=MLP AND coverage kept, in that config
    wins = [(H, tau, dq) for (H, tau, dq, rok, cok, cokh, mg, mm) in verdict_rows
            if dq > 1e-6 and rok and cok]
    hits_target = [(H, tau, dq) for (H, tau, dq) in wins if dq >= 0.1 - 1e-9]
    best_dq = max((r[2] for r in verdict_rows), default=float("-inf"))

    if not all_cov_ok:
        conclusion = ("REJECT (coverage break): the temporal LCB's empirical coverage on "
                      "999 falls below 1-delta=0.8 in at least one config; invalid regardless "
                      "of QoE. Keep the MLP LCB.")
        adopt = False
    elif hits_target:
        conclusion = (f"ADOPT: temporal LCB raises QoE@16 by >= +0.1 at kept coverage and "
                      f"rebuffer<=MLP in config(s) {[(h,t) for h,t,_ in hits_target]}.")
        adopt = True
    elif wins:
        conclusion = (f"WEAK POSITIVE (below +0.1 target): temporal LCB improves QoE@16 at kept "
                      f"coverage in {[(h,t) for h,t,_ in wins]} but the max gain {best_dq:+.3f} "
                      f"is under the pre-registered +0.1 target -> KILL (keep MLP LCB).")
        adopt = False
    else:
        conclusion = (f"KILL (honest negative): no held-out QoE@16 gain at kept coverage and "
                      f"rebuffer<=MLP (best dQoE16={best_dq:+.3f}). The current quantile-MLP LCB "
                      f"is already tight in sim; keep it. Matches U2: greedy-top is in-set optimal, "
                      f"so gains only come from a strictly tighter LCB, which the GRU does not deliver.")
        adopt = False

    out["verdict"] = {"adopt": adopt,
                      "all_configs_coverage_ge_0.8_nextchunk": all_cov_ok,
                      "all_configs_coverage_ge_0.8_horizon": all_cov_ok_h,
                      "qoe_wins_cov_kept_rebuf_safe": [{"H": h, "tau": t, "dqoe16": round(dq, 4)} for h, t, dq in wins],
                      "hits_plus0.1_target": [{"H": h, "tau": t, "dqoe16": round(dq, 4)} for h, t, dq in hits_target],
                      "best_dqoe16": best_dq,
                      "conclusion": conclusion}

    print("\n" + "-" * 100)
    print(f"coverage kept (all configs, next-chunk >=0.8): {all_cov_ok}   (horizon >=0.8: {all_cov_ok_h})")
    print(f"best dQoE@16 (GRU - MLP) across configs: {best_dq:+.3f}")
    print(f"VERDICT: {'ADOPT' if adopt else 'KILL/REJECT'}")
    print(f"  {conclusion}")

    with open(os.path.join(_HERE, "u3_gate.json"), "w") as fh:
        json.dump(out, fh, indent=2, default=float)
    print("\nwrote analysis/u3_gate.json")


if __name__ == "__main__":
    main()
