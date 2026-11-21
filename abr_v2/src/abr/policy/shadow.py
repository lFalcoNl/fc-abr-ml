"""Shadow players: causal, per-link evidence of how each competitor WOULD have done.

Why. The regime study (evidence/v12/regime_study_report.md) found no single controller best
everywhere: BOLA wins steady links, the RL-trained Pensieve wins volatile ones, EWMA wins fiber.
A switch that does not know which environment it is in cannot pick the right one. Here every
expert drives its own virtual player, fed the SAME measured goodput as the real session, with its
own buffer and rung history, scored segment by segment with the faithful QoE. The running scores
identify the environment from data already observed (no future, no trace access).

Approximations (stated): a shadow's download time is its segment size over the goodput the real
player just measured (trace-driven, so throughput does not depend on the rung), shadows share the
real session's feature window, and shadow wall time is not tracked separately.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Any, cast

import numpy as np
import numpy.typing as npt

from abr.config import LadderConfig
from abr.policy.base import State
from abr.policy.pensieve import PensievePolicy


def _told(p: Any, rung: int) -> None:
    """Tell a Pensieve policy which rung was actually played."""
    if isinstance(p, PensievePolicy):
        p._pending_rung = rung


@dataclass
class _Shadow:
    policy: Any
    buffer_s: float = 0.0
    last_rung: int = 0
    playing: bool = False
    pending: int | None = None
    n: int = 0
    ew: list[float] = field(default_factory=list)      # one EW mean per alpha
    total: float = 0.0
    stalls: int = 0


class ShadowBank:
    """One shadow player per expert; ``scores()`` returns the EW mean QoE per expert and alpha."""

    def __init__(self, experts: list[Any], ladder: LadderConfig, mu: float = 16.0,
                 alphas: tuple[float, ...] = (0.05, 0.1, 0.2, 0.4)) -> None:
        self._ladder, self._mu, self._alphas = ladder, float(mu), tuple(alphas)
        self._sh = [_Shadow(policy=copy.deepcopy(e) if not _has_net(e) else _clone_shared(e),
                            ew=[0.0] * len(self._alphas)) for e in experts]

    def reset(self) -> None:
        """Reset every shadow player to the start of a session."""
        for s in self._sh:
            s.policy.reset()
            s.buffer_s, s.last_rung, s.playing, s.pending = 0.0, 0, False, None
            s.n, s.total, s.stalls = 0, 0.0, 0
            s.ew = [0.0] * len(self._alphas)

    def _advance(self, s: _Shadow, tp_kbps: float, rtt_s: float) -> None:
        ld = self._ladder
        seg, cap = ld.segment_duration_s, ld.buffer_cap_s
        r = cast(int, s.pending)
        dl = ld.bitrates_kbps[r] * seg / max(tp_kbps, 1.0) + rtt_s
        if s.playing:
            if s.buffer_s + seg > cap:                       # wait at a full buffer
                s.buffer_s = cap - seg
            wait = max(0.0, dl - s.buffer_s)
            s.buffer_s = min(cap, max(0.0, s.buffer_s - dl) + seg)
            s.stalls += int(wait > 1e-6)
        else:
            wait = dl                                        # startup wait, priced like a stall
            s.buffer_s = min(cap, s.buffer_s + seg)
            s.playing = s.buffer_s >= ld.startup_buffer_s
        q = ld.mbps(r)
        reward = q - self._mu * wait - (abs(q - ld.mbps(s.last_rung)) if s.n else 0.0)
        s.last_rung, s.n = r, s.n + 1
        s.total += reward
        for i, a in enumerate(self._alphas):
            s.ew[i] = reward if s.n == 1 else (1 - a) * s.ew[i] + a * reward

    def observe_and_decide(self, state: State) -> None:
        """Fold in the goodput the real player just measured, then let every shadow decide."""
        if state.throughput_history_kbps:
            for s in self._sh:
                if s.pending is not None:
                    self._advance(s, state.throughput_kbps, state.rtt_ms / 1000.0)
        for s in self._sh:
            st = State(buffer_s=s.buffer_s, last_rung=s.last_rung, throughput_kbps=state.throughput_kbps,
                       throughput_history_kbps=state.throughput_history_kbps, rtt_ms=state.rtt_ms,
                       lcb_kbps=state.lcb_kbps, features=state.features, playing=s.playing)
            r = max(0, min(self._ladder.n_rungs - 1, int(s.policy.decide(st))))
            _told(s.policy, r)
            s.pending = r

    def scores(self) -> npt.NDArray[np.float64]:
        """(n_experts, n_alphas) EW mean per-segment QoE (0 before the first observation)."""
        return np.array([s.ew for s in self._sh], dtype=np.float64)

    def features(self) -> npt.NDArray[np.float32]:
        """Arbiter inputs: EW scores relative to the best, shadow buffers, stall counts."""
        sc = self.scores()
        rel = sc - sc.max(axis=0, keepdims=True)
        buf = np.array([s.buffer_s / self._ladder.buffer_cap_s for s in self._sh])
        st = np.array([min(s.stalls, 5) / 5.0 for s in self._sh])
        n = min(self._sh[0].n, 20) / 20.0 if self._sh else 0.0
        return cast(npt.NDArray[np.float32],
                    np.concatenate([np.tanh(rel.ravel() / 4.0), buf, st, [n]]).astype(np.float32))


def _has_net(p: Any) -> bool:
    """Whether the policy holds any torch module as a direct attribute."""
    from torch import nn
    return any(isinstance(v, nn.Module) for v in vars(p).values())


def _clone_shared(p: Any) -> Any:
    """Copy a policy but share its (read-only) torch modules."""
    from torch import nn
    memo = {id(v): v for v in vars(p).values() if isinstance(v, nn.Module)}
    return copy.deepcopy(p, memo)


class HedgeSwitch:
    """Follow the leader among experts, judged by their shadow players.

    Play the real proposal of the expert whose shadow has the best recent
    QoE (EW mean at ``alpha``); switch away from the current expert only if another leads by more
    than ``margin`` (QoE units per segment). No learning; two knobs chosen on development data.
    """

    def __init__(self, experts: list[Any], shadow_experts: list[Any], ladder: LadderConfig, alpha_index: int = 1,
                 margin: float = 0.2, default: int = 0, name: str = "hedge") -> None:
        self._experts, self._ladder, self._name = experts, ladder, name
        self._bank = ShadowBank(shadow_experts, ladder)
        self._ai, self._margin, self._default = alpha_index, float(margin), default
        self._cur = default
        self.last_choice: int | None = None

    @property
    def name(self) -> str:
        """Policy name."""
        return self._name

    def reset(self) -> None:
        """Reset the experts, the shadow bank and the current choice."""
        for e in self._experts:
            e.reset()
        self._bank.reset()
        self._cur = self._default
        self.last_choice = None

    def decide(self, state: State) -> int:
        """Update the shadows, then play the current leader's proposal."""
        self._bank.observe_and_decide(state)
        props: list[int] = [e.decide(state) for e in self._experts]
        sc = self._bank.scores()[:, self._ai]
        if self._bank._sh[0].n >= 2:
            lead = int(np.argmax(sc))
            if sc[lead] > sc[self._cur] + self._margin:
                self._cur = lead
        self.last_choice = self._cur
        rung = props[self._cur]
        for e in self._experts:
            _told(e, rung)
        return rung
