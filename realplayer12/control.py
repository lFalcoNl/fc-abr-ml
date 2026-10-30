"""The decision side of the RP9 real-player harness: PREREG9's frozen controllers, fed with what the browser measured.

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

COMPARATORS = ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer")


def policy_names() -> list[str]:
    return [f"ml_s{i}" for i in range(5)] + list(COMPARATORS)


def dev_names() -> list[str]:
    """Development candidates (not part of any frozen protocol): R10's r10b seeds, when its spec exists, and (R11)
    ``r10b_obs_s<k>``: the same seeds in observe-only mode (``Observe``: the rule is evaluated at every check and
    never abandons, so a download's whole real progress is seen)."""
    if not R10B.exists():
        return []
    return [f"r10b_s{i}" for i in range(5)] + [f"r10b_obs_s{i}" for i in range(5)] + \
        [f"{c}_s{i}" for c in r11_candidates() for i in range(5)] + \
        [f"{c}_s{i}" for c in r12_candidates() for i in range(5)]


def r11_candidates() -> list[str]:
    """R11's candidates: one per spec file p11_specs/cand_<name>.json (r11a, r11c, ...)."""
    return sorted(p.stem[5:] for p in (ROOT / "pipeline" / "p11_specs").glob("cand_r11*.json"))


class Observe:
    """R11 observe-only mode: the ML's rule is evaluated at every second of every checked download (the decider logs
    the trigger's probability) and its answer ignored: the download is never abandoned. A would-be abandonment does
    not end the evaluation; the rule goes on to the download's end."""

    def __init__(self, inner: Any) -> None:
        self.inner, self.net, self.threshold = inner, inner.net, inner.threshold

    def start(self, rung: int, sizes: Any, seg_s: float, buffer_s: float, playing: bool) -> None:
        self.inner.start(rung, sizes, seg_s, buffer_s, playing)
        self.on = self.inner.active

    def check(self, k: float, got: float, rtt_s: float) -> bool:
        if self.on:
            self.inner.check(k, got, rtt_s)
            self.inner.active = True
        return False


R10B = ROOT / "pipeline" / "p10_specs" / "cand_r10b.json"
R11A = ROOT / "pipeline" / "p11_specs" / "cand_r11a.json"


@cache
def _specs() -> dict[str, dict[str, Any]]:
    import gate9
    import specs8
    return {**gate9.candidate_specs(), **specs8.comparators()}


@cache
def _dev_specs() -> dict[str, dict[str, Any]]:
    import json

    import r10
    if not R10B.exists():
        return {}
    ml = r10.ml_specs(json.loads(R10B.read_text()), "learned10:0.2,0,0.5", "c")
    out = {**{f"r10b_s{k[-1]}": v for k, v in ml.items()}, **{f"r10b_obs_s{k[-1]}": v for k, v in ml.items()}}
    for c in r11_candidates():
        import math

        import r11
        o = json.loads((ROOT / "pipeline" / "p11_specs" / f"cand_{c}.json").read_text())["abandon11"]
        ml11 = r11.ml_specs(math.inf if o["guard_s"] == "inf" else float(o["guard_s"]), o["min_k"], o["thr_scale"],
                            o["fill"], o["steady_min_k"], o["persist"])
        out.update({f"{c}_s{k[-1]}": v for k, v in ml11.items()})
    for c in r12_candidates():
        import math

        import r12
        o = json.loads((ROOT / "pipeline" / "p12_specs" / f"cand_{c}.json").read_text())["abandon12"]
        ml12 = r12.ml_specs(math.inf if o["guard_s"] == "inf" else float(o["guard_s"]), o["min_k"], o["thr_scale"],
                            o["fill"], o["steady_min_k"], o["keep_s"], o["hist"], o["up_max"])
        out.update({f"{c}_s{k[-1]}": v for k, v in ml12.items()})
    return out


def _spec(name: str) -> dict[str, Any]:
    if name in policy_names():
        return _specs()[name]
    if name in dev_names():
        return _dev_specs()[name]
    raise ValueError(f"unknown policy {name!r}")


def make_policy(name: str) -> Any:
    """A fresh controller with its fetch rule attached (``fetch_rule``: None for A1, the ML's own rule)."""
    import r12
    return r12.build(_spec(name))                 # r10.build, plus R11's learned11 and R12's learned12 rules


def make_abandon(name: str, policy: Any) -> Any:
    """The step-function abandonment rule of an ML seed (``abandon_rt.Learned``, or ``Learned10`` for R10's rule),
    None for a comparator (rule A1)."""
    spec = _spec(name)
    if "abandon" not in spec:
        return None
    from abr.eval.abandon_rt import Learned, Learned10
    from abr.policy.stallnet import StallNet
    rule, args = spec["abandon"]
    if rule == "learned11":                       # R11: (thr_scale, margin, fill, guard, min_k, steady_min_k, persist)
        from abr.eval.abandon11 import Learned11
        ts, margin, fill, guard, min_k, smk, persist = args
        return Learned11(policy, StallNet(str(ROOT / spec["abandon_net"])), float(spec["abandon_threshold"]) * ts,
                         margin, fill, guard, min_k, smk, int(persist))
    if rule == "learned12":                       # R12: learned11's args (persistence 1) + keep_s, hist, up_max
        from abr.eval.abandon12 import Learned12
        ts, margin, fill, guard, min_k, smk, keep_s, hist, up_max = args
        return Learned12(policy, StallNet(str(ROOT / spec["abandon_net"])), float(spec["abandon_threshold"]) * ts,
                         margin, fill, guard, min_k, smk, keep_s, hist, int(up_max))
    if rule not in ("learned", "learned10"):
        raise ValueError(f"{name}: only the learned rules run in the real player")
    threshold = float(spec.get("abandon_threshold", args[0]))
    port = Learned if rule == "learned" else Learned10
    r = port(policy, StallNet(str(ROOT / spec["abandon_net"])), threshold, *args[1:])
    return Observe(r) if "_obs_" in name else r


def r12_candidates() -> list[str]:
    """R12's candidates: one per spec file p12_specs/cand_<name>.json (abandon12 options under "abandon12")."""
    return sorted(p.stem[5:] for p in (ROOT / "pipeline" / "p12_specs").glob("cand_r12*.json"))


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

    def __init__(self, name: str) -> None:
        from p4 import sim_config
        sc = sim_config(True)                     # the confirmatory physics: v4 (comparators keep rule A1)
        self.ladder = Config().ladder
        self.window = sc.feature.window
        self.policy = make_policy(name)
        self.abandon = make_abandon(name, self.policy)
        self.ps = PlayerState(lcb=ConformalLCB(sc.policy.step_delta))
        self.policy.reset()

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

    def check(self, k: float, got_kbit: float, ttfb_s: float | None, buffer_s: float) -> int | None:
        """The refetch rung if the ML abandons the download in progress at second ``k`` (``got_kbit`` received by
        then), else None. R12: R11's rules answer a bool (refetch the lowest rung); Learned12 answers the rung.

        ``buffer_s`` is the buffer level when the request was sent; at the first check (k = 1) it starts the rule
        for this download, with the segment's sizes at every rung, as the simulator does at the request.
        """
        if not self.checking:
            return None
        if k == 1.0:
            rung, sizes, playing = self._request
            self.abandon.start(rung, sizes, self.ladder.segment_duration_s, buffer_s, playing)
        r = self.abandon.check(k, got_kbit, k if ttfb_s is None else ttfb_s)
        if r is None or r is False:
            return None
        return 0 if r is True else int(r)
