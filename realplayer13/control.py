"""R13 copy of realplayer11/control.py: the pool of R13 (Fugu with the server's TCP_INFO, BBA, MPC, RobustMPC, BOLA,
Pensieve-Puffer) and the ML candidate ``RP13_ML`` (default r11c). Below, realplayer11's description:

The decision side of the RP9 real-player harness: PREREG9's frozen controllers, fed with what the browser measured.

The browser player reports each finished segment (the rung it delivered, its bytes, the whole fetch time and the
delivered transfer's own time, the time to first byte) and its buffer level when it asks for the next rung. A
``MeasuredSession`` keeps the simulator's own ``PlayerState`` bookkeeping on those measurements and hands the
controller a ``State`` built by the simulator's ``build_state`` (physics v4), so a controller cannot tell the
real player from the simulator except by what the network actually did.

Controllers:
- the ML seeds ``ml_s0`` .. ``ml_s4``: PREREG9's frozen candidate (``pipeline/p9_specs/final9.json`` through
  ``gate9.candidate_specs`` and ``r9.build``: RC-ABR 10 with each seed's networks, stall price and trigger);
- the comparators: PREREG9's frozen roster (``pipeline/p8_runs/comparators8.json`` through ``specs8.comparators``).

Abandonment: a comparator's downloads run the player's rule A1 in the browser, as in RP1. An ML seed's downloads
run its own rule (PREREG9 section 3): the browser reports the download's progress every whole second (``check``)
with its buffer level at the request, and the session runs ``abandon_rt.Learned`` for the chosen rung; the answer
says whether to abandon and refetch the lowest rung. ``realplayer9/tests`` checks both against the simulator.

Order, as in the simulator: the player asks for the rung with its buffer level, then idles while the buffer is too
full for one more segment, then sends the request; the abandonment rule sees the buffer at the request.
"""
from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))

from abr.config import Config  # noqa: E402
from abr.eval.simulator import PlayerState, build_state, sizes_ahead  # noqa: E402
from abr.policy.lcb import ConformalLCB  # noqa: E402

COMPARATORS = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")       # R13's pool (specs13.POOL)
CANDIDATE = os.environ.get("RP13_ML", "r11c")      # the ML candidate (pipeline/cand13.py); a gate pins it
SERVER = "http://127.0.0.1:8800"                   # the segment server, on the host loopback (not the emulated link)


def policy_names() -> list[str]:
    return [f"ml_s{i}" for i in range(5)] + list(COMPARATORS)


@cache
def _specs() -> dict[str, dict[str, Any]]:
    import cand13
    import specs13
    return {**cand13.specs(CANDIDATE), **specs13.pool()}


def _spec(name: str) -> dict[str, Any]:
    if name in policy_names():
        return _specs()[name]
    if ":" in name:                                 # development: "<candidate>:ml_s<k>"
        import cand13
        c, k = name.split(":", 1)
        return cand13.specs(c)[k]
    raise ValueError(f"unknown policy {name!r}")


def make_policy(name: str) -> Any:
    """A fresh controller with its fetch rule attached (``fetch_rule``: None for A1, the ML's own rule)."""
    import specs13
    return specs13.build(_spec(name))


def make_abandon(name: str, policy: Any) -> Any:
    """The step-function abandonment rule of an ML seed (``abandon11.Learned11`` for R11's rule), None for a
    comparator (rule A1)."""
    spec = _spec(name)
    if "abandon" not in spec:
        return None
    from abr.eval.abandon_rt import Learned, Learned10
    from abr.policy.stallnet import StallNet
    rule, args = spec["abandon"]
    if rule == "learned11" and "refetch_frac" in spec:     # R13: learned11 with the graded refetch (abandon13)
        from abr.eval.abandon13 import Learned13
        ts, margin, fill, guard, min_k, smk, persist = args
        return Learned13(policy, StallNet(str(ROOT / spec["abandon_net"])), float(spec["abandon_threshold"]) * ts,
                         margin, fill, guard, min_k, smk, int(persist), frac=float(spec["refetch_frac"]),
                         refetch_margin_s=float(spec.get("refetch_margin_s", 1.0)))
    if rule == "learned11":                       # R11: (thr_scale, margin, fill, guard, min_k, steady_min_k, persist)
        from abr.eval.abandon11 import Learned11
        ts, margin, fill, guard, min_k, smk, persist = args
        return Learned11(policy, StallNet(str(ROOT / spec["abandon_net"])), float(spec["abandon_threshold"]) * ts,
                         margin, fill, guard, min_k, smk, int(persist))
    if rule not in ("learned", "learned10"):
        raise ValueError(f"{name}: only the learned rules run in the real player")
    threshold = float(spec.get("abandon_threshold", args[0]))
    port = Learned if rule == "learned" else Learned10
    return port(policy, StallNet(str(ROOT / spec["abandon_net"])), threshold, *args[1:])


class RealTCP:
    """Fugu's TCP_INFO source in the real player: the segment server's socket readings (``/tcpinfo``).

    Chunk k's fields are those read when its delivered request reached the server (its send time); the chunk about
    to be chosen gets the session's latest connection read now, or, if that connection is closed (an abandoned
    request), the latest request's reading."""

    def __init__(self, sid: str) -> None:
        self.sid = sid
        self.segs: dict[int, Any] = {}
        self.live: Any = None
        self.last: Any = None

    def observe(self, state: Any) -> None:
        import json
        import urllib.request
        with urllib.request.urlopen(f"{SERVER}/tcpinfo?sid={self.sid}", timeout=5) as r:
            d = json.loads(r.read())
        self.segs = {int(k): v for k, v in d["segs"].items() if v}
        self.live = d["live"]
        if self.segs:
            self.last = self.segs[max(self.segs)]

    def at_send(self, k: int) -> Any:
        from tcpinfo import fugu5
        t = self.segs.get(k)
        if t is None:
            t = self.live or self.last
        if t is None:
            return (0.0, 10.0, 0.0, 0.0, 0.0)
        return fugu5(t)


@dataclass(frozen=True)
class Download:
    """One finished segment as the player measured it."""

    rung: int              # the rung delivered (after any abandonment)
    size_kbit: float       # bytes x 8 / 1000
    fetch_s: float         # first request sent -> last byte of the delivered response (abandoned time included)
    final_s: float         # the delivered request alone: request sent -> last byte
    rtt_ms: float          # the delivered request's time to first byte
    abandoned: bool = False


class MeasuredSession:
    """The simulator's per-session bookkeeping (``simulate`` and ``player_step``) driven by measurements."""

    def __init__(self, name: str, sid: str = "") -> None:
        from p4 import sim_config
        sc = sim_config(True)                     # the confirmatory physics: v4 (comparators keep rule A1)
        self.ladder = Config().ladder
        self.window = sc.feature.window
        self.policy = make_policy(name)
        self.abandon = make_abandon(name, self.policy)
        self.ps = PlayerState(lcb=ConformalLCB(sc.policy.step_delta))
        self.policy.reset()
        import specs13
        fugu = specs13.needs_tcp(self.policy)
        if fugu is not None:
            fugu.bind(RealTCP(sid))

    @property
    def rule(self) -> str:
        """The abandonment rule the browser applies: "a1" (in the page) or "ml" (asked each second)."""
        return "a1" if self.abandon is None else "ml"

    def record(self, d: Download) -> None:
        """Account one finished download exactly as ``player_step`` does (sizes, times, goodput, LCB, rung)."""
        ps = self.ps
        tp = d.size_kbit / d.final_s if d.final_s > 1e-9 else 0.0
        ps.last_rtt_ms = d.rtt_ms
        ps.size_history.append(d.size_kbit)
        ps.dl_history.append(d.fetch_s)
        ps.cum_switches += float(d.rung != ps.last_rung)
        ps.lcb.update(tp)
        ps.tp_history.append(tp)
        ps.last_rung = d.rung
        ps.segment_index += 1
        ps.abandons += int(d.abandoned)

    def decide(self, buffer_s: float, playing: bool) -> int:
        """The controller's rung for the next segment (the first segment is the lowest rung, as in physics v4)."""
        self.ps.buffer_s, self.ps.playing = buffer_s, playing
        if self.ps.segment_index == 0:
            rung = 0
        else:
            st = build_state(self.ps, None, self.window, None, "v4", self.ladder)   # type: ignore[arg-type]
            rung = max(0, min(self.ladder.n_rungs - 1, int(self.policy.decide(st))))
        row = sizes_ahead(self.ps, self.ladder, 1)[0]
        self._request = (rung, [row[r] for r in range(self.ladder.n_rungs)], playing)
        return rung

    @property
    def checking(self) -> bool:
        """Whether the download just decided is under the ML's rule (above the lowest rung, while playing).

        The browser then reports its progress each second; otherwise it is never abandoned (as in the simulator).
        """
        rung, _, playing = self._request
        return self.abandon is not None and rung > 0 and playing

    def check(self, k: float, got_kbit: float, ttfb_s: float | None, buffer_s: float) -> bool:
        """Whether the ML abandons the download in progress at second ``k`` (``got_kbit`` received by then).

        ``buffer_s`` is the buffer level when the request was sent; at the first check (k = 1) it starts the rule
        for this download, with the segment's sizes at every rung, as the simulator does at the request.
        """
        if not self.checking:
            return False
        if k == 1.0:
            rung, sizes, playing = self._request
            self.abandon.start(rung, sizes, self.ladder.segment_duration_s, buffer_s, playing)
        return bool(self.abandon.check(k, got_kbit, k if ttfb_s is None else ttfb_s))
