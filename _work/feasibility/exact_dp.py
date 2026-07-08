#!/usr/bin/env python3
"""EXACT optimal linear-QoE bound via dynamic programming over ALL rung sequences.

Purpose (diagnostic physics ceiling, NOT a training artifact):
  The 21-policy teacher sweep (ml/generate_teacher_trajectories.py policies,
  incl. the future-knowledge oracle_lookahead HEURISTIC) gives only a lower
  bound on what an ideal controller could score. This script computes the
  EXACT optimum of the cited linear QoE (Yin SIGCOMM'15 / Pensieve) over all
  8^120 rung sequences under the SAME idealized simulator dynamics, using
  full future knowledge (that is the point of an upper bound).

Dynamics replicated 1:1 from ml/generate_teacher_trajectories.py
(simulate_policy + effective_bw/effective_rtt/advance_buffer), which is the
exact code that produced the sweep trajectories:

  ladder        BITRATES = [200,400,800,1500,3000,6000,10000,16000] kbps
  chunk         SEGMENT_DURATION_S = 4.0 s of content per decision
  session       samples[:120]  (one decision per 1 s trace tick, N = 120)
  goodput       ebw = max(60, bw * queue_f * jitter_f * loss_f * cross_f * rtt_f)
                  queue_f  = 1 - clamp(queue_delay/620, 0, .62)
                  jitter_f = 1 - clamp(jitter/620, 0, .34)
                  loss_f   = 1 - clamp(loss*8, 0, .72)     (loss/100 if >1)
                  cross_f  = 1 - clamp(clamp(cross,0,1)*.36, 0, .38)
                  rtt_f    = 1 - clamp((rtt-240)/1600, 0, .16)
  latency       ertt = rtt + queue_delay + jitter*0.35 + loss*850   (ms)
  download      dt = 4.0 * R / max(ebw, 120) + ertt/1000            (s)
  stall         stall_t = max(0, dt - buffer_before)                (s)
  buffer        advance_buffer(): nxt = max(0,b-dt)+4;
                  dt>=4       -> clip(nxt, 0, 15)          (genuine drop drains)
                  b>=15       -> hold at 15                (idle-hold at target)
                  else        -> min(15, nxt + (4-dt)/max(dt,.05)*4)  (fetch-ahead)
  init          buffer0 = 6.0 s
  objective     QoE = sum(q_t)/N - 16*sum(stall_t)/N - sum_{t>=1}|q_t-q_{t-1}|/N
                  q = target bitrate in Mb/s, mu = 16 = R_max
                  (identical to committed scripts/score_linear_qoe.py::linear_qoe;
                   verified to reproduce the sweep's 7.73 / 2.94 numbers)

DP state: (tick t, buffer discretized on grid h, last rung). Buffer is the only
continuous variable. Two rounding modes bracket the TRUE continuous optimum:
  DOWN (floor to grid): pessimistic buffer -> the extracted action sequence,
       executed through the EXACT continuous dynamics, achieves >= DP_down
       (advance_buffer and -stall are monotone nondecreasing in buffer).
  UP   (ceil to grid): optimistic buffer -> DP_up >= continuous optimum
       (any continuous-optimal sequence scores >= its true value on the UP grid).
So:  exec_value  <=  EXACT OPTIMUM  <=  DP_up,  with exec_value the extracted
sequence re-simulated in continuous dynamics and scored via the committed
scorer's own linear_qoe() code path. The reported bracket width is the proof
tolerance; halving h (--stability) demonstrates grid convergence.

READ-ONLY on repo code; writes only under _work/feasibility/.

Usage:
  .venv-ml/bin/python3 _work/feasibility/exact_dp.py \
      [--scenarios home_evening_mild_congestion,fake_recovery_mobile] \
      [--seeds 8,29,47,61] [--grid 0.01] [--stability] [--emit]
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path("/Users/makohon/Desktop/PHD/AdaptiveMLStreaming")
FEAS = ROOT / "_work" / "feasibility"
TRACES = FEAS / "traces"

# ---- ladder / constants (byte-identical to ml/generate_teacher_trajectories.py)
BITRATES = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
Q = np.array(BITRATES, dtype=np.float64) / 1000.0          # Mb/s utility
NRUNG = len(BITRATES)
SEGMENT_DURATION_S = 4.0
MAX_BUFFER_S = 15.0
INITIAL_BUFFER_S = 6.0
HLS_TARGET_BUFFER_S = 15.0
MU = 16.0                                                   # R_max, Yin's principle
N_TICKS = 120
SW = np.abs(Q[:, None] - Q[None, :])                        # SW[j, p] = |q_j - q_p|

# ---- import the committed scorer's linear_qoe (same code path as the sweep)
_spec = importlib.util.spec_from_file_location(
    "score_linear_qoe", ROOT / "scripts" / "score_linear_qoe.py")
_scorer = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_scorer)
linear_qoe_committed = _scorer.linear_qoe                   # (results, stall_s, mu)


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


# ---- trace field access: replicated from ml/generate_teacher_trajectories.py
def sample_value(sample, *names, default=0.0):
    for name in names:
        if name in sample and sample[name] is not None:
            return float(sample[name])
    return float(default)


def sample_bw(s):
    return sample_value(s, "bw", "bandwidth", "throughput", default=1000.0)


def sample_rtt(s):
    return sample_value(s, "rtt", "latency", "rtt_ms", "latency_ms", default=50.0)


def sample_queue(s):
    return sample_value(s, "queue_delay", "queueDelay", "queue_delay_ms", default=0.0)


def sample_jitter(s):
    return sample_value(s, "jitter", "jitter_ms", default=0.0)


def sample_loss(s):
    loss = sample_value(s, "packet_loss", "loss", default=0.0)
    return loss / 100.0 if loss > 1.0 else loss


def sample_cross_traffic(s):
    return clamp(sample_value(s, "cross_traffic", "crossTraffic", default=0.0), 0.0, 1.0)


def effective_bw(s):
    bw = sample_bw(s)
    queue = sample_queue(s)
    jitter = sample_jitter(s)
    loss = sample_loss(s)
    cross_traffic = sample_cross_traffic(s)
    rtt = sample_rtt(s)
    queue_factor = 1.0 - clamp(queue / 620.0, 0.0, 0.62)
    jitter_factor = 1.0 - clamp(jitter / 620.0, 0.0, 0.34)
    loss_factor = 1.0 - clamp(loss * 8.0, 0.0, 0.72)
    cross_factor = 1.0 - clamp(cross_traffic * 0.36, 0.0, 0.38)
    rtt_factor = 1.0 - clamp((rtt - 240.0) / 1600.0, 0.0, 0.16)
    return max(60.0, bw * queue_factor * jitter_factor * loss_factor * cross_factor * rtt_factor)


def effective_rtt(s):
    return (
        sample_rtt(s)
        + sample_queue(s)
        + sample_value(s, "jitter", default=0.0) * 0.35
        + sample_loss(s) * 850.0
    )


def advance_buffer_scalar(buffer_s, download_time):
    """Byte-identical port of advance_buffer() in generate_teacher_trajectories.py."""
    nxt = max(0.0, buffer_s - download_time) + SEGMENT_DURATION_S
    if download_time >= SEGMENT_DURATION_S:
        return max(0.0, min(nxt, MAX_BUFFER_S))
    if buffer_s >= HLS_TARGET_BUFFER_S:
        return max(0.0, min(buffer_s, MAX_BUFFER_S))
    spare = SEGMENT_DURATION_S - download_time
    ahead = (spare / max(download_time, 0.05)) * SEGMENT_DURATION_S
    return max(0.0, min(HLS_TARGET_BUFFER_S, nxt + ahead))


def advance_buffer_vec(b, dt):
    """Vectorized advance_buffer for a scalar dt over a buffer grid b."""
    nxt = np.maximum(0.0, b - dt) + SEGMENT_DURATION_S
    if dt >= SEGMENT_DURATION_S:
        return np.clip(nxt, 0.0, MAX_BUFFER_S)
    spare = SEGMENT_DURATION_S - dt
    ahead = (spare / max(dt, 0.05)) * SEGMENT_DURATION_S
    out = np.maximum(0.0, np.minimum(HLS_TARGET_BUFFER_S, nxt + ahead))
    hold = b >= HLS_TARGET_BUFFER_S
    if np.any(hold):
        out = np.where(hold, np.minimum(np.maximum(b, 0.0), MAX_BUFFER_S), out)
    return out


def load_trace(scenario, seed):
    path = TRACES / scenario / f"{scenario}_seed{seed}.json"
    with open(path) as f:
        doc = json.load(f)
    samples = (doc.get("data") or doc.get("samples"))[:N_TICKS]
    return path, doc, samples


def precompute_dt(samples):
    """dt[t, j] = download wall-seconds for rung j at tick t (exact sim formula)."""
    dt = np.empty((len(samples), NRUNG), dtype=np.float64)
    ebw = np.empty(len(samples))
    ertt = np.empty(len(samples))
    for t, s in enumerate(samples):
        ebw[t] = effective_bw(s)
        ertt[t] = effective_rtt(s)
        for j, r in enumerate(BITRATES):
            dt[t, j] = SEGMENT_DURATION_S * r / max(ebw[t], 120.0) + ertt[t] / 1000.0
    return dt, ebw, ertt


def solve_dp(dt, h, mode):
    """Backward DP over (tick, buffer grid, last rung).

    mode='down' floors the successor buffer (pessimistic, achievable);
    mode='up'   ceils it (optimistic, upper bound). Returns (V0, a0, act_table)
    where V0 is the optimal total SUM (utility - 16*stall - switch), i.e. QoE*N.
    """
    n = dt.shape[0]
    G = int(round(MAX_BUFFER_S / h)) + 1
    grid = np.arange(G, dtype=np.float64) * h

    def to_idx(b):
        if mode == "down":
            i = np.floor(b / h + 1e-9)
        else:
            i = np.ceil(b / h - 1e-9)
        return np.clip(i, 0, G - 1).astype(np.int32)

    # Precompute per-tick, per-action: stall over grid + successor index.
    V = np.zeros((G, NRUNG), dtype=np.float64)              # value after last tick
    acts = np.zeros((n, G, NRUNG), dtype=np.int8)           # argmax action tables
    for t in range(n - 1, 0, -1):
        contrib = np.empty((NRUNG, G), dtype=np.float64)
        for j in range(NRUNG):
            d = dt[t, j]
            stall = np.maximum(0.0, d - grid)
            nb = advance_buffer_vec(grid, d)
            idx = to_idx(nb)
            contrib[j] = Q[j] - MU * stall + V[idx, j]
        # V_new[g, p] = max_j contrib[j, g] - |q_j - q_p|
        cand = contrib[:, :, None] - SW[:, None, :]         # (j, G, p)
        acts[t] = np.argmax(cand, axis=0).astype(np.int8)   # (G, p)
        V = np.max(cand, axis=0)                            # (G, p)
    # t = 0: fixed buffer 6.0, NO switch term (scorer sums |dq| from i=1 only).
    b0 = INITIAL_BUFFER_S
    vals0 = np.empty(NRUNG)
    for j in range(NRUNG):
        d = dt[0, j]
        stall0 = max(0.0, d - b0)
        nb = advance_buffer_scalar(b0, d)
        idx = int(to_idx(np.array([nb]))[0])
        vals0[j] = Q[j] - MU * stall0 + V[idx, j]
    a0 = int(np.argmax(vals0))
    V0 = float(vals0[a0])

    def extract():
        seq = [a0]
        b = advance_buffer_scalar(b0, dt[0, a0])
        prev = a0
        for t in range(1, n):
            g = int(to_idx(np.array([b]))[0])
            j = int(acts[t, g, prev])
            seq.append(j)
            # evolve on the SAME grid dynamics the table was built with
            b = float(grid[int(to_idx(np.array([advance_buffer_scalar(grid[g], dt[t, j])]))[0])])
            prev = j
        return seq

    return V0, extract()


def execute_continuous(dt_unused, samples, action_seq):
    """Run an action sequence through the EXACT continuous simulator loop
    (mirrors simulate_policy in ml/generate_teacher_trajectories.py) and emit a
    per-tick results[] trajectory in the same shape the sweep scored."""
    results = []
    buffer_s = INITIAL_BUFFER_S
    prev_bitrate = None
    total_stall = 0.0
    stall_events = 0
    switches = 0
    for idx, s in enumerate(samples):
        j = action_seq[idx]
        bitrate = BITRATES[j]
        if prev_bitrate is not None and bitrate != prev_bitrate:
            switches += 1
        ebw = effective_bw(s)
        ertt = effective_rtt(s)
        download_time = SEGMENT_DURATION_S * bitrate / max(ebw, 120.0) + ertt / 1000.0
        stall = max(0.0, download_time - buffer_s)
        if stall > 0.001:
            stall_events += 1
        total_stall += stall
        buffer_s = advance_buffer_scalar(buffer_s, download_time)
        results.append({
            "timestamp": idx * 1000,
            "traceIndex": idx,
            "target_bitrate": bitrate,       # key the committed scorer prefers
            "targetBitrate": bitrate,        # teacher-JSON key (same value)
            "bitrate": bitrate,
            "buffer": round(buffer_s, 4),
            "throughput": round(ebw, 3),
            "rtt_latency": round(ertt, 3),
            "stall_s_tick": round(stall, 5),
            "stallDuration": round(total_stall, 5),
            "phase": s.get("phase"),
        })
        prev_bitrate = bitrate
    return results, total_stall, stall_events, switches


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_scenario_seed(scenario, seed, h, emit=False):
    path, doc, samples = load_trace(scenario, seed)
    dt, ebw, ertt = precompute_dt(samples)
    n = len(samples)

    up_v, up_seq = solve_dp(dt, h, "up")
    dn_v, dn_seq = solve_dp(dt, h, "down")

    # Execute both extracted sequences through the exact continuous dynamics,
    # score with the committed scorer's linear_qoe(); keep the better one.
    best = None
    for tag, seq in (("down", dn_seq), ("up", up_seq)):
        results, stall_s, stall_ev, switches = execute_continuous(dt, samples, seq)
        qoe = linear_qoe_committed(results, stall_s, MU)
        # cross-check against a direct formula evaluation
        q = [r["target_bitrate"] / 1000.0 for r in results]
        direct = (sum(q) / n - MU * stall_s / n
                  - sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n)
        assert abs(qoe - direct) < 1e-9, "scorer mismatch"
        if best is None or qoe > best["qoe"]:
            best = {"tag": tag, "seq": seq, "results": results, "qoe": qoe,
                    "stall_s": stall_s, "stall_events": stall_ev, "switches": switches}

    up_qoe = up_v / n
    dn_qoe = dn_v / n
    out = {
        "scenario": scenario, "seed": seed, "grid_h": h,
        "dp_upper_qoe": up_qoe, "dp_lower_qoe": dn_qoe,
        "exec_qoe": best["qoe"], "bracket": up_qoe - best["qoe"],
        "stall_s": best["stall_s"], "stall_events": best["stall_events"],
        "switches": best["switches"],
        "mean_util_mbps": sum(r["target_bitrate"] for r in best["results"]) / n / 1000.0,
        "smooth_cost": sum(
            abs(best["results"][i]["target_bitrate"] - best["results"][i - 1]["target_bitrate"])
            for i in range(1, n)) / n / 1000.0,
        "rung_seq": [BITRATES[j] for j in best["seq"]],
        "results": best["results"],
        "trace_path": str(path), "trace_hash": sha256_file(path),
    }
    if emit:
        emit_dir = FEAS / "dp_trajectories"
        emit_dir.mkdir(parents=True, exist_ok=True)
        payload = {
            "metadata": {
                "schema_version": 2,
                "experiment_id": f"exact_dp_oracle_{scenario}_seed{seed}",
                "algo": "exact_dp_oracle",
                "algorithm": "exact_dp_oracle",
                "policy_family": "diagnostic_upper_bound",
                "teacher_policy": False,
                "training_only": True,
                "oracle_lookahead": True,
                "profile": scenario,
                "seed": seed,
                "duration": n,
                "trace_path": str(path),
                "trace_hash": out["trace_hash"],
                "objective": "linear_qoe_yin_mu16",
                "dp_grid_h": h,
                "dp_upper_qoe": round(up_qoe, 6),
                "exec_qoe": round(best["qoe"], 6),
                "generated_by": "_work/feasibility/exact_dp.py",
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "warning": ("Diagnostic exact-optimum bound with FULL future "
                            "knowledge. Never report as a runnable controller."),
            },
            "summary": {
                "meanLinearQoE_mu16": round(best["qoe"], 6),
                "stall_seconds": round(best["stall_s"], 5),
                "stallDuration": round(best["stall_s"], 5),
                "stallCount": best["stall_events"],
                "switchCount": best["switches"],
                "avgBitrate": round(out["mean_util_mbps"] * 1000.0, 2),
            },
            "results": best["results"],
        }
        with open(emit_dir / f"dp_oracle_{scenario}_seed{seed}.json", "w") as f:
            json.dump(payload, f, indent=1)
    return out


def phase_report(res):
    """Rung usage grouped by trace phase for one executed DP trajectory."""
    from collections import OrderedDict
    phases = OrderedDict()
    for r in res["results"]:
        ph = r.get("phase") or "?"
        d = phases.setdefault(ph, {"n": 0, "rungs": {}, "bw": [], "buf": []})
        d["n"] += 1
        d["rungs"][r["target_bitrate"]] = d["rungs"].get(r["target_bitrate"], 0) + 1
        d["bw"].append(r["throughput"])
        d["buf"].append(r["buffer"])
    lines = []
    for ph, d in phases.items():
        rr = ", ".join(f"{k}x{v}" for k, v in sorted(d["rungs"].items()))
        lines.append(f"    {ph:<34} n={d['n']:>3}  ebw~{sum(d['bw'])/d['n']:>8.0f} kb/s  "
                     f"buf~{sum(d['buf'])/d['n']:>5.1f}s  rungs: {rr}")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenarios",
                    default="home_evening_mild_congestion,fake_recovery_mobile")
    ap.add_argument("--seeds", default="8,29,47,61")
    ap.add_argument("--grid", type=float, default=0.01)
    ap.add_argument("--stability", action="store_true",
                    help="also solve at grid/2 and report the delta")
    ap.add_argument("--emit", action="store_true",
                    help="write executed DP trajectories under _work/feasibility/dp_trajectories/")
    ap.add_argument("--json", default="")
    args = ap.parse_args()

    scenarios = [s for s in args.scenarios.split(",") if s]
    seeds = [int(s) for s in args.seeds.split(",") if s]
    BARS = {"home_evening_mild_congestion": 7.73, "fake_recovery_mobile": 2.87}
    SWEEP_MAX = {"home_evening_mild_congestion": 7.73, "fake_recovery_mobile": 2.94}

    report = {"mu": MU, "grid_h": args.grid, "n_ticks": N_TICKS,
              "scenarios": {}, "generated_at": datetime.now(timezone.utc).isoformat()}
    for scen in scenarios:
        rows = []
        print(f"\n=== {scen}  (grid h={args.grid}s, mu={MU}, N={N_TICKS}) ===")
        for seed in seeds:
            r = run_scenario_seed(scen, seed, args.grid, emit=args.emit)
            if args.stability:
                r2 = run_scenario_seed(scen, seed, args.grid / 2.0, emit=False)
                r["exec_qoe_halfgrid"] = r2["exec_qoe"]
                r["dp_upper_halfgrid"] = r2["dp_upper_qoe"]
                r["stability_delta"] = abs(r2["exec_qoe"] - r["exec_qoe"])
            rows.append(r)
            extra = ""
            if args.stability:
                extra = (f"  | h/2: exec {r['exec_qoe_halfgrid']:.4f} "
                         f"(delta {r['stability_delta']:.5f})")
            print(f"  seed {seed:>2}:  exec(exact,achievable) = {r['exec_qoe']:.4f}   "
                  f"DP_upper = {r['dp_upper_qoe']:.4f}   bracket = {r['bracket']:.5f}   "
                  f"stall = {r['stall_s']:.2f}s   util = {r['mean_util_mbps']:.2f} Mb/s   "
                  f"smooth = {r['smooth_cost']:.3f}{extra}")
        mean_exec = sum(r["exec_qoe"] for r in rows) / len(rows)
        mean_up = sum(r["dp_upper_qoe"] for r in rows) / len(rows)
        bar = BARS.get(scen)
        sweep = SWEEP_MAX.get(scen)
        print(f"  MEAN over seeds: exec = {mean_exec:.4f}   DP_upper = {mean_up:.4f}")
        if sweep is not None:
            print(f"  heuristic sweep max = {sweep:.2f}   -> DP adds "
                  f"{mean_exec - sweep:+.3f}")
        verdict = None
        if bar is not None:
            margin_pct = (mean_up / bar - 1.0) * 100.0
            if mean_up < bar:
                verdict = "CEILING PROVEN (exact optimum < bar)"
            elif margin_pct <= 5.0:
                verdict = f"MARGINAL (optimum only {margin_pct:+.1f}% above bar)"
            else:
                verdict = f"FEASIBLE (optimum {margin_pct:+.1f}% above bar)"
            print(f"  bar (best-classic x1.25) = {bar:.2f}   VERDICT: {verdict}")
        report["scenarios"][scen] = {
            "bar": bar, "sweep_heuristic_max": sweep,
            "mean_exec_qoe": mean_exec, "mean_dp_upper": mean_up,
            "verdict": verdict,
            "per_seed": [{k: v for k, v in r.items() if k not in ("results", "rung_seq")}
                         for r in rows],
            "rung_seq_seed8": rows[0]["rung_seq"] if rows else None,
        }
        # Rung-usage narrative for the first seed (representative; deterministic
        # traces differ only in noise seed).
        print(f"  --- rung usage by phase (seed {rows[0]['seed']}) ---")
        print(phase_report(rows[0]))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(report, f, indent=1)
        print(f"\nwritten {args.json}")


if __name__ == "__main__":
    main()
