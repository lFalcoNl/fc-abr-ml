"""Pensieve baseline: the canonical learned ABR controller (Mao, Netravali, Alizadeh, SIGCOMM 2017).

A faithful re-implementation trained IN THIS substrate so the comparison is fair: the same simulator, the
same train seeds, and a matched optimization budget (see training/pensieve_rl.py). The network follows the
paper: 1D convolutions over the past-k throughput and download-time histories and over the next-chunk
sizes, scalar inputs for buffer / remaining-chunks / last bitrate, merged into actor (softmax over rungs)
and critic heads. The policy is unconstrained (no safety layer), exactly as published, so the roster
compares FC-ABR against Pensieve as Pensieve is.

The policy keeps its own per-session history (download times are reconstructed from the chosen rung and
the measured goodput), mirroring what the player-side agent observes in the paper's setup.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Callable
from typing import Any

import torch
from torch import Tensor, nn

from abr.config import LadderConfig
from abr.policy.base import State

K_HIST = 8              # history length for throughput / download-time inputs (paper: 8)
_TP_SCALE = 10000.0     # kbps -> ~[0,1]
_DL_SCALE = 10.0        # seconds -> ~[0,1]
_SIZE_SCALE = 8000.0    # kbit -> ~[0,1] for next-chunk sizes
_BUF_SCALE = 15.0       # seconds (ladder cap)
_NOMINAL_CHUNKS = 60.0  # nominal session length for the remaining-chunks input


class PensieveNet(nn.Module):
    """Actor-critic network with the paper's input structure."""

    def __init__(self, n_rungs: int, hidden: int = 128, n_extra: int = 0) -> None:
        """Build the conv/FC feature extractors and the actor + critic heads.

        ``n_extra`` > 0 appends extra scalar inputs (v13 agent); 0 is the published network.
        """
        super().__init__()
        self.n_rungs = int(n_rungs)
        self.n_extra = int(n_extra)
        self.conv_tp = nn.Sequential(nn.Conv1d(1, hidden, kernel_size=4), nn.ReLU())
        self.conv_dl = nn.Sequential(nn.Conv1d(1, hidden, kernel_size=4), nn.ReLU())
        self.conv_size = nn.Sequential(nn.Conv1d(1, hidden, kernel_size=4), nn.ReLU())
        self.fc_scalar = nn.Sequential(nn.Linear(3 + self.n_extra, hidden), nn.ReLU())
        conv_out = hidden * (K_HIST - 3) * 2 + hidden * (n_rungs - 3) + hidden
        self.merge = nn.Sequential(nn.Linear(conv_out, hidden), nn.ReLU())
        self.actor = nn.Linear(hidden, n_rungs)
        self.critic = nn.Linear(hidden, 1)

    def forward(self, tp: Tensor, dl: Tensor, sizes: Tensor, scalars: Tensor) -> tuple[Tensor, Tensor]:
        """Return (actor logits, value). Inputs are (B, K)/(B, n_rungs)/(B, 3)."""
        b = tp.shape[0]
        f_tp = self.conv_tp(tp.unsqueeze(1)).reshape(b, -1)
        f_dl = self.conv_dl(dl.unsqueeze(1)).reshape(b, -1)
        f_sz = self.conv_size(sizes.unsqueeze(1)).reshape(b, -1)
        f_sc = self.fc_scalar(scalars)
        h = self.merge(torch.cat([f_tp, f_dl, f_sz, f_sc], dim=1))
        return self.actor(h), self.critic(h).squeeze(-1)


class PensieveObs:
    """Per-session observation builder (the agent's own history, reset each episode)."""

    def __init__(self, ladder: LadderConfig, extra_fn: Callable[[State], Any] | None = None) -> None:
        """Track the histories the canonical inputs need.

        ``extra_fn(state)`` (optional) returns extra scalar inputs appended after the three canonical ones.
        """
        self._ladder = ladder
        self._extra_fn = extra_fn
        self._tp: deque[float] = deque(maxlen=K_HIST)
        self._dl: deque[float] = deque(maxlen=K_HIST)
        self._chunk = 0

    def reset(self) -> None:
        """Clear per-session history."""
        self._tp.clear()
        self._dl.clear()
        self._chunk = 0
        reset = getattr(self._extra_fn, "reset", None)
        if reset is not None:
            reset()

    def update_after_download(self, chosen_rung: int, measured_tp_kbps: float) -> None:
        """Record the finished download (download time reconstructed from size and goodput)."""
        size_kbit = self._ladder.bitrates_kbps[chosen_rung] * self._ladder.segment_duration_s
        dl_s = size_kbit / max(1e-6, measured_tp_kbps)
        self._tp.append(measured_tp_kbps)
        self._dl.append(dl_s)
        self._chunk += 1

    def tensors(self, state: State) -> tuple[Tensor, Tensor, Tensor, Tensor]:
        """The four normalized model inputs for the current decision.

        Under physics v4 (the state carries the observed history) the inputs come from the state: measured
        goodputs, the real download times, and the manifest's real next-chunk sizes (the published input).
        The simulator fetched the first chunk, so the chunk count is the decisions so far plus one.
        """
        if state.size_history_kbit:
            self._chunk += 1
            tp = list(state.throughput_history_kbps)[-K_HIST:]
            dl = list(state.download_history_s)[-K_HIST:]
            sizes = [x / _SIZE_SCALE for x in state.sizes_ahead_kbit[0]]
        else:
            tp = list(self._tp)
            dl = list(self._dl)
            sizes = [self._ladder.bitrates_kbps[r] * self._ladder.segment_duration_s / _SIZE_SCALE
                     for r in range(self._ladder.n_rungs)]
        tp = [0.0] * (K_HIST - len(tp)) + tp
        dl = [0.0] * (K_HIST - len(dl)) + dl
        remaining = max(0.0, 1.0 - self._chunk / _NOMINAL_CHUNKS)
        scalars = [state.buffer_s / _BUF_SCALE, remaining,
                   self._ladder.bitrates_kbps[state.last_rung] / _TP_SCALE]
        if self._extra_fn is not None:
            scalars = scalars + [float(x) for x in self._extra_fn(state)]
        return (
            torch.tensor([[x / _TP_SCALE for x in tp]], dtype=torch.float32),
            torch.tensor([[x / _DL_SCALE for x in dl]], dtype=torch.float32),
            torch.tensor([sizes], dtype=torch.float32),
            torch.tensor([scalars], dtype=torch.float32),
        )


class RttInputs:
    """Fair-information control inputs: the RTT the player observes now and at the previous decision.

    The same two signals the lookahead controller's channel model conditions on, so a Pensieve agent
    with these inputs is the matched-information baseline (HARD_SCENARIO_RULE.md).
    """

    n = 2

    def __init__(self) -> None:
        self._prev: float | None = None

    def reset(self) -> None:
        """Forget the previous decision at a session start."""
        self._prev = None

    def __call__(self, state: State) -> list[float]:
        """The two normalised RTT inputs for this decision."""
        now = float(state.rtt_ms)
        prev = now if self._prev is None else self._prev
        self._prev = now
        return [(now - 60.0) / 60.0, (prev - 60.0) / 60.0]


class PensievePolicy:
    """Roster adapter: greedy (argmax) Pensieve decisions at evaluation time."""

    def __init__(self, net: PensieveNet, ladder: LadderConfig, name: str = "pensieve",
                 extra_fn: Callable[[State], Any] | None = None) -> None:
        """Wrap a trained network for deterministic evaluation."""
        self._net = net.eval()
        self._ladder = ladder
        self._name = name
        self._obs = PensieveObs(ladder, extra_fn)
        self._pending_rung: int | None = None

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """Clear the per-session observation history."""
        self._obs.reset()
        self._pending_rung = None

    def decide(self, state: State) -> int:
        """Argmax action from the trained actor (no safety layer, as published)."""
        # fold in the outcome of the previous decision (its goodput arrives with this state)
        if self._pending_rung is not None and state.throughput_history_kbps and not state.size_history_kbit:
            self._obs.update_after_download(self._pending_rung, state.throughput_history_kbps[-1])
        with torch.no_grad():
            logits, _ = self._net(*self._obs.tensors(state))
        rung = int(logits.argmax(dim=1).item())
        self._pending_rung = rung
        return rung
