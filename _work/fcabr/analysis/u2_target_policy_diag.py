"""
u2_target_policy_diag.py -- the DECISIVE diagnostic behind the U2 verdict.

Runs the safe-set-projected clairvoyant-DP TARGET *directly as a policy* on the TRAINING
traces (with future knowledge -- the best case any imitator of that target could reach)
and compares its committed QoE against greedy-top. If even this clairvoyant target does
not beat greedy-top at equal safety, then greedy-top is provably in-set optimal under the
soft certificate and NO learned selector imitating the target can win -- so the U2 KILL is
structural, not an imitation/architecture shortfall (and a 2nd training config is moot).

Clairvoyant future knowledge is used ONLY on training seeds {7,42,123} for this diagnostic;
it is never run on seed 999 (it could not be -- it needs the future). Seed 999 / eval seeds
are never loaded here.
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

from sim import load_video_sizes, VIDEO_BIT_RATE_KBPS, M_IN_K  # noqa: E402
from soft_certificate import certified_safe_set_soft  # noqa: E402
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import UNSEEN_OFFSETS  # noqa: E402

from u2_selector import project_to_safe  # noqa: E402
from u2_target_gen import dp_optimal_rung_seq, DELTA, TAU, HORIZON, MAX_UP, TRAIN_SEEDS_U2  # noqa: E402


def rollout(env, ti, off, lcb, vs, rung_seq, mode):
    """One episode; mode in {'greedy','target'}. Returns per_chunk list (quality,rebuf)."""
    env.reset(trace_idx=ti, start_ptr=off)
    lcb.reset()
    n_chunks = vs.shape[1]
    last_q = 0
    i = 0
    per_chunk = []
    obs = {"delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0, "chunk_size": 0.0,
           "next_chunk_sizes": vs[:, 0].copy(), "end_of_video": False,
           "chunks_remaining": env.total_chunks}
    while True:
        ptr = int(env.ptr)
        tel = obs.get("tel")
        if tel is not None and obs.get("delay", 0.0) > 0.0:
            lcb.observe(tel); i += 1
        bw_lcb = lcb.lcb()
        rtt_ub = lcb.rtt_ub() if hasattr(lcb, "rtt_ub") else 0.0
        b0 = float(obs["buffer"])
        idx = [(i + k) % n_chunks for k in range(HORIZON)]
        safe = certified_safe_set_soft(b0, bw_lcb, rtt_ub, vs[:, idx] * 8.0, HORIZON, TAU)
        sr = np.nonzero(safe)[0]
        top = int(sr.max()) if sr.size else 0
        if mode == "greedy":
            chosen = top
        else:  # target-as-policy (clairvoyant), projected onto the safe set
            chosen = project_to_safe(int(rung_seq[ptr % len(rung_seq)]), safe)
        if chosen > last_q + MAX_UP:      # identical up-cap for both
            chosen = last_q + MAX_UP
        obs = env.step(chosen)
        per_chunk.append({"quality": chosen, "rebuf": float(obs["rebuf"])})
        last_q = chosen
        if obs["end_of_video"]:
            break
    return per_chunk


def qoe(eps, mu):
    out = []
    for pc in eps:
        t = 0.0; pq = 0
        for c in pc:
            q = VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K
            qp = VIDEO_BIT_RATE_KBPS[pq] / M_IN_K
            t += q - mu * c["rebuf"] - abs(q - qp); pq = c["quality"]
        out.append(t / len(pc))
    return float(np.mean(out))


def rebuf(eps):
    return float(np.mean([sum(c["rebuf"] for c in pc) for pc in eps]))


def mbps(eps):
    return float(np.mean([np.mean([VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K for c in pc])
                          for pc in eps]))


def main():
    vs = load_video_sizes()
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)
    lcb = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8)
    lcb.q = cqr_lower_offset(lcb.model, lcb.scaler, Xp, yp, DELTA)

    out = {"delta": DELTA, "tau": TAU, "horizon": HORIZON, "max_up": MAX_UP, "by_offsets": {}}
    for tag, offsets in (("collect_offsets", COLLECT_OFFSETS), ("unseen_offsets", UNSEEN_OFFSETS)):
        g_eps, t_eps = [], []
        for seed in TRAIN_SEEDS_U2:
            traces = load_precursor_traces(allowed_seeds=(seed,))
            env = PrecursorEnv(traces, vs, random_start=False, seed=4242)
            for ti, tr in enumerate(traces):
                rung_seq, _ = dp_optimal_rung_seq(tr.name, seed)
                for off in offsets:
                    g_eps.append(rollout(env, ti, off, lcb, vs, rung_seq, "greedy"))
                    t_eps.append(rollout(env, ti, off, lcb, vs, rung_seq, "target"))
        row = {
            "greedy": {"qoe16": qoe(g_eps, 16.0), "qoe43": qoe(g_eps, 4.3),
                       "rebuf_s": rebuf(g_eps), "mbps": mbps(g_eps)},
            "clairvoyant_target": {"qoe16": qoe(t_eps, 16.0), "qoe43": qoe(t_eps, 4.3),
                                   "rebuf_s": rebuf(t_eps), "mbps": mbps(t_eps)},
            "dqoe16_target_minus_greedy": qoe(t_eps, 16.0) - qoe(g_eps, 16.0),
            "n_episodes": len(g_eps),
        }
        out["by_offsets"][tag] = row
        print(f"[{tag}] n={row['n_episodes']}")
        print(f"  greedy-top          QoE@16={row['greedy']['qoe16']:.3f}  "
              f"rebuf={row['greedy']['rebuf_s']:.3f}s  Mb/s={row['greedy']['mbps']:.2f}")
        print(f"  clairvoyant target  QoE@16={row['clairvoyant_target']['qoe16']:.3f}  "
              f"rebuf={row['clairvoyant_target']['rebuf_s']:.3f}s  "
              f"Mb/s={row['clairvoyant_target']['mbps']:.2f}")
        print(f"  => target - greedy QoE@16 = {row['dqoe16_target_minus_greedy']:+.3f} "
              f"({'target better' if row['dqoe16_target_minus_greedy'] > 0 else 'GREEDY OPTIMAL'})")
    beats = any(v["dqoe16_target_minus_greedy"] > 1e-9 for v in out["by_offsets"].values())
    out["clairvoyant_target_beats_greedy"] = bool(beats)
    out["conclusion"] = ("Even the clairvoyant safe-set-projected DP target does not beat "
                         "greedy-top on QoE@16 -> greedy-top is in-set optimal under the soft "
                         "certificate; no learned imitator can win. U2 KILL is structural."
                         if not beats else
                         "Clairvoyant target beats greedy on train -> the gap is imitation/"
                         "generalization, not the target.")
    json.dump(out, open(os.path.join(_HERE, "u2_target_policy_diag.json"), "w"), indent=2, default=float)
    print(f"\nclairvoyant target beats greedy on any offset set: {beats}")
    print("wrote u2_target_policy_diag.json")


if __name__ == "__main__":
    main()
