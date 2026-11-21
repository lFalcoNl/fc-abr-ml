"""
precursor_env.py -- expose the cross-layer PRECURSOR telemetry the Pensieve sim
hides, WITHOUT altering the channel dynamics that gated Pensieve in Ф1.

Why this file exists
--------------------
The Ф1 simulator (_work/scopus/pensieve/sim.py) shapes the channel with
queue-delay / jitter / loss / cross-traffic factors inside
`_effective_sample()` and then shows the agent ONLY the resulting throughput.
That is correct and fair for Pensieve (its information tier is throughput +
buffer). But FC-ABR's whole thesis is that a *telemetry-tier* controller reads
the cross-layer signals directly -- RTT/queue-delay, loss, cross-traffic -- which
in a real browser come from the transport stack (WebRTC getStats / QUIC RTT /
retransmit counters), and which the trace already CARRIES per sample. This module
surfaces those signals to OUR controller only, at the exact per-chunk cadence a
real controller would measure them.

What is exposed (all CAUSAL -- measured on the chunk just downloaded, available
at the NEXT decision, never the future):

    per-chunk measured telemetry, time-weighted over the chunk's download span
      * g_bps        realized effective channel goodput = chunk_bits/(delay-rtt)
      * rtt_ms       the RTT paid on this chunk (effective latency at request)
      * queue_ms     network queue delay
      * loss_frac    packet-loss fraction
      * cross_frac   cross-traffic share
      * jitter_ms    jitter

Fidelity contract
-----------------
`PrecursorEnv.step` re-implements `ChunkEnv.step` line-for-line and adds only
read-only instrumentation of the samples the download spans. `selftest()`
asserts the per-chunk (delay, rebuf, buffer, sleep) are BYTE-IDENTICAL to the
frozen base env over every profile x seed x a battery of action sequences, so
nothing about the graded channel changes. The precursor readouts ride alongside.

The label a predictor is trained on (min future channel goodput) is read from the
trace by the trainer, not here; this env only exposes causal measurements.
"""

from __future__ import annotations

import json
import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_PENSIEVE_DIR = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
if _PENSIEVE_DIR not in sys.path:
    sys.path.insert(0, _PENSIEVE_DIR)

from sim import (  # noqa: E402
    ChunkEnv, Trace, load_video_sizes, _effective_sample,
    SEGMENT_DURATION_S, BUFFER_THRESH_S, DRAIN_BUFFER_SLEEP_S,
    A_DIM, TRAIN_SEEDS, FORBIDDEN_EVAL_SEEDS, DEFAULT_TRACE_ROOT,
)


# --------------------------------------------------------------------------- #
# Raw precursor extraction (mirrors the normalisation _effective_sample uses)
# --------------------------------------------------------------------------- #

def _raw_precursors(sample: dict) -> tuple:
    """(queue_ms, loss_frac, cross_frac, jitter_ms) exactly as the channel model
    normalises them in sim._effective_sample -- so the telemetry the controller
    reads is consistent with the factors that actually shaped effective_bw."""
    queue_delay = max(0.0, float(sample.get("queue_delay", sample.get("queueDelay")) or 0.0))
    jitter = max(0.0, float(sample.get("jitter") or 0.0))
    loss_raw = max(0.0, float(sample.get("packet_loss", sample.get("loss")) or 0.0))
    loss_frac = loss_raw / 100.0 if loss_raw > 1.0 else loss_raw
    cross = max(0.0, min(1.0, float(sample.get("cross_traffic") or 0.0)))
    return queue_delay, loss_frac, cross, jitter


class PrecursorTrace(Trace):
    """A Trace plus the per-1s raw precursor arrays, effective-bw-aligned."""

    def __init__(self, name, seed, bw_kbps, rtt_ms, raw_bw_kbps,
                 queue_ms, loss_frac, cross_frac, jitter_ms):
        super().__init__(name=name, seed=seed, bw_kbps=bw_kbps, rtt_ms=rtt_ms,
                         raw_bw_kbps=raw_bw_kbps)
        self.queue_ms = queue_ms
        self.loss_frac = loss_frac
        self.cross_frac = cross_frac
        self.jitter_ms = jitter_ms


def load_precursor_traces(root: str = DEFAULT_TRACE_ROOT,
                          allowed_seeds=TRAIN_SEEDS) -> list:
    """Like sim.load_traces but also carries the raw precursor arrays.

    Same leakage guard: refuses any forbidden evaluation seed. `allowed_seeds`
    may be any subset of the TRAINING seeds {7,42,123,999}."""
    import glob
    paths = sorted(glob.glob(os.path.join(root, "*", "*_seed*.json")))
    if not paths:
        raise FileNotFoundError(f"no traces under {root}")
    out = []
    for p in paths:
        seed = int(os.path.basename(p).rsplit("_seed", 1)[1].split(".")[0])
        if seed in FORBIDDEN_EVAL_SEEDS:
            raise RuntimeError(f"LEAKAGE GUARD: {p} carries evaluation seed {seed}.")
        if seed not in allowed_seeds:
            continue
        doc = json.load(open(p))
        rows = doc["data"]
        eff = [_effective_sample(r) for r in rows]
        prec = [_raw_precursors(r) for r in rows]
        out.append(PrecursorTrace(
            name=doc.get("type", os.path.basename(os.path.dirname(p))),
            seed=seed,
            bw_kbps=np.array([e[0] for e in eff], dtype=np.float64),
            rtt_ms=np.array([e[1] for e in eff], dtype=np.float64),
            raw_bw_kbps=np.array([float(r["bw"]) for r in rows], dtype=np.float64),
            queue_ms=np.array([q[0] for q in prec], dtype=np.float64),
            loss_frac=np.array([q[1] for q in prec], dtype=np.float64),
            cross_frac=np.array([q[2] for q in prec], dtype=np.float64),
            jitter_ms=np.array([q[3] for q in prec], dtype=np.float64),
        ))
    if not out:
        raise RuntimeError(f"no traces with seeds {allowed_seeds} under {root}")
    return out


# --------------------------------------------------------------------------- #
# Precursor-instrumented environment (byte-identical dynamics)
# --------------------------------------------------------------------------- #

class PrecursorEnv(ChunkEnv):
    """ChunkEnv whose step() additionally returns the per-chunk cross-layer
    telemetry, time-weighted over the download's bit-draining span. The channel
    dynamics are re-implemented identically to the base env (verified by
    selftest)."""

    def step(self, quality: int):
        assert 0 <= quality < A_DIM
        tr = self.trace
        n = len(tr.bw_kbps)
        size_bytes = self.video_sizes[quality, self.chunk_idx % self.video_sizes.shape[1]]
        remaining_bits = size_bytes * 8.0
        total_bits = remaining_bits

        # --- RTT paid once, exactly as base env (read BEFORE advancing) --------
        rtt_ms = tr.rtt_ms[self.ptr]
        rtt_s = rtt_ms / 1000.0
        delay_s = rtt_s
        self._advance(rtt_s)

        # --- integrate the trace until the chunk drains; weight precursors -----
        # accumulators are time-weighted over the bit-draining span only.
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

        # --- buffer dynamics (identical to base) -------------------------------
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

        # realized effective channel goodput (RTT excluded -> the transport rate)
        drain_s = max(delay_s - rtt_s, 1e-9)
        g_bps = total_bits / drain_s
        inv = (1.0 / wsum) if wsum > 1e-12 else 0.0

        return {
            "delay": delay_s,
            "sleep": sleep_s,
            "buffer": self.buffer_s,
            "rebuf": rebuf_s,
            "chunk_size": size_bytes,
            "next_chunk_sizes": next_sizes,
            "end_of_video": end_of_video,
            "chunks_remaining": self.total_chunks - self.chunk_idx,
            # ---- precursor telemetry (causal, measured on THIS chunk) ---------
            "tel": {
                "g_bps": float(g_bps),      # effective channel goodput (no RTT)
                "rtt_ms": float(rtt_ms),    # RTT paid this chunk
                "queue_ms": float(wq * inv),
                "loss_frac": float(wl * inv),
                "cross_frac": float(wc * inv),
                "jitter_ms": float(wj * inv),
            },
        }


# --------------------------------------------------------------------------- #
# Fidelity self-test: PrecursorEnv must reproduce ChunkEnv byte-for-byte
# --------------------------------------------------------------------------- #

def selftest(seeds=TRAIN_SEEDS, verbose=True) -> bool:
    """Assert PrecursorEnv reproduces the frozen ChunkEnv dynamics exactly."""
    from sim import load_traces
    vs = load_video_sizes()
    base_traces = load_traces(allowed_seeds=seeds)
    prec_traces = load_precursor_traces(allowed_seeds=seeds)
    # same order (both sorted by path)
    assert [t.name for t in base_traces] == [t.name for t in prec_traces]

    base = ChunkEnv(base_traces, vs, random_start=False, seed=4242)
    prec = PrecursorEnv(prec_traces, vs, random_start=False, seed=4242)

    rng = np.random.RandomState(0)
    max_abs = 0.0
    n_checks = 0
    for ti in range(len(base_traces)):
        for off in (0, 17, 41, 73, 101):
            for pattern in range(6):
                base.reset(trace_idx=ti, start_ptr=off)
                prec.reset(trace_idx=ti, start_ptr=off)
                acts = rng.randint(0, A_DIM, size=base.total_chunks)
                for a in acts:
                    ob = base.step(int(a))
                    op = prec.step(int(a))
                    for key in ("delay", "sleep", "buffer", "rebuf"):
                        d = abs(ob[key] - op[key])
                        max_abs = max(max_abs, d)
                        n_checks += 1
                        if d > 1e-9:
                            raise AssertionError(
                                f"MISMATCH {base_traces[ti].name} off={off} "
                                f"key={key}: base={ob[key]} prec={op[key]}")
                    if ob["end_of_video"]:
                        break
    if verbose:
        print(f"precursor_env selftest PASS  ({n_checks} field checks, "
              f"max|delta|={max_abs:.2e})")
    return True


if __name__ == "__main__":
    selftest()
