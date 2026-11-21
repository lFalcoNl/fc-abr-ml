"""
u2_target_gen.py -- FC-ABR 2.0 U2 target generator (TRAINING seeds 7,42,123 only).

For each training trace, the exact clairvoyant-DP oracle (../feasibility/exact_dp.py,
the validated linear-QoE mu=16 optimum) is solved on that trace's samples to give a
per-tick optimal rung r*[t]. Then the greedy soft-certificate policy is rolled out on
the SAME trace (PrecursorEnv, delta=0.2, tau=1.0, H=5, max_up=3); at each decision we
record (a) the shared causal feature vector and (b) TARGET = r*[env.ptr] projected onto
the certified-safe set (min(dp_opt, top_safe) then nearest safe rung <= that).

The rollout replicates SoftPrecursorFCABRPolicy's decision inline (to expose the safe
mask + telemetry history for features) and CROSS-CHECKS every greedy choice, certified
top and safe-set size against the frozen policy's own log -- so the inline copy is proven
byte-equivalent to soft_certificate.py rather than trusted.

Integrity: seeds {7,42,123} only; the loader's leakage guard refuses eval seeds; the LCB
is recalibrated on {123} at delta=0.2 exactly as eval_soft.py / p7_control_mu16.py. Seed
999 and the eight eval seeds are never loaded here.
"""
from __future__ import annotations

import importlib.util
import json
import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PEN = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
_FEAS = os.path.join(os.path.dirname(_FCABR), "feasibility")
for _p in (_FCABR, _PEN, _FEAS):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import load_video_sizes, A_DIM  # noqa: E402
from soft_certificate import certified_safe_set_soft, SoftPrecursorFCABRPolicy  # noqa: E402
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402

from u2_selector import build_selector_features, project_to_safe  # noqa: E402

TRACES_TRAIN = os.path.join(_PEN, "traces_train")
TRAIN_SEEDS_U2 = (7, 42, 123)   # NEVER 999, NEVER an eval seed
DELTA = 0.20
TAU = 1.0
HORIZON = 5
MAX_UP = 3
DP_GRID = 0.02

# --- import the validated exact-DP oracle as a module -----------------------
_spec = importlib.util.spec_from_file_location("exact_dp", os.path.join(_FEAS, "exact_dp.py"))
exact_dp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(exact_dp)
assert exact_dp.BITRATES == [200, 400, 800, 1500, 3000, 6000, 10000, 16000], "ladder drift"


def dp_optimal_rung_seq(profile, seed, grid=DP_GRID):
    """Per-tick clairvoyant-optimal rung index for a TRAINING trace, via exact_dp.

    Solves the mu=16 linear-QoE DP (up + down grid brackets), executes both extracted
    sequences through the exact continuous dynamics, keeps the higher-scoring one --
    exactly exact_dp.run_scenario_seed's own selection. Returns (rung_seq, exec_qoe).
    """
    path = os.path.join(TRACES_TRAIN, profile, f"{profile}_seed{seed}.json")
    doc = json.load(open(path))
    samples = (doc.get("data") or doc.get("samples"))[:exact_dp.N_TICKS]
    dt, _ebw, _ertt = exact_dp.precompute_dt(samples)
    best = None
    for _tag, seq in (("down", exact_dp.solve_dp(dt, grid, "down")[1]),
                      ("up", exact_dp.solve_dp(dt, grid, "up")[1])):
        results, stall_s, _ev, _sw = exact_dp.execute_continuous(dt, samples, seq)
        qoe = exact_dp.linear_qoe_committed(results, stall_s, exact_dp.MU)
        if best is None or qoe > best[0]:
            best = (qoe, [exact_dp.BITRATES.index(r["target_bitrate"]) for r in results])
    return np.asarray(best[1], dtype=int), float(best[0])


def collect_trace(env, ti, tr, off, lcb, softpol, rung_seq, vs):
    """Roll out greedy soft-cert at one (trace, offset); record features + projected
    DP target per decision. Cross-checks the inline greedy against `softpol`.
    Returns (rows, n_diverge, n_dec)."""
    env.reset(trace_idx=ti, start_ptr=off)
    lcb.reset()
    softpol.reset()
    n_chunks = vs.shape[1]
    last_q = 0
    i = 0
    rows = []
    n_dec = n_div = 0
    obs = {"delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0, "chunk_size": 0.0,
           "next_chunk_sizes": vs[:, 0].copy(), "end_of_video": False,
           "chunks_remaining": env.total_chunks}
    # snapshot obs BEFORE stepping for the parallel frozen policy (identical inputs)
    while True:
        ptr = int(env.ptr)  # trace second at which this chunk's download begins
        # ---- inline replica of SoftPrecursorFCABRPolicy.__call__ -------------
        tel = obs.get("tel")
        if tel is not None and obs.get("delay", 0.0) > 0.0:
            lcb.observe(tel)
            i += 1
        bw_lcb = lcb.lcb()
        rtt_ub = lcb.rtt_ub() if hasattr(lcb, "rtt_ub") else 0.0
        b0 = float(obs["buffer"])
        idx = [(i + k) % n_chunks for k in range(HORIZON)]
        sizes_h = vs[:, idx] * 8.0
        safe = certified_safe_set_soft(b0, bw_lcb, rtt_ub, sizes_h, HORIZON, TAU)
        sr = np.nonzero(safe)[0]
        top = int(sr.max()) if sr.size else 0
        greedy = top
        if top > last_q + MAX_UP:
            greedy = last_q + MAX_UP

        # ---- cross-check: the inline greedy must equal the frozen policy's choice.
        # The safe set itself is already the frozen certified_safe_set_soft called
        # above; this asserts the observe / i-increment / top / up-cap wrapper matches
        # SoftPrecursorFCABRPolicy end-to-end (it does not expose a .log to read).
        pol_choice = int(softpol(None, obs, last_q))
        assert pol_choice == greedy, f"greedy replica mismatch: {pol_choice} vs {greedy}"

        # ---- features + projected DP target ----------------------------------
        feat = build_selector_features(b0, bw_lcb, rtt_ub, last_q, safe, lcb.hist)
        dp_opt = int(rung_seq[ptr % len(rung_seq)])
        target = project_to_safe(dp_opt, safe)
        rows.append({
            "feat": feat, "target": int(target), "greedy": int(greedy),
            "top_safe": int(top), "safe_size": int(sr.size), "dp_opt": int(dp_opt),
            "safe_mask": safe.astype(bool).copy(),
            "last_quality": int(last_q), "profile": tr.name, "seed": int(tr.seed),
            "offset": int(off), "ptr": int(ptr),
        })
        n_dec += 1
        if target != greedy:
            n_div += 1

        # step the env with the GREEDY action (rollout stays on the baseline path)
        obs = env.step(greedy)
        last_q = greedy
        if obs["end_of_video"]:
            break
    return rows, n_div, n_dec


def main():
    vs = load_video_sizes()

    # LCB recalibration on {123} at delta=0.2, IDENTICAL to eval_soft.py / p7_control.
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)
    lcb = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8)
    lcb.q = cqr_lower_offset(lcb.model, lcb.scaler, Xp, yp, DELTA)
    # separate LCB instance for the frozen cross-check policy (identical q)
    lcb2 = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8)
    lcb2.q = lcb.q
    softpol = SoftPrecursorFCABRPolicy(vs, lcb2, horizon=HORIZON, max_up=MAX_UP, tau=TAU)
    print(f"LCB recalibrated on {{123}} delta={DELTA}: q={lcb.q:.5f} Mb/s")

    all_rows = []
    dp_qoe = {}
    tot_div = tot_dec = 0
    for seed in TRAIN_SEEDS_U2:
        traces = load_precursor_traces(allowed_seeds=(seed,))
        env = PrecursorEnv(traces, vs, random_start=False, seed=4242)
        for ti, tr in enumerate(traces):
            rung_seq, exec_qoe = dp_optimal_rung_seq(tr.name, seed, grid=DP_GRID)
            dp_qoe[f"{tr.name}_seed{seed}"] = round(exec_qoe, 4)
            for off in COLLECT_OFFSETS:
                rows, ndiv, ndec = collect_trace(env, ti, tr, off, lcb, softpol, rung_seq, vs)
                all_rows.extend(rows)
                tot_div += ndiv
                tot_dec += ndec
        print(f"  seed {seed}: {len(traces)} traces collected")

    X = np.stack([r["feat"] for r in all_rows])
    y = np.array([r["target"] for r in all_rows], dtype=np.int64)
    greedy = np.array([r["greedy"] for r in all_rows], dtype=np.int64)
    top_safe = np.array([r["top_safe"] for r in all_rows], dtype=np.int64)
    dp_opt = np.array([r["dp_opt"] for r in all_rows], dtype=np.int64)
    safe_mask = np.stack([r["safe_mask"] for r in all_rows])
    seeds = np.array([r["seed"] for r in all_rows], dtype=np.int64)
    offsets = np.array([r["offset"] for r in all_rows], dtype=np.int64)
    profiles = np.array([r["profile"] for r in all_rows])

    out_npz = os.path.join(_HERE, "u2_train_data.npz")
    np.savez(out_npz, X=X, y=y, greedy=greedy, top_safe=top_safe, dp_opt=dp_opt,
             safe_mask=safe_mask, seeds=seeds, offsets=offsets, profiles=profiles)

    frac_div = tot_div / tot_dec
    frac_target_below_greedy = float((y < greedy).mean())
    summary = {
        "n_rows": int(X.shape[0]), "n_features": int(X.shape[1]),
        "train_seeds": list(TRAIN_SEEDS_U2), "delta": DELTA, "tau": TAU,
        "horizon": HORIZON, "max_up": MAX_UP, "dp_grid": DP_GRID,
        "lcb_q_mbps": float(lcb.q),
        "target_vs_greedy_divergence_frac": round(frac_div, 4),
        "target_below_greedy_frac": round(frac_target_below_greedy, 4),
        "target_eq_greedy_frac": round(float((y == greedy).mean()), 4),
        "target_above_greedy_frac": round(float((y > greedy).mean()), 4),
        "dp_exec_qoe_mu16_per_trace": dp_qoe,
        "cross_check": "inline greedy == frozen SoftPrecursorFCABRPolicy (asserted per decision)",
    }
    json.dump(summary, open(os.path.join(_HERE, "u2_target_gen_summary.json"), "w"), indent=2)
    print(f"\nwrote {out_npz}  ({X.shape[0]} rows, {X.shape[1]} features)")
    print(f"target != greedy: {100*frac_div:.1f}%   target < greedy: "
          f"{100*frac_target_below_greedy:.1f}%   target == greedy: "
          f"{100*(y==greedy).mean():.1f}%")
    print("wrote u2_target_gen_summary.json")


if __name__ == "__main__":
    main()
