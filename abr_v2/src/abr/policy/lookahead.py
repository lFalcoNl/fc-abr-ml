"""Learned-world-model lookahead controller ("lookahead ML", HARD_SCENARIO_RULE.md).

Model-free learned controllers (Pensieve, the FC-ABR selector) must learn the buffer dynamics and the
channel at once from reward alone. This controller splits the two:

* The channel is LEARNED from training traces as a conditional generative model: an analog ensemble
  (nearest neighbours in a causal feature space) whose members are the bandwidth futures that actually
  followed similar situations in the TRAINING traces, rescaled to the current link level. It is
  non-parametric, so it reproduces fades, their durations and their precursors as they occur in data.
* The player is known: the rollout uses the simulator's own buffer physics (download, idle at a full
  buffer, startup fill, rebuffer), vectorised over futures.

At each decision every candidate rung is scored by its expected linear QoE over the sampled futures for
a few segments, with the later segments chosen by a causal rate rule inside each future (the rollout
algorithm: improvement over a base policy, never clairvoyant), plus a learned-free terminal value on the
buffer left. The best expected rung is played. Only causal state is used: measured goodput history,
buffer, last rung, and the RTT the player observes now.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.data.traces import Trace
from abr.policy.base import State

FUTURE_S = 64          # seconds of future stored per bank entry
N_HIST = 6             # goodput samples in the feature vector


def _level(hist: list[float]) -> float:
    """Reference link level: median of the last 8 measured goodputs (robust to a single fade)."""
    h = sorted(hist[-8:])
    return float(h[len(h) // 2]) if h else 1000.0


def causal_features(hist: list[float], rtts: list[float], use_rtt: bool) -> tuple[NDArray[Any], float]:
    """Feature vector of one decision and its reference level L (kbps).

    Goodputs enter as log ratios to L (scale-free), plus log L itself and the spread of recent ratios;
    with ``use_rtt`` the RTT now and at the previous decision (the queue-delay precursor).
    """
    lvl = max(_level(hist), 50.0)
    h = hist[-N_HIST:]
    lr = [math.log(max(x, 1.0) / lvl) for x in h]
    lr = [0.0] * (N_HIST - len(lr)) + lr
    spread = float(np.std(lr[-5:])) if len(h) >= 2 else 0.0
    feats = lr + [math.log(lvl / 1000.0), spread, min(len(hist), 8) / 8.0]
    if use_rtt:
        r_now = rtts[-1] if rtts else 50.0
        r_prev = rtts[-2] if len(rtts) >= 2 else r_now
        feats += [(r_now - 60.0) / 60.0, (r_prev - 60.0) / 60.0]
    return np.asarray(feats, dtype=np.float32), lvl


# feature weights for the neighbour search (after standardisation); newest goodput and RTT weigh most
def _weights(use_rtt: bool) -> NDArray[Any]:
    w = [0.4, 0.5, 0.6, 0.8, 1.0, 1.4, 0.8, 0.6, 0.3]
    if use_rtt:
        w += [1.6, 0.8]
    return np.asarray(w, dtype=np.float32)


@dataclass
class WorldBank:
    """Analog-ensemble channel model: causal features -> bandwidth futures relative to the level."""

    x: NDArray[Any]        # (n, d) raw features
    fut: NDArray[Any]      # (n, FUTURE_S) future bandwidth / L, per second from the decision
    use_rtt: bool
    rfut: NDArray[Any] | None = None   # (n, FUTURE_S) future RTT (ms) the player would observe

    def __post_init__(self) -> None:
        from scipy.spatial import cKDTree
        self._mu = self.x.mean(axis=0)
        self._sd = self.x.std(axis=0) + 1e-3
        self._w = _weights(self.use_rtt)[: self.x.shape[1]]
        self._tree = cKDTree((self.x - self._mu) / self._sd * self._w)

    def neighbours(self, feats: NDArray[Any], k: int) -> NDArray[Any]:
        """Indices of the k nearest training situations."""
        _, idx = self._tree.query((feats - self._mu) / self._sd * self._w, k=k)
        return np.asarray(np.atleast_1d(idx))

    def query(self, feats: NDArray[Any], k: int) -> NDArray[Any]:
        """(k, FUTURE_S) relative futures of the k nearest training situations."""
        return np.asarray(self.fut[self.neighbours(feats, k)])

    def save(self, path: str | Path) -> None:
        """Write the bank as a compressed npz."""
        extra = {} if self.rfut is None else {"rfut": self.rfut}
        np.savez_compressed(path, x=self.x, fut=self.fut, use_rtt=np.asarray(self.use_rtt), **extra)

    @staticmethod
    def load(path: str | Path) -> WorldBank:
        """Load a bank written by save."""
        d = np.load(path)
        return WorldBank(d["x"], d["fut"], bool(d["use_rtt"]), d["rfut"] if "rfut" in d.files else None)


def build_bank(traces: list[Trace], ladder: LadderConfig, behaviors: list[Any], use_rtt: bool) -> WorldBank:
    """Run each behaviour policy on each TRAINING trace and record (features, future) at every decision."""
    from abr.eval.simulator import PlayerState, _index, build_state, n_segments_for, player_step
    from abr.policy.lcb import ConformalLCB

    xs: list[NDArray[Any]] = []
    fs: list[NDArray[Any]] = []
    rs: list[NDArray[Any]] = []
    for tr in traces:
        bw = np.asarray([s.bandwidth_kbps for s in tr.samples], dtype=np.float32)
        rt = np.asarray([s.rtt_ms for s in tr.samples], dtype=np.float32)
        n = len(bw)
        for pol in behaviors:
            pol.reset()
            ps = PlayerState(lcb=ConformalLCB(0.2))
            rtts: list[float] = []
            for _ in range(n_segments_for(tr, ladder)):
                sample = tr.samples[_index(tr, ps.t_s)]
                rtts.append(sample.rtt_ms)
                if ps.tp_history:
                    f, lvl = causal_features(ps.tp_history, rtts, use_rtt)
                    i0 = int(ps.t_s)
                    idx = np.arange(i0, i0 + FUTURE_S)
                    idx = idx % n if REAL_TIME_PLAYBACK else np.minimum(idx, n - 1)
                    xs.append(f)
                    fs.append(bw[idx] / lvl)
                    rs.append(rt[idx])
                rung = pol.decide(build_state(ps, sample, 10, None))
                player_step(ps, tr, ladder, max(0, min(ladder.n_rungs - 1, rung)))
    return WorldBank(np.stack(xs), np.stack(fs).astype(np.float32), use_rtt, np.stack(rs).astype(np.float32))


@dataclass(frozen=True)
class LookaheadConfig:
    """Planner knobs (selected on development seeds only)."""

    k: int = 48               # sampled futures per decision
    horizon: int = 4          # segments rolled out per candidate
    alpha: float = 0.85       # base-rule rate safety inside a rollout ("rule" mode)
    alphas: tuple[float, ...] = (0.3, 0.5, 0.7, 0.9, 1.1)   # continuation family ("policy" mode)
    buf_floor_s: float = 4.0  # base rule steps down when the buffer would fall below this
    terminal_w: float = 1.0   # value (QoE per segment units) of one second of buffer left
    mu: float = 16.0
    gamma: float = 1.0        # per-segment discount inside the rollout
    # "rule": continuation by the base rule at ``alpha``; "policy": the best continuation of the family
    # ``alphas`` in expectation (chosen jointly for all futures, so never clairvoyant); "openloop": the
    # best fixed rung sequence in expectation.
    mode: str = "policy"
    max_step: int = 2         # open-loop sequences change by at most this many rungs per segment
    # with a base network (LookaheadPolicy(base_net=...)), its greedy policy joins the continuation
    # family; "net_only" makes it the only continuation (pure rollout improvement of that policy)
    net_only: bool = False
    # > 0: play the first base network's own rung unless the planner's best beats it by this much
    # (expected rollout value, QoE x segments)
    margin: float = 0.0


class _Channel:
    """K sampled futures (bandwidth, and the RTT the player would see) for vectorised rollouts."""

    def __init__(self, futures: NDArray[Any], rtt_ms: NDArray[Any] | None = None, rtt_now_ms: float = 60.0) -> None:
        self.bw = np.maximum(futures, 1.0)                               # (K, n_t) kbps per second
        k, t = self.bw.shape
        self.n_t = t
        self.rtt = rtt_ms if rtt_ms is not None else np.full((k, t), rtt_now_ms)
        cum = np.zeros((k, t + 1))
        np.cumsum(self.bw, axis=1, out=cum[:, 1:])
        self.cum = cum
        self.off = float(cum[:, -1].max()) + 1.0
        self.flat = (cum + np.arange(k)[:, None] * self.off).ravel()

    def rtt_at(self, kidx: NDArray[Any], t: NDArray[Any]) -> NDArray[Any]:
        """RTT (ms) observed at relative time t on future kidx."""
        return np.asarray(self.rtt[kidx, np.minimum(t.astype(np.int64), self.n_t - 1)])

    def download(self, kidx: NDArray[Any], t0: NDArray[Any], size: NDArray[Any], rtt_s: NDArray[Any]) -> NDArray[Any]:
        """Seconds to deliver ``size`` kbit starting at relative time ``t0`` on future ``kidx``."""
        t = t0 + rtt_s
        n_t = self.n_t
        tc = np.minimum(t, n_t - 1e-9)
        i = tc.astype(np.int64)
        c0 = self.cum[kidx, i] + self.bw[kidx, i] * (tc - i)
        target = c0 + size
        end_cap = self.cum[kidx, n_t]
        j = np.searchsorted(self.flat, target + kidx * self.off, side="right") - 1 - kidx * (n_t + 1)
        j = np.clip(j, 0, n_t - 1)
        inside = target < end_cap
        t_in = j + (target - self.cum[kidx, j]) / self.bw[kidx, j]
        t_out = n_t + (target - end_cap) / self.bw[kidx, n_t - 1]            # beyond the stored future
        t_end = np.where(inside, t_in, t_out)
        beyond = t >= n_t                                                   # started past the future
        t_end = np.where(beyond, t + size / self.bw[kidx, n_t - 1], t_end)
        return np.asarray(np.maximum(t_end, t) - t0)


class LookaheadPolicy:
    """Expected-QoE planner over learned channel futures, optionally improving a learned base policy."""

    def __init__(self, bank: WorldBank, ladder: LadderConfig, cfg: LookaheadConfig | None = None,
                 name: str = "lookahead_ml", base_net: Any = None) -> None:
        self._bank = bank
        self._lad = ladder
        self._cfg = cfg or LookaheadConfig()
        self._name = name
        # one base network, or a list of them: each joins the continuation family
        self._nets: list[Any] = ([] if base_net is None else
                                 list(base_net) if isinstance(base_net, (list, tuple)) else [base_net])
        self._net = self._nets[0] if self._nets else None
        self._q = np.asarray(ladder.bitrates_kbps, dtype=np.float64) / 1000.0
        seg = ladder.segment_duration_s
        self._nominal = np.asarray(ladder.bitrates_kbps, dtype=np.float64) * seg
        if ladder.real_sizes:
            self._sizes = np.asarray([list(r) for r in ladder.real_sizes], dtype=np.float64)
        else:
            self._sizes = self._nominal[:, None].copy()
        self.reset()

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """Clear per-session state."""
        self._seg_index = 0
        self._rtts: list[float] = []
        self._rungs: list[int] = []

    def _size(self, rung: NDArray[Any], seg_index: int) -> NDArray[Any]:
        return np.asarray(self._sizes[:, seg_index % self._sizes.shape[1]][rung])

    def decide(self, state: State) -> int:
        """Choose the rung for this segment."""
        self._rtts.append(state.rtt_ms)
        hist = [x for x in state.throughput_history_kbps if x > 0]
        seg_index = self._seg_index
        self._seg_index += 1
        if not hist:
            rung = 0
        else:
            feats, lvl = causal_features(hist, self._rtts, self._bank.use_rtt)
            idx = self._bank.neighbours(feats, self._cfg.k)
            rtt_f = self._bank.rfut[idx].astype(np.float64) if self._bank.rfut is not None else None
            ch = _Channel(self._bank.fut[idx].astype(np.float64) * lvl, rtt_f, state.rtt_ms)
            rung = self.plan(ch, state, hist, seg_index)
        self._rungs.append(rung)
        return rung

    def plan(self, ch: _Channel, state: State, hist: list[float], seg_index: int) -> int:
        """Pick the first rung by expected rollout value on the channel futures ``ch``."""
        cfg, n_r = self._cfg, self._lad.n_rungs
        kf = ch.bw.shape[0]
        if cfg.mode == "openloop":
            seqs = self._sequences()
            vals = self._rollout(ch, state, hist, seg_index, conts=[], seqs=seqs)
            return int(seqs[int(np.argmax(vals.reshape(len(seqs), kf).mean(axis=1))), 0])
        conts: list[float | str] = [] if (cfg.net_only and self._net is not None) else (
            [cfg.alpha] if cfg.mode == "rule" else list(cfg.alphas))
        conts.extend(f"net{i}" for i in range(len(self._nets)))
        vals = self._rollout(ch, state, hist, seg_index, conts=conts)
        per = vals.reshape(n_r, len(conts), kf).mean(axis=2)             # (first rung, continuation)
        best = per.max(axis=1)
        choice = int(np.argmax(best))
        if cfg.margin > 0 and self._net is not None:
            # defer to the base network unless the planner expects a clear gain over its choice:
            # the channel model's sampling noise should not overrule a policy that is already good
            own = self._base_choice(state, hist, seg_index)
            if best[choice] - best[own] < cfg.margin:
                return own
        return choice

    def _base_choice(self, state: State, hist: list[float], seg_index: int) -> int:
        """The first base network's greedy rung at the real state (its own Pensieve observation)."""
        from abr.policy.pensieve import K_HIST
        tps = list(hist[-K_HIST:])
        rg = self._rungs[-len(tps):] if self._rungs else []
        dls = [self._nominal[r] / max(x, 1e-6) for r, x in zip(rg, tps[-len(rg):], strict=True)] if rg else []
        tps = tps[-len(dls):] if dls else []
        tp_h = np.asarray([[0.0] * (K_HIST - len(tps)) + tps])
        dl_h = np.asarray([[0.0] * (K_HIST - len(dls)) + dls])
        prev = self._rtts[-2] if len(self._rtts) >= 2 else state.rtt_ms
        return int(self._net_rungs(self._net, tp_h, dl_h, np.asarray([state.buffer_s]), seg_index,
                                   np.asarray([state.last_rung]), np.asarray([state.rtt_ms]),
                                   np.asarray([prev]))[0])

    def _sequences(self) -> NDArray[Any]:
        key = (self._cfg.horizon, self._cfg.max_step)
        if getattr(self, "_seq_key", None) != key:
            seqs = [[r] for r in range(self._lad.n_rungs)]
            for _ in range(self._cfg.horizon - 1):
                seqs = [s + [r] for s in seqs for r in range(self._lad.n_rungs)
                        if abs(r - s[-1]) <= self._cfg.max_step]
            self._seq_cache = np.asarray(seqs, dtype=np.int64)
            self._seq_key = key
        return self._seq_cache

    def _net_rungs(self, net: Any, tp_h: NDArray[Any], dl_h: NDArray[Any], buf: NDArray[Any], chunk: int,
                   last_rung: NDArray[Any], rtt_now: NDArray[Any], rtt_prev: NDArray[Any]) -> NDArray[Any]:
        """Greedy rungs of the base network for a batch of rollout lanes (Pensieve input layout)."""
        import torch

        from abr.policy import pensieve as pz
        n = tp_h.shape[0]
        sizes = np.tile(self._nominal / pz._SIZE_SCALE, (n, 1))
        sc = [buf / pz._BUF_SCALE, np.full(n, max(0.0, 1.0 - chunk / pz._NOMINAL_CHUNKS)),
              self._q[last_rung] * 1000.0 / pz._TP_SCALE]
        if getattr(net, "n_extra", 0) == 2:
            sc += [(rtt_now - 60.0) / 60.0, (rtt_prev - 60.0) / 60.0]
        with torch.no_grad():
            logits, _ = net(torch.as_tensor(tp_h / pz._TP_SCALE, dtype=torch.float32),
                                  torch.as_tensor(dl_h / pz._DL_SCALE, dtype=torch.float32),
                                  torch.as_tensor(sizes, dtype=torch.float32),
                                  torch.as_tensor(np.stack(sc, axis=1), dtype=torch.float32))
        return np.asarray(logits.argmax(dim=1).numpy())

    def _rollout(self, ch: _Channel, state: State, hist: list[float], seg_index: int,
                 conts: list[float | str], seqs: NDArray[Any] | None = None) -> NDArray[Any]:
        """Per-lane rollout value. Lanes: (first rung, continuation, future) or (sequence, future)."""
        cfg, lad = self._cfg, self._lad
        n_r, kf = lad.n_rungs, ch.bw.shape[0]
        n_c = max(1, len(conts))
        if seqs is not None:
            lanes = len(seqs) * kf
        else:
            lanes = n_r * n_c * kf
            first = np.repeat(np.arange(n_r), n_c * kf)
            cont = np.tile(np.repeat(np.arange(n_c), kf), n_r)
            alpha = np.asarray([1.0 if isinstance(c, str) else c for c in conts], dtype=np.float64)[cont]
            net_of = np.asarray([int(c[3:]) if isinstance(c, str) else -1 for c in conts])[cont]
        kidx = np.tile(np.arange(kf), lanes // kf)
        t = np.zeros(lanes)
        buf = np.full(lanes, float(state.buffer_s))
        playing = np.full(lanes, bool(state.playing))
        last_rung = np.full(lanes, int(state.last_rung))
        recent = np.tile(np.asarray(hist[-4:], dtype=np.float64), (lanes, 1))
        if self._net is not None and seqs is None:
            from abr.policy.pensieve import K_HIST
            tps = list(hist[-K_HIST:])
            rg = self._rungs[-len(tps):] if self._rungs else []
            dls = [self._nominal[r] / max(x, 1e-6) for r, x in zip(rg, tps[-len(rg):], strict=True)] if rg else []
            tps = tps[-len(dls):] if dls else []
            tp_h = np.tile(np.asarray([0.0] * (K_HIST - len(tps)) + tps), (lanes, 1))
            dl_h = np.tile(np.asarray([0.0] * (K_HIST - len(dls)) + dls), (lanes, 1))
            rtt_prev = np.full(lanes, float(state.rtt_ms))
        rtt_ms = np.full(lanes, float(state.rtt_ms))
        total = np.zeros(lanes)
        disc = 1.0
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        top = self._q * 1000.0
        for h in range(cfg.horizon):
            if REAL_TIME_PLAYBACK:
                wait = np.where(playing, np.maximum(0.0, buf + seg - cap), 0.0)
                t = t + wait
                buf = buf - wait
            if h > 0:
                rtt_now = ch.rtt_at(kidx, t)
            else:
                rtt_now = rtt_ms
            if seqs is not None:
                rung = np.repeat(seqs[:, h], kf)
            elif h == 0:
                rung = first
            else:
                est = recent.shape[1] / np.sum(1.0 / np.maximum(recent, 1.0), axis=1)
                rung = np.clip(np.searchsorted(top, alpha * est, side="right") - 1, 0, n_r - 1)
                # buffer guard: the download must fit in what the buffer holds above the floor
                sizes = self._size(np.arange(n_r), seg_index + h)
                room = np.maximum(buf - cfg.buf_floor_s, 0.0) + seg * 0.5
                fits = sizes[None, :] / np.maximum(est, 1.0)[:, None] <= room[:, None]
                fits[:, 0] = True
                best_fit = n_r - 1 - np.argmax(fits[:, ::-1], axis=1)
                rung = np.where(playing, np.minimum(rung, best_fit), rung)
                for i, net in enumerate(self._nets):
                    sel = np.nonzero(net_of == i)[0]
                    if len(sel):
                        rung[sel] = self._net_rungs(net, tp_h[sel], dl_h[sel], buf[sel], seg_index + h,
                                                    last_rung[sel], rtt_now[sel], rtt_prev[sel])
            size = self._size(rung, seg_index + h)
            dl = ch.download(kidx, t, size, rtt_now / 1000.0)
            t = t + dl
            q = self._q[rung]
            reb = np.where(playing, np.maximum(0.0, dl - buf), dl)   # the startup wait is priced as a stall
            buf = np.where(playing, np.minimum(cap, np.maximum(0.0, buf - dl) + seg), np.minimum(cap, buf + seg))
            playing = playing | (buf >= lad.startup_buffer_s)
            smooth = np.abs(q - self._q[last_rung]) if seg_index + h > 0 else 0.0
            total += disc * (q - cfg.mu * reb - smooth)
            disc *= cfg.gamma
            tp = size / np.maximum(dl, 1e-6)
            recent = np.concatenate([recent[:, 1:], tp[:, None]], axis=1)
            if self._net is not None and seqs is None:
                tp_h = np.concatenate([tp_h[:, 1:], tp[:, None]], axis=1)
                dl_h = np.concatenate([dl_h[:, 1:], (self._nominal[rung] / np.maximum(tp, 1e-6))[:, None]], axis=1)
                rtt_prev = rtt_now
            last_rung = rung
        return total + disc * cfg.terminal_w * buf
