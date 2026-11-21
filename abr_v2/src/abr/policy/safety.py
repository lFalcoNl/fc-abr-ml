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


def segment_size_kbit(bitrate_kbps: float, segment_duration_s: float,
                      real_row: tuple[float, ...] = ()) -> float:
    """Upper bound on a segment's size in kbit at this rung.

    With the encode manifest available this is the HEAVIEST real segment at the rung,
    which is a genuine upper bound and makes the lemma sound on real content. Without
    it, the nominal ``bitrate * duration``, which is NOT an upper bound: the testbed's
    own encodes exceed it on every rung by 7.6 to 20.4 percent, so a rung certified
    under the nominal model can overrun.
    """
    if real_row:
        return max(real_row)
    return bitrate_kbps * segment_duration_s


def certified_stall_s(
    buffer_s: float,
    rung: int,
    lcb_kbps: float,
    rtt_ms: float,
    ladder: LadderConfig,
    horizon: int,
    playing: bool = True,
) -> float:
    """Certified worst-case accumulated stall (seconds) if we hold ``rung`` over the horizon.

    Assumes the worst admissible channel (throughput == lcb, rtt == bound) and holds the rung for the
    horizon. Returns the total underflow time. 0 means the rung is provably stall-free at the LCB.

    Phase-aware: during the startup fill (``playing=False``) the player has not begun playback, so the
    buffer only grows and NO stall can accrue regardless of download time (startup latency is time to
    first frame, not rebuffering, matching the player and the committed scorer). The bound models the
    fill segments as drain-free and switches to the normal drain dynamics once the modeled buffer reaches
    the ladder's startup threshold. This is a TIGHTER, more accurate bound, not a weaker guarantee.
    """
    if lcb_kbps <= _EPS:
        # no certified capacity: only the lowest rung avoids modeling an infinite download
        return 0.0 if rung == 0 else float("inf")
    seg = ladder.segment_duration_s
    rtt_s = rtt_ms / 1000.0
    row = ladder.real_sizes[rung] if rung < len(ladder.real_sizes) else ()
    size = segment_size_kbit(ladder.bitrates_kbps[rung], seg, row)
    dl = size / lcb_kbps + rtt_s
    b = float(buffer_s)
    now_playing = bool(playing)
    stall = 0.0
    for _ in range(int(horizon)):
        if not now_playing:
            # startup fill: no playback drain, no stall; playback begins at the startup threshold
            b = min(ladder.buffer_cap_s, b + seg)
            if b >= ladder.startup_buffer_s:
                now_playing = True
            continue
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
    playing: bool = True,
) -> list[int]:
    """Return the sorted list of rung indices whose certified worst-case stall is within ``policy.tau_s``.

    Rung 0 is always included (a controller must always have a legal move). The result is monotone in the
    LCB: a higher LCB can only enlarge the set.
    """
    safe = [0]
    for rung in range(1, ladder.n_rungs):
        stall = certified_stall_s(state_buffer_s, rung, lcb_kbps, rtt_ms, ladder, policy.horizon, playing)
        if stall <= policy.tau_s + _EPS:
            safe.append(rung)
    return safe


def certified_top(
    state_buffer_s: float,
    lcb_kbps: float,
    rtt_ms: float,
    ladder: LadderConfig,
    policy: PolicyConfig,
    playing: bool = True,
) -> int:
    """The highest certified-safe rung (greedy-optimal within the certified set, per the U2 result)."""
    return max(certified_safe_set(state_buffer_s, lcb_kbps, rtt_ms, ladder, policy, playing))
