"""
p6_placement_staleness.py -- P6 decision-loop placement: certificate VALIDITY vs
decision staleness. OPUS_MAX_PLAN item P6 (sim part).

Pre-registration: _work/preregistration/p6_placement_staleness.md (LOCKED before this run).

What this does
--------------
Injects one-way decision staleness L into the FC-ABR decision loop of the chunk
simulator and measures certificate-violation rate, stall seconds, and QoE per L
over the LOCKED grid, on sim held-out seed 999.

Staleness model (faithful to "compute on state L old, apply action late"):
The policy evaluates the LCB + certificate on the buffer/telemetry AS OBSERVED at
the decision epoch (b0) and picks a rung. The chosen request then reaches the
player L seconds late: StaleEnv.step() prepends an L-second wait to the chunk's
service -- the trace read head advances by L, delay accrues L, and the buffer is
charged L of drain BEFORE the RTT + download. The certificate is computed with NO
knowledge of L (placement latency is exogenous, unmodeled by the controller). So
the certified worst-case buffer trajectory no longer lower-bounds the true one by
up to H*L, which is precisely what can break the stall-freedom guarantee.

Tick-granularity finding (judge-flagged feasibility bottleneck)
---------------------------------------------------------------
Trace channel resolution = 1000 ms samples; decision cadence = per chunk = 4004 ms.
Both far exceed the edge range (10-50 ms). The DECISION-STATE-staleness component
(which chunk-epoch state the policy reads) is therefore NULL below the ~4 s chunk
interval and is unrepresentable in this sim (deferred to the Phase-2 browser shim).
The ACTION-APPLICATION-latency component IS representable in continuous float
arithmetic at any L and is what this sim measures. Claim restricted accordingly.
"""

from __future__ import annotations

import json
import os
import sys

import numpy as np
import torch

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PENSIEVE_DIR = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_FCABR, _PENSIEVE_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import (StateBuilder, load_video_sizes, linear_qoe,  # noqa: E402
                 VIDEO_BIT_RATE_KBPS, M_IN_K, A_DIM,
                 SEGMENT_DURATION_S, BUFFER_THRESH_S, DRAIN_BUFFER_SLEEP_S)
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import (cert_diag, agg, per_trace,  # noqa: E402
                                DIFFICULTY, CLIFFS, UNSEEN_OFFSETS, REBUF_TOL)

# LOCKED grids (from the pre-registration)
PRIMARY_L_MS = [0, 10, 25, 50, 100, 200, 300]
EXTENDED_L_MS = [500, 750, 1000, 1500, 2000]

# Certificate operating points (from headline_precursor.py)
GUARANTEE = dict(delta=0.20, horizon=5, max_up=3)   # primary object (multi-step certificate)
HEADLINE = dict(delta=0.30, horizon=1, max_up=7)    # secondary


class StaleEnv(PrecursorEnv):
    """PrecursorEnv with a per-chunk decision-staleness pre-wait of stale_s seconds.

    Byte-identical to PrecursorEnv when stale_s == 0.0 (verified in main()). The
    only change: an L-second wall-clock wait is prepended to each chunk's service,
    advancing the trace and draining the buffer before the RTT+download, modelling
    an action that reaches the player L s after the decision epoch.
    """

    def __init__(self, *args, stale_s: float = 0.0, **kw):
        self.stale_s = float(stale_s)
        super().__init__(*args, **kw)

    def step(self, quality: int):
        assert 0 <= quality < A_DIM
        tr = self.trace
        n = len(tr.bw_kbps)
        size_bytes = self.video_sizes[quality, self.chunk_idx % self.video_sizes.shape[1]]
        remaining_bits = size_bytes * 8.0
        total_bits = remaining_bits

        # --- placement/decision staleness: action applied stale_s late ----------
        # The request is held pending the late action; the player keeps draining.
        delay_s = 0.0
        if self.stale_s > 0.0:
            delay_s += self.stale_s
            self._advance(self.stale_s)

        # --- RTT paid once (read AFTER the staleness advance, as in a real loop) -
        rtt_ms = tr.rtt_ms[self.ptr]
        rtt_s = rtt_ms / 1000.0
        delay_s += rtt_s
        self._advance(rtt_s)

        # --- integrate the trace until the chunk drains; weight precursors ------
        wq = wl = wc = wj = wsum = 0.0
        while True:
            bw_bps = tr.bw_kbps[self.ptr] * 1000.0
            bits_this_sample = bw_bps * self.frac_left_s
            if bits_this_sample >= remaining_bits:
                used_s = remaining_bits / bw_bps
                delay_s += used_s
                wq += used_s * tr.queue_ms[self.ptr]
                wl += used_s * tr.loss_frac[self.ptr]
                wc += used_s * tr.cross_frac[self.ptr]
                wj += used_s * tr.jitter_ms[self.ptr]
                wsum += used_s
                self.frac_left_s -= used_s
                if self.frac_left_s <= 1e-9:
                    self.ptr = (self.ptr + 1) % n
                    self.frac_left_s = 1.0
                break
            remaining_bits -= bits_this_sample
            delay_s += self.frac_left_s
            wq += self.frac_left_s * tr.queue_ms[self.ptr]
            wl += self.frac_left_s * tr.loss_frac[self.ptr]
            wc += self.frac_left_s * tr.cross_frac[self.ptr]
            wj += self.frac_left_s * tr.jitter_ms[self.ptr]
            wsum += self.frac_left_s
            self.ptr = (self.ptr + 1) % n
            self.frac_left_s = 1.0

        # --- buffer dynamics (identical form to base) ---------------------------
        rebuf_s = max(0.0, delay_s - self.buffer_s)
        self.buffer_s = max(0.0, self.buffer_s - delay_s) + SEGMENT_DURATION_S

        sleep_s = 0.0
        if self.buffer_s > BUFFER_THRESH_S:
            drain_s = self.buffer_s - BUFFER_THRESH_S
            sleep_s = np.ceil(drain_s / DRAIN_BUFFER_SLEEP_S) * DRAIN_BUFFER_SLEEP_S
            self.buffer_s -= sleep_s
            self._advance(sleep_s)

        self.chunk_idx += 1
        self.last_quality = quality
        end_of_video = self.chunk_idx >= self.total_chunks
        nxt = self.chunk_idx % self.video_sizes.shape[1]
        next_sizes = self.video_sizes[:, nxt].copy()

        drain_s = max(delay_s - rtt_s - self.stale_s, 1e-9)
        g_bps = total_bits / drain_s
        inv = (1.0 / wsum) if wsum > 1e-12 else 0.0

        return {
            "delay": delay_s, "sleep": sleep_s, "buffer": self.buffer_s,
            "rebuf": rebuf_s, "chunk_size": size_bytes, "next_chunk_sizes": next_sizes,
            "end_of_video": end_of_video, "chunks_remaining": self.total_chunks - self.chunk_idx,
            "tel": {"g_bps": float(g_bps), "rtt_ms": float(rtt_ms),
                    "queue_ms": float(wq * inv), "loss_frac": float(wl * inv),
                    "cross_frac": float(wc * inv), "jitter_ms": float(wj * inv)},
        }


def episode(env, policy, trace_idx, start_ptr=0):
    env.reset(trace_idx=trace_idx, start_ptr=start_ptr)
    sb = StateBuilder()
    state = sb.reset()
    if hasattr(policy, "reset"):
        policy.reset()
    last_quality = 0
    total_reward = total_rebuf = total_bitrate = 0.0
    switches = 0
    per_chunk = []
    obs = {"delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
           "chunk_size": 0.0, "next_chunk_sizes": env.video_sizes[:, 0].copy(),
           "end_of_video": False, "chunks_remaining": env.total_chunks}
    k = 0
    while True:
        quality = int(policy(state, obs, last_quality))
        obs = env.step(quality)
        r = linear_qoe(quality, last_quality, obs["rebuf"])
        total_reward += r
        total_rebuf += obs["rebuf"]
        total_bitrate += VIDEO_BIT_RATE_KBPS[quality] / M_IN_K
        if quality != last_quality:
            switches += 1
        g = obs["tel"]["g_bps"] if "tel" in obs else None
        per_chunk.append({"k": k, "quality": quality, "rebuf": float(obs["rebuf"]),
                          "buffer_after": float(obs["buffer"]),
                          "g_bps": float(g) if g is not None else None})
        state = sb.update(quality, obs)
        last_quality = quality
        k += 1
        if obs["end_of_video"]:
            break
    n = len(per_chunk)
    out = {"reward_per_chunk": total_reward / n, "rebuf_s": total_rebuf,
           "mean_bitrate_mbps": total_bitrate / n, "switches": switches,
           "chunks": n, "per_chunk": per_chunk}
    if hasattr(policy, "log"):
        out["cert_log"] = [dict(e) for e in policy.log]
    return out


def run_stale(traces, vs, lcb, cfg, stale_ms, offsets):
    env = StaleEnv(traces, vs, random_start=False, seed=4242, stale_s=stale_ms / 1000.0)
    pol = PrecursorFCABRPolicy(vs, lcb, horizon=cfg["horizon"], max_up=cfg["max_up"])
    eps = []
    for i, tr in enumerate(env.traces):
        for off in offsets:
            ep = episode(env, pol, i, start_ptr=off)
            ep["trace"] = tr.name
            ep["difficulty"] = DIFFICULTY.get(tr.name, "?")
            eps.append(ep)
    return eps


def sweep_row(eps, H, stale_ms):
    a = agg(eps)
    d = cert_diag(eps, H)
    # per-trace stall onset: how many traces have any mid-play violation
    traces_with_viol = 0
    for nm in sorted({e["trace"] for e in eps}):
        sel = [e for e in eps if e["trace"] == nm]
        dd = cert_diag(sel, H)
        if dd["violations"] > 0:
            traces_with_viol += 1
    return {"L_ms": stale_ms,
            "violation_rate": d["violation_rate"],
            "violations": d["violations"], "mid_chunks": d["mid_chunks"],
            "rebuf_s": a["rebuf_s"], "mid_rebuf_s": d["mid_rebuf_s"],
            "startup_rebuf_s": d["startup_rebuf_s"],
            "qoe_per_chunk": a["reward_per_chunk"],
            "mean_bitrate_mbps": a["mean_bitrate_mbps"],
            "coverage": d["coverage"], "horizon_coverage": d["horizon_coverage"],
            "traces_with_viol": traces_with_viol}


def verify_zero_staleness_identity(traces, vs, lcb, cfg):
    """StaleEnv(stale_s=0) must reproduce PrecursorEnv byte-for-byte."""
    e0 = run_stale(traces, vs, lcb, cfg, 0.0, UNSEEN_OFFSETS)
    # baseline via the frozen PrecursorEnv path
    from evaluate_precursor import run as base_run
    base_env = PrecursorEnv(traces, vs, random_start=False, seed=4242)
    base_pol = PrecursorFCABRPolicy(vs, lcb, horizon=cfg["horizon"], max_up=cfg["max_up"])
    eb = base_run(base_env, base_pol, UNSEEN_OFFSETS)
    md = max(abs(a["rebuf_s"] - b["rebuf_s"]) + abs(a["reward_per_chunk"] - b["reward_per_chunk"])
             for a, b in zip(e0, eb))
    return md


def find_threshold(rows, delta):
    """Threshold X per the locked gate definition."""
    base = rows[0]["violation_rate"]
    x_delta = None      # first L whose violation rate exceeds the budget delta
    x_depart = None     # first L that departs base by >= 1pp and keeps rising
    prev = base
    for r in rows[1:]:
        if x_delta is None and r["violation_rate"] > delta:
            x_delta = r["L_ms"]
        if x_depart is None and (r["violation_rate"] - base) >= 0.01 and r["violation_rate"] >= prev:
            x_depart = r["L_ms"]
        prev = r["violation_rate"]
    return {"base_violation_rate": base, "X_exceeds_delta_ms": x_delta,
            "X_departs_1pp_ms": x_depart}


def is_monotone(rows):
    vr = [r["violation_rate"] for r in rows]
    return all(vr[i + 1] >= vr[i] - 1e-12 for i in range(len(vr) - 1))


def is_flat(rows):
    vr = [r["violation_rate"] for r in rows]
    rb = [r["rebuf_s"] for r in rows]
    return (max(vr) - min(vr) < 1e-9) and (max(rb) - min(rb) < 1e-6)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--extended", action="store_true",
                    help="also run the pre-declared extended L range to locate X")
    ap.add_argument("--out", default=os.path.join(_HERE, "p6_placement_staleness_results.json"))
    args = ap.parse_args()

    vs = load_video_sizes()
    traces = load_precursor_traces(allowed_seeds=(999,))

    # calibration (seed 123) to retarget the CQR offset to each config's delta,
    # exactly as headline_precursor.py does (marginal coverage holds for any target).
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)
    Xt, yt = to_xy(rows_cal, use_precursor=False)

    L_list = list(PRIMARY_L_MS) + (list(EXTENDED_L_MS) if args.extended else [])

    report = {"grid_primary_ms": PRIMARY_L_MS, "grid_extended_ms": EXTENDED_L_MS,
              "ran_extended": bool(args.extended), "seed": 999,
              "offsets": UNSEEN_OFFSETS, "n_per_L": 40,
              "tick_ms": 1000, "chunk_cadence_ms": round(SEGMENT_DURATION_S * 1000, 1),
              "configs": {"GUARANTEE": GUARANTEE, "HEADLINE": HEADLINE},
              "curves": {}}

    for cfg_name, cfg in (("GUARANTEE", GUARANTEE), ("HEADLINE", HEADLINE)):
        for tier, X, y in (("precursor", Xp, yp), ("thr", Xt, yt)):
            lcb = load_lcb(os.path.join(_FCABR, "models", f"lcb_{tier}"), window=8)
            lcb.q = cqr_lower_offset(lcb.model, lcb.scaler, X, y, cfg["delta"])
            key = f"{cfg_name}_{tier}"
            # zero-staleness identity check (only once, cheap)
            ident = verify_zero_staleness_identity(traces, vs, lcb, cfg)
            rows = []
            for L in L_list:
                eps = run_stale(traces, vs, lcb, cfg, L, UNSEEN_OFFSETS)
                rows.append(sweep_row(eps, cfg["horizon"], L))
            report["curves"][key] = {
                "config": cfg, "tier": tier,
                "zero_staleness_identity_maxdiff": ident,
                "rows": rows,
                "monotone": is_monotone(rows), "flat": is_flat(rows),
                "threshold": find_threshold(rows, cfg["delta"]),
            }
            print(f"\n=== {key}  (delta={cfg['delta']} H={cfg['horizon']} max_up={cfg['max_up']}) "
                  f"identity maxdiff={ident:.2e} ===")
            print(f"{'L(ms)':>7}{'violR':>9}{'viol':>6}{'midChk':>8}{'rebuf_s':>9}"
                  f"{'midRbf':>8}{'QoE':>8}{'Mb/s':>7}{'cov':>7}{'trViol':>7}")
            for r in rows:
                print(f"{r['L_ms']:>7}{r['violation_rate']:>9.4f}{r['violations']:>6}"
                      f"{r['mid_chunks']:>8}{r['rebuf_s']:>9.3f}{r['mid_rebuf_s']:>8.3f}"
                      f"{r['qoe_per_chunk']:>8.3f}{r['mean_bitrate_mbps']:>7.2f}"
                      f"{r['coverage']:>7.3f}{r['traces_with_viol']:>7}")
            th = report["curves"][key]["threshold"]
            print(f"  monotone={report['curves'][key]['monotone']} "
                  f"flat={report['curves'][key]['flat']} "
                  f"X(exceeds delta)={th['X_exceeds_delta_ms']}ms "
                  f"X(departs 1pp)={th['X_departs_1pp_ms']}ms")

    json.dump(report, open(args.out, "w"), indent=2, default=float)
    print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
