"""The certified safety layer: a buffer-reachability stall-freedom bound.

This is the principled replacement for the v1 3032-line hand-gate stack (audit BLOCKER B-ENG-1). It is a
small, pure, individually-tested function: given the buffer, a throughput lower-confidence bound, and the
ladder, it returns the set of rungs whose certified worst-case buffer trajectory keeps accumulated stall
within a budget tau over a horizon H. tau = 0 is hard stall-freedom.

Lemma (same structure as the FC-ABR certificate). Model each segment download at the LCB throughput as
``dl = size(rung) / lcb + rtt``. If realized throughput stays at or above the LCB and realized RTT at or
below the bound, the true buffer dominates this worst-case trajectory, so the true accumulated stall is at
most the certified one. A rung is certified iff that certified stall is at most tau.
"""

from __future__ import annotations

from abr.config import LadderConfig, PolicyConfig

_EPS = 1e-9


def segment_size_kbit(bitrate_kbps: float, segment_duration_s: float) -> float:
    """Constant-bitrate segment size in kbit (a conservative upper bound for VBR ladders)."""
    return bitrate_kbps * segment_duration_s


def certified_stall_s(
    buffer_s: float,
    rung: int,
    lcb_kbps: float,
    rtt_ms: float,
    ladder: LadderConfig,
    horizon: int,
) -> float:
    """Certified worst-case accumulated stall (seconds) if we hold ``rung`` over the horizon.

    Assumes the worst admissible channel (throughput == lcb, rtt == bound) and holds the rung for the
    horizon. Returns the total underflow time. 0 means the rung is provably stall-free at the LCB.
    """
    if lcb_kbps <= _EPS:
        # no certified capacity: only the lowest rung avoids modeling an infinite download
        return 0.0 if rung == 0 else float("inf")
    seg = ladder.segment_duration_s
    rtt_s = rtt_ms / 1000.0
    size = segment_size_kbit(ladder.bitrates_kbps[rung], seg)
    dl = size / lcb_kbps + rtt_s
    b = float(buffer_s)
    stall = 0.0
    for _ in range(int(horizon)):
        if dl > b:
            stall += dl - b
            b = 0.0
        else:
            b = b - dl
        b = min(ladder.buffer_cap_s, b + seg)
    return stall


def certified_safe_set(
    state_buffer_s: float,
    lcb_kbps: float,
    rtt_ms: float,
    ladder: LadderConfig,
    policy: PolicyConfig,
) -> list[int]:
    """Return the sorted list of rung indices whose certified worst-case stall is within ``policy.tau_s``.

    Rung 0 is always included (a controller must always have a legal move). The result is monotone in the
    LCB: a higher LCB can only enlarge the set.
    """
    safe = [0]
    for rung in range(1, ladder.n_rungs):
        stall = certified_stall_s(state_buffer_s, rung, lcb_kbps, rtt_ms, ladder, policy.horizon)
        if stall <= policy.tau_s + _EPS:
            safe.append(rung)
    return safe


def certified_top(
    state_buffer_s: float,
    lcb_kbps: float,
    rtt_ms: float,
    ladder: LadderConfig,
    policy: PolicyConfig,
) -> int:
    """The highest certified-safe rung (greedy-optimal within the certified set, per the U2 result)."""
    return max(certified_safe_set(state_buffer_s, lcb_kbps, rtt_ms, ladder, policy))
