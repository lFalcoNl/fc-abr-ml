"""A model of what dash.js 4.7.4 does after a rung decision, used by the planner to roll out decisions.

One :meth:`PlayerModel.advance` executes everything that follows a decision for the next new segment, request by
request, on a capacity path:

* **Buffer target.** The player waits until one more segment fits under the target (12 s; 30 s while the last
  rung is the top rung) before it requests.
* **ABANDON_LOAD.** For ``abandon_lock_s`` (10 s) after an abandonment an increase is refused: the request goes out
  at the previous rung.
* **fastSwitch replacement.** On an up-switch during playback with at least ``safe_factor`` segments of buffer,
  dash.js re-requests the buffered segments from the first one past the safe distance, if that one was fetched at
  a lower rung (``StreamProcessor._prepareForFastQualitySwitch``); the new segment follows them. A replacement that
  lands before the playhead reaches its segment replaces it on screen. Replacements are never abandoned.
* **Quality-change dead time.** Every request whose rung differs from the previous one starts ``quality_change_s``
  (0.36 s, measured in the browser) late; the buffer drains meanwhile.
* **Abandonment.** A new segment is fetched under the controller's own abandonment rule (``abandon.AbandonRule``);
  an abandoned request also leaves its queued bytes (``cost_fill`` of the link queue) to drain before the refetch
  arrives, which then needs two round trips.

States are immutable, so a rollout can branch from any state.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass

from fcabr.abandon import Fetch
from fcabr.config import AbandonConfig, PlayerConfig
from fcabr.media import Media
from fcabr.ttp import CapacityPath, deliver, median_kbps, transfer_time

NO_LOCK = -1e18

FetchFn = Callable[[CapacityPath, float, int, Sequence[float], float, float, float, bool], Fetch]


@dataclass(frozen=True)
class ModelState:
    """Player state between two requests. ``final[i]`` = rung shown for segment i, ``last_dl[i]`` = rung of its
    latest request (-1 = not requested); ``pending`` = stall accrued by replacements, charged to the next new segment.
    """

    t: float
    buf: float
    playing: bool
    last: int
    nmax: int
    ptr: int
    abandon_until: float
    pending: float
    final: tuple[int, ...]
    last_dl: tuple[int, ...]

    def key(self) -> tuple[object, ...]:
        return (
            self.t,
            self.buf,
            self.playing,
            self.last,
            self.nmax,
            self.ptr,
            self.abandon_until,
            self.pending,
            self.final,
            self.last_dl,
        )


@dataclass(frozen=True)
class Step:
    """Cost of one decision: stall charged to the new segment, startup delay added, and the kbit requested (the
    replacement requests, and all requests; the delivered rung's size for a new segment)."""

    stall_s: float
    startup_s: float
    redo_kbit: float = 0.0
    total_kbit: float = 0.0


def decision_state(
    n_segments: int, k: int, buffer_s: float, playing: bool, last: int, rungs: Sequence[int], lock_remaining_s: float
) -> ModelState:
    """The model state at the decision for new segment ``k`` (time 0 = now). ``rungs[i]`` = rung of the latest
    request of segment i < k (the controller's own record); ``lock_remaining_s`` > 0 = time left in ABANDON_LOAD."""
    fin = tuple(int(rungs[i]) if i < k else -1 for i in range(n_segments))
    return ModelState(
        t=0.0,
        buf=float(buffer_s),
        playing=bool(playing),
        last=int(last),
        nmax=k - 1,
        ptr=k,
        abandon_until=lock_remaining_s if lock_remaining_s > 1e-9 else NO_LOCK,
        pending=0.0,
        final=fin,
        last_dl=fin,
    )


def link_queue_kbit(path: CapacityPath, ab: AbandonConfig) -> float:
    """Bottleneck queue of the link (kbit): ``queue_s`` of its median capacity, clipped (computed in bytes)."""
    b = median_kbps(path) * 1000 / 8 * ab.queue_s
    return min(ab.queue_max_kbit * 125.0, max(ab.queue_min_kbit * 125.0, b)) * 8 / 1000


def with_abandon_cost(rule: FetchFn, ab: AbandonConfig) -> FetchFn:
    """``rule`` plus the cost of an abandonment on a real link (stale queued bytes, refetch after two round trips)."""
    cache: dict[int, float] = {}

    def fetch(
        path: CapacityPath,
        t0: float,
        rung: int,
        sizes: Sequence[float],
        rtt_s: float,
        seg_s: float,
        buffer_s: float,
        playing: bool,
    ) -> Fetch:
        f = rule(path, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing)
        if not f.abandoned:
            return f
        q = cache.get(id(path))
        if q is None:
            q = cache[id(path)] = link_queue_kbit(path, ab)
        t1 = t0 + f.wasted_s
        got = deliver(path, t0, sizes[rung], rtt_s, stop_at=t1)[1]
        stale = min(ab.cost_fill * q, max(0.0, sizes[rung] - got))
        end, _, capped = deliver(path, t1, stale + sizes[f.rung], 2.0 * rtt_s)
        return Fetch(f.rung, end - t0, end - t1, True, f.wasted_s, capped)

    return fetch


class PlayerModel:
    """dash.js on one capacity path, with the controller's abandonment rule."""

    def __init__(self, path: CapacityPath, media: Media, player: PlayerConfig, fetch: FetchFn) -> None:
        self.path, self.player, self.fetch = path, player, fetch
        self.seg = media.segment_s
        self.n = media.n_rungs
        self.n_segments = player.n_segments
        self.sizes = [media.size_row(i) for i in range(self.n_segments)]
        self.vmaf = [media.vmaf_row(i) for i in range(self.n_segments)]

    def target_s(self, last: int) -> float:
        return self.player.top_buffer_target_s if last == self.n - 1 else self.player.buffer_target_s

    def shown_vmaf(self, s: ModelState, lo: int) -> float:
        """Sum of the VMAF shown for segments lo..nmax."""
        return sum(self.vmaf[i][s.final[i]] for i in range(lo, s.nmax + 1))

    def advance(self, s: ModelState, rung: int, fast_switch: bool = True) -> tuple[ModelState, Step]:
        """Decide ``rung`` for new segment ``s.nmax + 1``; run the requests until that segment is delivered.
        ``fast_switch=False``: dash.js fastSwitch is off for this decision (no replacement requests; R15 N3)."""
        redo = total = 0.0
        while True:
            s, step, is_new = self._request(s, rung, fast_switch)
            total += step.total_kbit
            if is_new:
                return s, Step(step.stall_s, step.startup_s, redo, total)
            redo += step.total_kbit

    def _request(self, s: ModelState, choice: int, fast_switch: bool = True) -> tuple[ModelState, Step, bool]:
        p, seg = self.player, self.seg
        t, buf, playing, last = s.t, s.buf, s.playing, s.last
        rung = max(0, min(self.n - 1, choice))
        cap = self.target_s(last) + seg
        if playing and buf + seg > cap:  # wait until the next segment fits under the buffer target
            w = buf + seg - cap
            t += w
            buf -= w
        if rung > last and t < s.abandon_until:  # ABANDON_LOAD refuses an increase
            rung = last
        idx = s.ptr
        if fast_switch and rung > last and playing:  # fastSwitch
            pos = seg * (s.nmax + 1) - buf
            safe = p.safe_factor * seg
            cov = int((pos + safe) // seg)
            if 0 <= cov <= s.nmax and s.last_dl[cov] < rung and buf >= safe:
                idx = cov
        if idx >= self.n_segments:
            raise AssertionError(f"request index {idx} beyond the session")
        is_new = idx == s.nmax + 1
        qc_stall = 0.0
        if rung != last:  # dead time of a quality change
            t += p.quality_change_s
            if playing:
                qc_stall = max(0.0, p.quality_change_s - buf)
                buf = max(0.0, buf - p.quality_change_s)
        sizes = self.sizes[idx]
        rtt_s = self.path.rtt_ms / 1000.0
        abandon_until = s.abandon_until
        if is_new:
            f = self.fetch(self.path, t, rung, sizes, rtt_s, seg, buf, playing)
            if f.abandoned:
                abandon_until = t + f.wasted_s + p.abandon_lock_s
            rung, dl_s = f.rung, f.time_s
        else:
            dl_s, _ = transfer_time(self.path, t, sizes[rung], rtt_s)
        t += dl_s
        was_playing = playing
        final, last_dl = list(s.final), list(s.last_dl)
        nmax, pending = s.nmax, s.pending
        if is_new:
            if not playing:
                rebuffer = 0.0
                buf = min(cap, buf + seg)
                if buf >= p.startup_buffer_s:
                    playing = True
            else:
                rebuffer = max(0.0, dl_s - buf) + qc_stall
                buf = min(cap, max(0.0, buf - dl_s) + seg)
            final[idx] = rung
            last_dl[idx] = rung
            nmax = idx
            step = Step(rebuffer + pending, 0.0 if was_playing else dl_s, 0.0, sizes[rung])
            pending = 0.0
        else:
            rebuffer = max(0.0, dl_s - buf) + qc_stall
            buf = max(0.0, buf - dl_s)
            last_dl[idx] = rung
            if seg * (nmax + 1) - buf <= seg * idx + 1e-9:  # landed before the playhead reached it
                final[idx] = rung
            pending += rebuffer
            step = Step(0.0, 0.0, 0.0, sizes[rung])
        s2 = ModelState(
            t=t,
            buf=buf,
            playing=playing,
            last=rung,
            nmax=nmax,
            ptr=idx + 1,
            abandon_until=abandon_until,
            pending=pending,
            final=tuple(final),
            last_dl=tuple(last_dl),
        )
        return s2, step, is_new
