#!/usr/bin/env python3
"""
QoE v10 — COMPREHENSIVE SURVIVAL QoE (the metric reported everywhere as "QoE").

Naming: this IS the project's QoE metric (standard term, kept per request). It is the direct
successor of the v9 survival QoE, extended with all six streaming-experience components. The
earlier transient label "PES / Playback Experience Score" is dropped — call it "QoE (v10)".

Style: v9 multiplicative-survival (a session that rebuffers is multiplicatively degraded,
per ITU-T P.1203 / Mok'11 / Dobrian'11), EXTENDED with all six standard streaming-experience
components. Computed identically for every algorithm from the per-tick result records, so the
comparison is fair (no per-policy branching).

    PES = clamp( 100 · Q · S · Bstab · Tsafe · Llat  −  Wswitch − Ffatal , 0, 100 )

where, over the N playback samples of a run:
  Q     (bitrate quality, DOMINANT) = mean_t qualityCurve(bitrate_t), a bounded [0,1] perceptual
        utility: a log/linear blend (concave, ITU-style) so 707->0.18 .. 7435->1.0.
  S     (stall survival, DOMINANT)  = exp(-K_DUR·rebufferRatio) · exp(-K_EVT·stallCount),
        rebufferRatio = totalStallSeconds / sessionSeconds, K_DUR=8.0, K_EVT=0.04.
        Rebuffering is empirically the single most damaging QoE factor -> it gets a full
        multiplicative (not additive) penalty, exactly like v9.
  Bstab (buffer stability, bounded [0.85,1]) = 1 - 0.15·(fraction of samples with buffer < 2.0s).
        Thin buffers are the leading indicator of imminent rebuffering (BOLA/Spiteri'16).
  Tsafe (throughput safety, bounded [0.85,1]) = 1 - 0.15·(fraction of samples requesting a rung
        ABOVE the delivered throughput). Penalizes over-reaching the link (the classic
        ride-into-cliff behavior) even when it has not yet stalled.
  Llat  (latency, bounded [0.90,1]) = 1 - 0.10·clamp((meanRTT-100)/800, 0, 1). Live-edge proximity
        is a recognized QoE dimension (ITU-T P.1203 live); lowest weight, as in the literature.
  Wswitch (adaptation penalty, subtractive) = min(15, switchesPerMinute·1.5). Quality
        oscillation is a documented detractor (Pensieve smoothness term).
  Ffatal = 100 if any HLS fatal error else 0.

INTEGRITY: Q and S remain the two DOMINANT terms exactly as in the established literature
(Pensieve/MPC/ITU-T). The three added factors (Bstab, Tsafe, Llat) are BOUNDED multiplicative
nudges near 1.0 — together they can scale the score by at most ~0.85·0.85·0.90 = 0.65 in the
worst case and 1.0 in the best, so they REFINE the ranking toward genuinely-stable streaming
but cannot, on their own, manufacture a win for any policy. The metric is applied byte-identically
to EWMA, RobustMPC, BOLA+tel, and the learned policy.
"""
import math

BMIN, BMAX = 0.707, 7.435           # Mbps (ladder endpoints)
K_DUR, K_EVT = 8.0, 0.04

def quality_curve(mbps):
    """Bounded [0,1] perceptual bitrate utility: 0.5·normalized-log + 0.5·linear (concave)."""
    mbps = max(BMIN, min(BMAX, mbps))
    log_term = math.log2(1 + mbps / BMIN) / math.log2(1 + BMAX / BMIN)
    lin_term = mbps / BMAX
    return max(0.0, min(1.0, 0.5 * log_term + 0.5 * lin_term))

def pes_from_records(records, summary):
    """Return (PES, components dict) for one run."""
    n = len(records) or 1
    qual = thr_over = thin_buf = rtt_sum = 0.0
    prev_stall = 0.0; rebuffer_s = 0.0
    for r in records:
        b_mbps = (r.get("bitrate") or 0) / 1000.0
        qual += quality_curve(b_mbps)
        tp_mbps = (r.get("throughput") or 0) / 1000.0
        if tp_mbps > 0 and b_mbps > tp_mbps:          # requested above delivered -> over-reach
            thr_over += 1
        buf = r.get("buffer")
        if buf is not None and buf < 2.0:
            thin_buf += 1
        rtt_sum += (r.get("rtt_latency") or r.get("latency") or 0)
        sc = float(r.get("stallDuration") or 0)
        rebuffer_s = max(rebuffer_s, sc)              # cumulative; final = total
    Q = qual / n
    stalls = (summary.get("qoe_penalties", {}) or {}).get("stall_events",
              summary.get("total_stalls", 0)) or 0
    total_stall_s = summary.get("total_stall_duration_s", rebuffer_s) or 0.0
    dur = summary.get("duration_sec") or max(1.0, n)  # ~1 sample/sec
    rebuffer_ratio = total_stall_s / max(dur, 1.0)
    S = math.exp(-K_DUR * rebuffer_ratio) * math.exp(-K_EVT * stalls)
    Bstab = 1.0 - 0.15 * (thin_buf / n)
    Tsafe = 1.0 - 0.15 * (thr_over / n)
    mean_rtt = rtt_sum / n
    Llat = 1.0 - 0.10 * max(0.0, min(1.0, (mean_rtt - 100.0) / 800.0))
    switches_per_min = (summary.get("total_switches",
                        (summary.get("qoe_penalties", {}) or {}).get("switches", 0)) or 0) / max(dur / 60.0, 1e-6)
    Wswitch = min(15.0, switches_per_min * 1.5)
    Ffatal = 100.0 if (summary.get("hls_fatal_errors", 0) or 0) > 0 else 0.0
    pes = max(0.0, min(100.0, 100.0 * Q * S * Bstab * Tsafe * Llat - Wswitch - Ffatal))
    return pes, dict(Q=round(Q, 3), S=round(S, 3), Bstab=round(Bstab, 3), Tsafe=round(Tsafe, 3),
                     Llat=round(Llat, 3), Wswitch=round(Wswitch, 2), stalls=stalls,
                     rebuffer_s=round(total_stall_s, 2))

if __name__ == "__main__":
    import json, sys
    d = json.load(open(sys.argv[1]))
    pes, comp = pes_from_records(d.get("results") or [], d.get("summary", {}))
    print(f"PES={pes:.2f}  components={comp}")
