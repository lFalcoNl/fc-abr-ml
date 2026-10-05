"""Arbiter: a learned switch that, at every segment, decides WHICH competitor's proposal to play.

Why. v6 to v11 imitated a clairvoyant teacher: it drops quality before a tunnel for a reason the
student cannot see, so the student learned noise and needed a hand-set stall veto (validation
ablation: the raw actor stalls 122 s per real window). Here every "teacher" is a CAUSAL controller
that decides from the same information the arbiter has, so "who is right in this situation" is a
learnable question. Validation headroom: the per-episode best of the roster is +34% over Pensieve.

How labels are made (training traces only). At a decision point every expert proposes a rung. For
each expert e the session is FORKED (player state, feature window and e's own internal state are
copied) and e alone drives it for ``horizon`` segments. The fork's value is the faithful linear QoE
of those segments (startup wait priced at mu, as in the metric) plus ``terminal_buffer`` QoE units
per second of buffer left, so a branch that drains the buffer is not rewarded for it. Regret of e =
best value - value of e. The arbiter minimizes its expected regret.

The arbiter's inputs are causal: the standard feature window, the buffer, and every expert's
current proposal relative to the last played rung.
"""
from __future__ import annotations

import copy
import os as _os
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

import numpy as np
import torch
from torch import nn

from abr.config import Config, LadderConfig
from abr.data.traces import Trace
from abr.eval.metrics import Session
from abr.eval.simulator import (
    PlayerState,
    SimConfig,
    _sample_at,
    build_state,
    n_segments_for,
    next_segment_size,
    player_step,
)
from abr.features.pipeline import FeatureExtractor
from abr.features.schema import RawTick
from abr.policy.base import State
from abr.policy.lcb import ConformalLCB
from abr.policy.pensieve import PensievePolicy

Arr = np.ndarray[Any, Any]

# Which competitors the switch chooses among (ARBITER_EXPERTS, comma-separated). Learned experts:
# *_v11 = trained in the OLD physics; pensieve_v12 = retrained in the fixed physics (v12 step 2);
# fcabr_v12 = our controller's DAgger recipe retrained in the fixed physics.
EXPERT_NAMES: tuple[str, ...] = tuple(_os.environ.get(
    "ARBITER_EXPERTS", "bola,robustmpc,ewma,pensieve_v11,fcabr_v11").split(","))


def build_experts(cfg: Config, art: Path = Path("artifacts"),
                  names: Sequence[str] = EXPERT_NAMES) -> list[Any]:
    """The competitors the arbiter chooses among, each a fresh stateful Policy."""
    from abr.cli import _roster
    from abr.training.pensieve_rl import load_pensieve
    r = _roster(cfg, art / "v11" / "seed7" / "model.pt")
    pool = {"bola": r["bola"], "robustmpc": r["robustmpc"], "ewma": r["ewma"],
            "fcabr_v11": r["fcabr_full"], "fcabr_safe": r["fcabr_safe"]}
    if "pensieve_v11" in names:
        net, _ = load_pensieve(str(art / "v11_baselines" / "pensieve_s123.pt"))
        pool["pensieve_v11"] = PensievePolicy(net, cfg.ladder, name="pensieve_v11")
    if "pensieve_v12" in names:
        net, _ = load_pensieve(str(art / "v12_baselines" / "pensieve.pt"))
        pool["pensieve_v12"] = PensievePolicy(net, cfg.ladder, name="pensieve_v12")
    if "fcabr_v12" in names:
        pool["fcabr_v12"] = _roster(cfg, art / "v12_dagger" / "seed7" / "model.pt")["fcabr_full"]
    return [pool[n] for n in names]


def _share_nets(p: Any) -> dict[int, Any]:
    """Deepcopy memo that SHARES torch modules (weights are read-only; copying them is waste)."""
    memo: dict[int, Any] = {}
    for v in vars(p).values():
        if isinstance(v, nn.Module):
            memo[id(v)] = v
    return memo


def clone_policy(p: Any) -> Any:
    """Deep copy of a stateful policy that shares (does not copy) its torch modules."""
    return copy.deepcopy(p, _share_nets(p))


def told_played(p: Any, rung: int) -> None:
    """Tell a stateful expert which rung was actually played.

    Pensieve folds its OWN pending rung into its history; when another expert's proposal was
    played that would be wrong.
    """
    if isinstance(p, PensievePolicy):
        p._pending_rung = rung


class Rollout:
    """One session, stepped segment by segment, exactly as abr.eval.simulator.simulate does."""

    def __init__(self, trace: Trace, ladder: LadderConfig, sim: SimConfig, experts: list[Any]) -> None:
        self.trace, self.ladder, self.sim = trace, ladder, sim
        self.ps = PlayerState(lcb=ConformalLCB(sim.policy.step_delta))
        self.ext = FeatureExtractor(sim.feature)
        self.experts = experts
        for e in experts:
            e.reset()
        self.ext.reset()
        self.n = n_segments_for(trace, ladder)
        self.rungs: list[int] = []
        self.rebuf: list[float] = []
        self.startup_s = 0.0

    @property
    def done(self) -> bool:
        """True once every segment of the trace has been played."""
        return len(self.rungs) >= self.n

    def state(self) -> State:
        """Causal policy state at the current decision point."""
        sample = _sample_at(self.trace, self.ps.t_s)
        return build_state(self.ps, sample, self.sim.feature.window, self.ext.window_tensor())

    def step(self, rung: int, mu: float) -> float:
        """Play ``rung``; return this segment's faithful-QoE contribution (un-normalized)."""
        ld = self.ladder
        rung = max(0, min(ld.n_rungs - 1, int(rung)))
        last = self.rungs[-1] if self.rungs else None
        was_playing = self.ps.playing
        st = player_step(self.ps, self.trace, ld, rung)
        wait = st.rebuffer_s if was_playing else st.download_time_s
        if not was_playing:
            self.startup_s += st.download_time_s
        nsize, nratio = next_segment_size(self.ps, ld, rung)
        s = st.sample
        self.ext.update(RawTick(
            next_size_kbit=nsize, next_size_ratio=nratio, throughput_kbps=st.measured_tp_kbps,
            buffer_s=self.ps.buffer_s, rtt_ms=s.rtt_ms, queue_delay_ms=s.queue_delay_ms,
            jitter_ms=s.jitter_ms, packet_loss=s.packet_loss, cross_traffic=s.cross_traffic,
            bitrate_kbps=st.bitrate_kbps, download_time_s=st.download_time_s,
            stall_events=self.ps.cum_stall_events, stall_duration_s=self.ps.cum_stall_s,
            switch_count=self.ps.cum_switches, time_since_switch_s=self.ps.time_since_switch_s,
            time_since_stall_s=self.ps.time_since_stall_s))
        self.rungs.append(rung)
        self.rebuf.append(st.rebuffer_s)
        q = ld.mbps(rung)
        return q - mu * wait - (abs(q - ld.mbps(last)) if last is not None else 0.0)

    def fork(self, keep_expert: int) -> Rollout:
        """Copy of the session in which only expert ``keep_expert`` keeps its internal state."""
        f = copy.copy(self)
        f.ps = self.ps.clone()
        f.ext = copy.deepcopy(self.ext)
        f.experts = [clone_policy(self.experts[keep_expert])]
        f.rungs, f.rebuf = list(self.rungs), list(self.rebuf)
        return f

    def session(self) -> Session:
        """The segments played so far as a metrics Session."""
        return Session(rungs=tuple(self.rungs), rebuffer_s=tuple(self.rebuf), ladder=self.ladder,
                       scenario=self.trace.name, seed=self.trace.seed, startup_s=self.startup_s)


def branch_values(ro: Rollout, proposals: list[int], horizon: int, mu: float,
                  terminal_buffer: float) -> Arr:
    """Value of following each expert for ``horizon`` segments from the current decision."""
    vals = np.empty(len(proposals))
    for i, first in enumerate(proposals):
        f = ro.fork(i)
        e = f.experts[0]
        v = f.step(first, mu)
        told_played(e, first)
        for _ in range(horizon - 1):
            if f.done:
                break
            r = e.decide(f.state())
            v += f.step(r, mu)
            told_played(e, r)
        vals[i] = v + terminal_buffer * f.ps.buffer_s
    return vals


# ------------------------------------------------------------------------------- the arbiter


_FC: dict[str, Any] = {}


def _forecast_features(state: State, ladder: LadderConfig) -> Arr:
    """Optional forecaster features (empty unless ARBITER_FC=<forecast dir> is set).

    The trained forecaster's log quantiles of the horizon's effective throughput (relative to the
    last goodput) and its collapse hazards.
    Both were trained on TRAIN traces only (scripts_train_forecast_v12.py).
    """
    d = _os.environ.get("ARBITER_FC")
    if not d:
        return np.zeros(0, dtype=np.float32)
    if "fc" not in _FC:
        from abr.training import forecast as fmod
        _FC["F"] = fmod
        _FC["fc"] = fmod.Forecaster.load(str(Path(d) / "forecaster.pt"))
        _FC["hz"] = [fmod.Hazard.load(str(Path(d) / f"hazard_{f}.pt")) for f in (0.35, 0.5)]
    fm = _FC["F"]
    x = fm.features(state, ladder.bitrates_kbps)[None, :]
    q = np.log(_FC["fc"].quantiles_kbps(x)[0] / 1000.0)
    last = np.log(max(state.throughput_kbps, 1.0) / 1000.0)
    hz = [float(h.prob(x)[0]) for h in _FC["hz"]]
    return cast(Arr, np.concatenate([q, q - last, hz]).astype(np.float32))


def arbiter_input(state: State, proposals: Sequence[int], ladder: LadderConfig) -> Arr:
    """Causal input vector for the arbiter.

    Feature window (flattened), buffer, playing flag, each proposal (absolute and relative to the
    last played rung, in rung units / n_rungs).
    """
    n = ladder.n_rungs
    fw = (state.features if state.features is not None
          else np.zeros((1, 1), dtype=np.float32)).reshape(-1)
    props = np.asarray(proposals, dtype=np.float32)
    extra = np.concatenate([
        [state.buffer_s / ladder.buffer_cap_s, 1.0 if state.playing else 0.0,
         state.last_rung / (n - 1)],
        props / (n - 1), (props - state.last_rung) / (n - 1)]).astype(np.float32)
    return np.concatenate([fw.astype(np.float32), extra, _forecast_features(state, ladder)])


class ArbiterNet(nn.Module):
    """MLP scoring each expert (logits over experts)."""

    def __init__(self, n_in: int, n_experts: int, hidden: int = 128) -> None:
        super().__init__()
        self.net = nn.Sequential(nn.Linear(n_in, hidden), nn.ReLU(), nn.Dropout(0.1),
                                 nn.Linear(hidden, hidden), nn.ReLU(), nn.Linear(hidden, n_experts))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Return one logit per expert for each input row."""
        return cast(torch.Tensor, self.net(x))


@dataclass
class ArbiterData:
    """Arbiter training set: inputs and per-expert regrets."""

    x: Arr        # (N, n_in)
    regret: Arr   # (N, E), >= 0, 0 for the best expert


def train_arbiter(data: ArbiterData, n_experts: int, epochs: int = 40, seed: int = 0,
                  lr: float = 1e-3, net: ArbiterNet | None = None) -> ArbiterNet:
    """Minimize expected regret E_{p(e|x)}[regret(e)] (cost-sensitive classification)."""
    torch.manual_seed(seed)
    x = torch.from_numpy(data.x)
    reg = torch.from_numpy(data.regret.astype(np.float32))
    reg = reg / (reg.std() + 1e-6)       # scale only; argmin unchanged
    net = net or ArbiterNet(x.shape[1], n_experts)
    opt = torch.optim.Adam(net.parameters(), lr=lr, weight_decay=1e-4)
    g = torch.Generator().manual_seed(seed)
    net.train()
    for _ in range(epochs):
        perm = torch.randperm(len(x), generator=g)
        for i in range(0, len(x), 512):
            b = perm[i:i + 512]
            p = torch.softmax(net(x[b]), dim=1)
            loss = (p * reg[b]).sum(dim=1).mean()
            opt.zero_grad()
            loss.backward()  # type: ignore[no-untyped-call]  # torch stubs mark Tensor.backward untyped
            opt.step()
    return net.eval()


class ArbiterPolicy:
    """Roster adapter: runs every expert each segment and plays the one the arbiter picks."""

    def __init__(self, net: ArbiterNet | Sequence[ArbiterNet] | None, experts: list[Any], ladder: LadderConfig,
                 name: str = "arbiter", fixed: int | None = None) -> None:
        self._net, self._experts, self._ladder, self._name = net, experts, ladder, name
        self._fixed = fixed
        self.last_choice: int | None = None

    @property
    def name(self) -> str:
        """Roster name of this policy."""
        return self._name

    def reset(self) -> None:
        """Reset every expert and forget the last choice."""
        for e in self._experts:
            e.reset()
        self.last_choice = None

    def decide(self, state: State) -> int:
        """Ask every expert, let the arbiter (or ``fixed``) pick one, and play its proposal."""
        props: list[int] = [e.decide(state) for e in self._experts]
        if self._fixed is not None:
            k = self._fixed
        else:
            with torch.no_grad():
                x = torch.from_numpy(arbiter_input(state, props, self._ladder)).unsqueeze(0)
                nets = cast(Sequence[ArbiterNet],
                            self._net if isinstance(self._net, (list, tuple)) else [self._net])
                # an ensemble averages the members' choice probabilities
                p = cast(torch.Tensor, sum(torch.softmax(n(x), dim=1) for n in nets))
                k = int(p.argmax(dim=1).item())
        self.last_choice = k
        rung = props[k]
        for e in self._experts:
            told_played(e, rung)
        return rung
