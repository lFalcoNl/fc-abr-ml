"""The decision side of the real-player harness: the exact Python controllers, fed with what the browser measured.

The browser player reports each finished segment (the rung it delivered, its bytes, the whole fetch time and the
delivered transfer's own time, the time to first byte) and its buffer level when it asks for the next rung. A
``MeasuredSession`` keeps the simulator's own ``PlayerState`` bookkeeping on those measurements and hands the
controller a ``State`` built by the simulator's ``build_state`` (physics v4), so a controller cannot tell the
real player from the simulator except by what the network actually did.

Controllers are built by the frozen PREREG6 factories (``ml6.ml_policy`` for the ML seeds of candidate h1,
``ml6.comparator`` for the comparators at the settings frozen on dev-select-6).
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))

from abr.config import Config  # noqa: E402
from abr.eval.simulator import PlayerState, build_state  # noqa: E402
from abr.policy.lcb import ConformalLCB  # noqa: E402

CANDIDATE = ROOT / "pipeline" / "candidates6" / "h1.json"
COMPARATORS = ("ttp_mpc", "ttp_mpc6", "mpc", "pensieve_puffer")


def policy_names() -> list[str]:
    return [f"ml_s{i}" for i in range(5)] + list(COMPARATORS)


def make_policy(name: str) -> Any:
    """A fresh controller: ML seed ``ml_s{i}`` of candidate h1, or a comparator at its frozen dev-select-6 settings."""
    import ml6
    if name.startswith("ml_s"):
        cand = json.loads(CANDIDATE.read_text())
        s = cand["seeds"][int(name[4:])]
        return ml6.ml_policy(net_path=s["net"], **cand["settings"], **({"ttp_net": s["ttp_net"]} if "ttp_net" in s else {}))
    if name not in COMPARATORS:
        raise ValueError(f"unknown policy {name!r}")
    return ml6.comparator(name, ml6.comparator_params("dev6"))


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

    def __init__(self, policy: Any) -> None:
        from p4 import sim_config
        sc = sim_config(True)                     # the confirmatory physics: v4 with abandonment rule A1
        self.ladder = Config().ladder
        self.window = sc.feature.window
        self.policy = policy
        self.ps = PlayerState(lcb=ConformalLCB(sc.policy.step_delta))
        self.policy.reset()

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
        if self.ps.segment_index == 0:
            return 0
        self.ps.buffer_s, self.ps.playing = buffer_s, playing
        st = build_state(self.ps, None, self.window, None, "v4", self.ladder)   # type: ignore[arg-type]
        return max(0, min(self.ladder.n_rungs - 1, int(self.policy.decide(st))))
