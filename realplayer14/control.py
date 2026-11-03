"""R14 copy of realplayer13/control.py (only the names and ROOT differ; the controllers are unchanged). R13 copy of realplayer11/control.py: the pool of R13 (Fugu with the server's TCP_INFO, BBA, MPC, RobustMPC, BOLA,
Pensieve-Puffer) and the ML candidate ``RP14_ML`` (default r11c). Below, realplayer11's description:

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

ROOT = Path(os.environ.get("FCABR_REPO") or Path(__file__).resolve().parent.parent)   # FCABR_REPO: tests staged elsewhere
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))

from abr.config import Config  # noqa: E402
from abr.eval.simulator import PlayerState, build_state, sizes_ahead  # noqa: E402
from abr.policy.lcb import ConformalLCB  # noqa: E402

COMPARATORS_R13 = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")      # R13's pool (specs13.POOL)
CONS_LABELS = ("cons_robustmpc_h8", "cons_mpc_h8", "cons_bola_bt12")                # claim14 roster labels (CONS_ROSTER)
FALLBACK_COMPARATORS = COMPARATORS_R13 + ("ttp_mpc",) + CONS_LABELS


def _comparators() -> tuple[str, ...]:
    """The roster the browser plays: ``claim14.comparators()`` (R13's six, TTP-MPC and the three stall-conservative specs;
    the claim and this harness cannot differ). While claim14 has no ``comparators()`` (or cannot be imported) the same
    ten names are used here; gate_r14 refuses a roster that differs from claim14's."""
    try:
        import claim14
        return tuple(claim14.comparators())
    except (ImportError, AttributeError):
        return FALLBACK_COMPARATORS


COMPARATORS = _comparators()
CANDIDATE = os.environ.get("RP14_ML", "r11c")      # the ML candidate (pipeline/cand13.py); a gate pins it
SERVER = "http://127.0.0.1:8800"                   # the segment server, on the host loopback (not the emulated link)


def policy_names() -> list[str]:
    return [f"ml_s{i}" for i in range(5)] + list(COMPARATORS)


@cache
def _specs() -> dict[str, dict[str, Any]]:
    import cand13
    import specs13
    out = {**cand13.specs(CANDIDATE), **specs13.pool()}
    extra = [c for c in COMPARATORS if c not in out]
    if extra:
        import from_findings14 as from_f
        import specs8
        roster = getattr(from_f, "CONS_ROSTER", {c: c[5:] for c in CONS_LABELS})     # roster label -> CONSERVATIVE key
        for c in extra:
            if c == "ttp_mpc":
                out[c] = specs8.comparators()["ttp_mpc"]
            elif c in roster:
                out[c] = from_f.CONSERVATIVE[roster[c]]
            else:
                raise ValueError(f"comparator {c!r} has no spec: add it to control._specs")
    return out


ABANDON_KEYS = ("abandon", "abandon_net", "abandon_threshold")      # the keys that make a spec run the ML's own rule
ABLATION_COMPARATORS = ("ttp_mpc", "ttp_mpc6")                      # PREREG9's frozen TTP-MPC and its Fugu approximation (specs8)


def _seed_spec(cand: str, k: str) -> dict[str, Any]:
    import cand13
    return cand13.specs(cand)[k]


def _comparator_spec(c: str) -> dict[str, Any]:
    """A comparator's spec under the player's rule A1: R13's pool, or TTP-MPC (specs8) for the ablation arms."""
    if c in COMPARATORS:
        return _specs()[c]
    if c in ABLATION_COMPARATORS:
        import specs8
        return specs8.comparators()[c]
    raise ValueError(f"unknown comparator {c!r}")


def ablation_spec(name: str) -> dict[str, Any] | None:
    """Planner-ablation arms (AUDIT_R14 6.3, brief 3.6; development only, same specs as ``planner_ablation.arms``):

    - ``trig:<comp>:s<k>``       comparator ``comp`` given the ML seed k's learned11 rule, trigger network and
                                 threshold (``comp``: a pool name, ``ttp_mpc`` or ``ttp_mpc6``; the ML is ``CANDIDATE``);
    - ``a1:<cand>:ml_s<k>``      candidate ``cand``'s planner, seed k, with the player's rule A1 (no ``abandon`` keys);
    - ``a1:ttp_mpc`` / ``a1:ttp_mpc6``   TTP-MPC under A1 (the reference of the decomposition).

    Returns None for a name that is not one of these forms; raises ValueError for a malformed one.
    """
    parts = name.split(":")
    if parts[0] == "trig" and len(parts) == 3:
        comp, sk = parts[1], parts[2]
        if not (sk.startswith("s") and sk[1:].isdigit() and int(sk[1:]) < 5):
            raise ValueError(f"{name!r}: the seed must be s0..s4")
        seed = _seed_spec(CANDIDATE, f"ml_{sk}")
        return {**_comparator_spec(comp), **{a: seed[a] for a in ABANDON_KEYS}}
    if parts[0] == "a1" and len(parts) == 3:
        seed = _seed_spec(parts[1], parts[2])
        return {a: b for a, b in seed.items() if a not in ABANDON_KEYS}
    if parts[0] == "a1" and len(parts) == 2:
        if parts[1] not in ABLATION_COMPARATORS:
            raise ValueError(f"{name!r}: a1:<comp> is for {ABLATION_COMPARATORS}")
        return _comparator_spec(parts[1])
    if parts[0] in ("trig", "a1"):
        raise ValueError(f"malformed ablation arm {name!r}")
    return None


def _spec(name: str) -> dict[str, Any]:
    if name in policy_names():
        return _specs()[name]
    arm = ablation_spec(name)
    if arm is not None:
        return arm
    if ":" in name:                                 # development: "<candidate>:ml_s<k>"
        import cand13
        c, k = name.split(":", 1)
        return cand13.specs(c)[k]
    raise ValueError(f"unknown policy {name!r}")


class Tracked13:
    """A fugu13/bba13 comparator with the session's download history recorded, as the learned trigger reads it
    (``abandon9.session_context`` and ``abandon10.queue_estimate`` read ``policy._hist``). ``inner`` exposes the
    innermost policy for ``specs13.needs_tcp`` (Fugu's TCP_INFO binding). Same class as ``planner_ablation.Tracked13``
    (the simulator ablation), so the browser arm and the simulator arm are the same controller."""

    def __init__(self, pol: Any) -> None:
        from abr.policy.rcabr6 import History
        self._pol, self._History = pol, History
        self.inner = getattr(pol, "inner", pol)
        self._hist = History()
        self.fetch_rule = None

    @property
    def name(self) -> str:
        return str(self._pol.name)

    def reset(self) -> None:
        self._pol.reset()
        self._hist = self._History()

    def decide(self, state: Any) -> int:
        self._hist.observe(state)
        return int(self._pol.decide(state))


def make_policy(name: str) -> Any:
    """A fresh controller with its fetch rule attached (``fetch_rule``: None for A1, the ML's own rule)."""
    import specs13
    spec = _spec(name)
    if spec.get("kind") in ("fugu13", "bba13") and "abandon" in spec:       # ablation arm "trig:fugu|bba:s<k>"
        from abr.eval.abandon11 import fetch_learned11
        from abr.policy.stallnet import StallNet
        rule, args = spec["abandon"]
        if rule != "learned11" or "refetch_frac" in spec:
            raise ValueError("the ablation attaches learned11 only")
        pol = Tracked13(specs13.build({a: b for a, b in spec.items() if a not in ABANDON_KEYS}))
        ts, margin, fill, guard, min_k, smk, persist = args
        pol.fetch_rule = fetch_learned11(pol, StallNet(str(ROOT / spec["abandon_net"])),
                                         float(spec["abandon_threshold"]) * float(ts), float(margin), float(fill),
                                         float(guard), float(min_k), float(smk), int(persist))
        return pol
    return specs13.build(spec)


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
