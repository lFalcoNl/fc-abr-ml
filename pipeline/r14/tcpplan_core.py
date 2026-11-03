"""R14 fix candidate "TCP-aware planner" (fix_tcpinfo_planner.md): the ML planner's transmission-time predictor reads
TCP_INFO, with ONE feature definition for both environments.

    browser   : the five fields Fugu reads (cwnd, in_flight, min_rtt, rtt, delivery_rate) from the segment server's
                socket (realplayer13 ``RealTCP`` -> ``tcpinfo.fugu5``)
    simulator : the same five numbers estimated from the trace (``abr.policy.fugu13.SimTCP``)
    both      : ``tcp_feat5`` below turns a ``(rate pkts/s, cwnd, in_flight, min_rtt s, rtt s)`` tuple into the model
                input; the planner never sees which source produced the tuple.

What is REAL here (runs now, used by exp_tcpinfo_planner.py --dry):
  * ``tcp_feat5`` / ``tcp_block``                the shared feature definition
  * ``upgrade``                                  RC-ABR 10 -> ``RCABR14T`` in place (the rcabr13.upgrade pattern), its
                                                 TTP replaced by a TCP-aware one; with zero TCP weights its decisions
                                                 equal r11c's (parity test, exp ``parity``)
  * ``zero_init_from_ttp8``                      the TCP-aware TTP initialised from ttp8_parity_s5..9 (zero rows)
  * ``DegradeCfg`` / ``DegradedTCP``             the simulator estimate made as noisy as a real TCP read (stress test and
                                                 training augmentation)
  * ``gen_examples`` / ``finetune``              rollouts with SimTCP features (ttp8_train.py's recipe) and the
                                                 fine-tuning of each step network
  * ``compare_sim_to_real`` / ``fit_degrade``    the validator of the simulator estimate against real TCP_INFO rows
                                                 (its self-test uses synthetic rows; the real rows need the pilot)
STUB / not done: training at the scale of the full recipe; Puffer rows in the training mix; the realplayer14 hook that
binds ``RealTCP`` to ``RCABR14T`` (described in the .md; realplayer13 is locked and must be copied, not edited).
"""
from __future__ import annotations

import json
import math
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.policy.base import State
from abr.policy.rcabr10 import RCABR10
from abr.policy.ttp_mpc import H_MAX, N_BINS, BIN_TIMES, TTPNet, bin_of, history_features, load_ttp, with_size  # noqa: F401

PKT = 1500.0
N_PAST_TCP = 2                       # TCP tuples of the two chunks before the one being chosen, besides its own
N_BLK = 5 * (1 + N_PAST_TCP)         # 15 extra inputs
SD_FLOOR = np.array([0.5, 0.5, 0.25, 0.05, 0.05])   # per feature: a field constant in the simulator (in_flight is
                                                    # always 0 there) must not blow up when a real read is not
N_HIST = 27                          # history_features length (N_FEAT - 1 of ttp_mpc)
TCP5 = tuple[float, float, float, float, float]    # delivery_rate pkts/s, cwnd, in_flight, min_rtt s, rtt s


# ----------------------------------------------------------------------------------------------- features
def tcp_feat5(t: TCP5) -> list[float]:
    """The shared definition: log delivery rate (Mb/s, floored at 0.05), log cwnd, in_flight / cwnd (<= 2),
    min_rtt and rtt in units of 100 ms."""
    rate, cwnd, infl, mrtt, rtt = (float(x) for x in t)
    return [math.log(max(rate * PKT * 8.0 / 1e6, 0.05)), math.log(max(cwnd, 1.0)), min(infl / max(cwnd, 1.0), 2.0),
            mrtt * 10.0, rtt * 10.0]


def fugu5_of(t: dict[str, float]) -> TCP5:
    """The server's reading (realplayer13/tcpinfo.read dict) as the tuple above: ``tcpinfo.fugu5``'s definition."""
    return (t["delivery_rate_Bps"] / PKT, t["cwnd"], t["in_flight"], t["min_rtt_us"] / 1e6, t["rtt_us"] / 1e6)


def tcp_block(now: TCP5, past: list[TCP5]) -> NDArray[np.float32]:
    """now + the N_PAST_TCP most recent past chunks' tuples (newest first; missing ones padded with the oldest
    available, or ``now``)."""
    seq = [now, *past[::-1]][: 1 + N_PAST_TCP]
    while len(seq) < 1 + N_PAST_TCP:
        seq.append(seq[-1])
    return np.asarray([x for t in seq for x in tcp_feat5(t)], dtype=np.float32)


def raw_block(now: TCP5, past: list[TCP5]) -> NDArray[np.float64]:
    """The same ordering as ``tcp_block`` but the raw tuples (training keeps raw so augmentation acts on them)."""
    seq = [now, *past[::-1]][: 1 + N_PAST_TCP]
    while len(seq) < 1 + N_PAST_TCP:
        seq.append(seq[-1])
    return np.asarray([x for t in seq for x in t], dtype=np.float64)


def feat_of_raw(raw: NDArray[Any]) -> NDArray[np.float32]:
    """Vectorised ``tcp_block`` on (n, 15) raw rows."""
    r = np.asarray(raw, dtype=np.float64).reshape(len(raw), 1 + N_PAST_TCP, 5)
    rate, cwnd, infl, mrtt, rtt = (r[..., i] for i in range(5))
    f = np.stack([np.log(np.maximum(rate * PKT * 8.0 / 1e6, 0.05)), np.log(np.maximum(cwnd, 1.0)),
                  np.minimum(infl / np.maximum(cwnd, 1.0), 2.0), mrtt * 10.0, rtt * 10.0], axis=-1)
    return f.reshape(len(raw), -1).astype(np.float32)


# ----------------------------------------------------------------------------------------------- degradation
@dataclass(frozen=True)
class DegradeCfg:
    """How far a real TCP read differs from the simulator's estimate. DEFAULTS ARE PLACEHOLDERS: ``fit_degrade``
    replaces them with values fitted on the development pilot's real TCP_INFO (rows: real vs estimate)."""

    rate_bias: float = 0.0           # log multiplier on delivery_rate (0: unbiased)
    rate_sigma: float = 0.35         # lognormal sigma of delivery_rate
    rate_prev_mix: float = 0.3       # weight of the previous chunk's rate (log domain): TCP's estimate lags the link
    cwnd_sigma: float = 0.6          # lognormal sigma of cwnd (SimTCP's is a deterministic 4.5 x BDP; real is not)
    rtt_sigma: float = 0.10          # lognormal sigma of rtt (kept >= min_rtt)
    rtt_bias: float = 0.39           # log multiplier on rtt: real median rtt/min_rtt is 1.495 (tcp_stats.json), SimTCP's
                                     # is ~1.01 on the dry rollouts (rtt is the trace RTT; no self-induced queue)
    p_inflight_zero: float = 0.972   # Puffer TRAIN: in_flight is 0 at send time in 97.2% of chunks (tcp_stats.json)
    source: str = "placeholder"      # "placeholder" or the path of the pilot fit


def degrade_arrays(raw: NDArray[Any], cfg: DegradeCfg, rng: np.random.Generator) -> NDArray[np.float64]:
    """Degrade (n, 15) raw rows (chunks ordered now, prev, prev2). The rate of chunk c mixes with that of chunk c+1
    (the older one) in the log domain."""
    r = np.array(raw, dtype=np.float64).reshape(len(raw), 1 + N_PAST_TCP, 5)
    n, c = r.shape[0], r.shape[1]
    logr = np.log(np.maximum(r[..., 0], 1e-3))
    older = np.concatenate([logr[:, 1:], logr[:, -1:]], axis=1)
    mix = (1 - cfg.rate_prev_mix) * logr + cfg.rate_prev_mix * older
    r[..., 0] = np.exp(mix + cfg.rate_bias + cfg.rate_sigma * rng.standard_normal((n, c)))
    r[..., 1] = np.maximum(10.0, r[..., 1] * np.exp(cfg.cwnd_sigma * rng.standard_normal((n, c))))
    nz = rng.random((n, c)) >= cfg.p_inflight_zero
    r[..., 2] = np.where(nz, rng.random((n, c)) * r[..., 1], 0.0)
    r[..., 4] = np.maximum(r[..., 3], r[..., 4] * np.exp(cfg.rtt_bias + cfg.rtt_sigma * rng.standard_normal((n, c))))
    return r.reshape(n, -1)


class DegradedTCP:
    """A ``TCPSource`` wrapper: ``src``'s tuples made noisier per ``cfg``; deterministic in (seed, k)."""

    def __init__(self, src: Any, cfg: DegradeCfg, seed: int) -> None:
        self.src, self.cfg, self.seed = src, cfg, int(seed)
        self._cache: dict[int, TCP5] = {}

    def observe(self, state: State) -> None:
        self.src.observe(state)

    def at_send(self, k: int) -> TCP5:
        if k in self._cache:
            return self._cache[k]
        cur = self.src.at_send(k)
        prev = self.src.at_send(k - 1) if k > 0 else cur
        raw = np.array([[*cur, *prev, *prev]], dtype=np.float64)
        d = degrade_arrays(raw, self.cfg, np.random.default_rng([self.seed, k]))[0, :5]
        out = (float(d[0]), float(d[1]), float(d[2]), float(d[3]), float(d[4]))
        self._cache[k] = out
        return out


# ----------------------------------------------------------------------------------------------- the planner
def upgrade(pol: Any, nets: list[TTPNet]) -> Any:
    """Turn a built RC-ABR 10 (r11c seed) into the TCP-aware planner in place; ``pol.fetch_rule`` (the learned
    trigger, which holds a reference to ``pol``) stays valid. ``pol.bind(source)`` must be called per session."""
    pol.__class__ = RCABR14T
    pol._ttp = nets
    pol._tcp = None
    pol._k = 0
    pol._blk = np.zeros(N_BLK, dtype=np.float32)
    pol._name = "rcabr14t"
    return pol


def needs_tcp(pol: Any) -> Any:
    """The TCP-aware planner inside ``pol``, or None (the analogue of specs13.needs_tcp for Fugu)."""
    inner = getattr(pol, "inner", pol)
    return inner if isinstance(inner, RCABR14T) else None


class RCABR14T(RCABR10):
    """RC-ABR 10 whose transmission-time predictor reads the chunk's TCP_INFO (tcp_block) next to its history."""

    def bind(self, tcp: Any) -> None:
        self._tcp = tcp

    def reset(self) -> None:
        super().reset()
        self._k = 0

    def decide(self, state: State) -> int:
        assert self._tcp is not None, "RCABR14T needs a TCP_INFO source (bind)"
        self._k += 1                                     # index of the segment being chosen (segment 0 is not decided)
        k = self._k
        self._tcp.observe(state)
        past = [self._tcp.at_send(j) for j in range(max(0, k - N_PAST_TCP), k)]
        self._blk = tcp_block(self._tcp.at_send(k), past)
        return super().decide(state)

    def _plan(self, step_rates: NDArray[Any], state: State, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        """RCABR9._plan with the TTP input [history, tcp_block, size]; nothing else differs."""
        from abr.config import REAL_TIME_PLAYBACK
        lad, cfg = self._lad, self.cfg
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        mu = cfg.stall_weight_after if self._cautious else cfg.stall_weight
        grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
        nb, nr = len(grid), lad.n_rungs
        start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid
        rtt = state.rtt_ms / 1000.0
        hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                              min(rtts) if rtts else state.rtt_ms)
        hf = np.concatenate([hf, self._blk])
        switch = cfg.switch_weight * np.abs(self._q[None, :] - self._q[:, None])
        b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
        value = np.zeros((nb, nr))
        for h in range(cfg.horizon - 1, -1, -1):
            size = sizes[min(h, len(sizes) - 1)]
            net = self._ttp[min(h, len(self._ttp) - 1)]
            p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))
            expected = np.empty((nb, nr))
            for r in range(nr):
                times = np.concatenate([rtt + size[r] / step_rates[:, h], self._times])
                probs = np.concatenate([(1.0 - cfg.ttp_mix) * self._w, cfg.ttp_mix * p_ttp[r]])
                stall = np.maximum(0.0, times[None, :] - start[:, None])
                nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - times[None, :]) + seg)
                ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                expected[:, r] = ((self._q[r] - mu * stall + value[ni, r]) * probs[None, :]).sum(axis=1)
            q_val = expected[:, None, :] - switch[None, :, :]
            value = q_val.max(axis=2)
            if h == 0:
                return np.asarray(q_val[b0, state.last_rung])
        raise AssertionError("horizon >= 1")


# ----------------------------------------------------------------------------------------------- the network files
def zero_init_from_ttp8(src: str | Path) -> dict[str, Any]:
    """ttp8_parity_s*.npz -> the TCP-aware layout: the input is [27 history, 15 TCP, 1 size]; the 15 new first-layer
    rows are zero, so the predictions are the source's exactly until training moves them."""
    z = np.load(src)
    out: dict[str, Any] = {k: z[k] for k in z.files}
    n_steps, n_layers = int(z["n_steps"]), int(z["n_layers"])
    out["mu"] = np.concatenate([z["mu"][:N_HIST], np.zeros(N_BLK), z["mu"][N_HIST:]])
    out["sd"] = np.concatenate([z["sd"][:N_HIST], np.ones(N_BLK), z["sd"][N_HIST:]])
    for i in range(n_steps):
        w = z[f"w{i}_0"]
        out[f"w{i}_0"] = np.concatenate([w[:N_HIST], np.zeros((N_BLK, w.shape[1])), w[N_HIST:]], axis=0)
    out["n_extra"] = np.array(N_BLK)
    assert n_layers == 3
    return out


def save_npz(path: str | Path, d: dict[str, Any]) -> None:
    np.savez(path, **d)


# ----------------------------------------------------------------------------------------------- rollouts
class RecorderTCP:
    """ttp8_train.Recorder plus the TCP tuples (raw) of the chunk about to be chosen and its two predecessors."""

    def __init__(self, inner: Any, n_rungs: int, rng: np.random.Generator, tcp: Any) -> None:
        self.inner, self.n_rungs, self.rng, self.tcp, self.name = inner, n_rungs, rng, tcp, "rec"

    def reset(self) -> None:
        if self.inner is not None:
            self.inner.reset()
        self.min_rtt, self.feats, self.req, self.raw, self.d = float("inf"), {}, {}, {}, 1

    def decide(self, state: Any) -> int:
        self.min_rtt = min(self.min_rtt, state.rtt_ms)
        self.feats[self.d] = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit),
                                              state.rtt_ms, self.min_rtt)
        self.tcp.observe(state)
        past = [self.tcp.at_send(j) for j in range(max(0, self.d - N_PAST_TCP), self.d)]
        self.raw[self.d] = raw_block(self.tcp.at_send(self.d), past)
        r = int(self.rng.integers(0, self.n_rungs)) if self.inner is None else int(self.inner.decide(state))
        self.req[self.d] = r
        self.d += 1
        return r


def _gen_chunk(job: tuple[str, list[int]]) -> dict[str, NDArray[Any]]:
    """Examples of the windows ``pos`` of ``split``: ttp8_train._gen's recipe (MPC h5, BBA-0, uniform random rung,
    physics v4 with rule A1) with SimTCP bound to every behaviour."""
    import torch
    torch.set_num_threads(1)
    import puffer6
    from common import mpc_policy
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.simulator import simulate
    from abr.policy.fugu13 import SimTCP
    from abr.policy.realworld import BBA0Policy
    import specs13
    split, pos = job
    lad, sc, tcps = Config().ladder, sim_config(True), specs13.tcp_stats()
    xs, raws, ys, steps = [], [], [], []
    for p, w in zip(pos, puffer6.load(split, pos), strict=True):
        for b, inner in enumerate((mpc_policy(lad, 5), BBA0Policy(lad), None)):
            src = SimTCP(w, lad, tcps["cwnd_over_bdp"], tcps["inflight_over_cwnd"])
            rec = RecorderTCP(inner, lad.n_rungs, np.random.default_rng(1000 * p + b), src)
            s = simulate(rec, w, lad, sc)
            n = len(s.rungs)
            for d, f in rec.feats.items():
                for i in range(1, H_MAX + 1):
                    j = d + i - 1
                    if j >= n:
                        break
                    row = lad.real_sizes[rec.req[j]]
                    xs.append(with_size(f, float(row[j % len(row)])))
                    raws.append(rec.raw[d])
                    ys.append(bin_of(s.download_s[j]))
                    steps.append(i)
    if not xs:
        return {"x": np.zeros((0, N_HIST + 1), np.float32), "raw": np.zeros((0, N_BLK)), "y": np.zeros(0, np.int64),
                "step": np.zeros(0, np.int8)}
    return {"x": np.asarray(xs, np.float32), "raw": np.asarray(raws, np.float64), "y": np.asarray(ys, np.int64),
            "step": np.asarray(steps, np.int8)}


def gen_examples(split: str, pos: list[int], workers: int) -> dict[str, NDArray[Any]]:
    from concurrent.futures import ProcessPoolExecutor
    parts = [pos[i::max(1, workers * 4)] for i in range(max(1, workers * 4))]
    parts = [p for p in parts if p]
    if workers <= 1:
        res = [_gen_chunk((split, p)) for p in parts]
    else:
        with ProcessPoolExecutor(workers) as ex:
            res = list(ex.map(_gen_chunk, [(split, p) for p in parts]))
    return {k: np.concatenate([r[k] for r in res]) for k in res[0]}


# ----------------------------------------------------------------------------------------------- training
def _forward_np(ws: list[NDArray[Any]], bs: list[NDArray[Any]], x: NDArray[Any]) -> NDArray[Any]:
    h = x
    for i, (w, b) in enumerate(zip(ws, bs, strict=True)):
        h = h @ w + b
        if i < len(ws) - 1:
            h = np.maximum(h, 0.0)
    return h


def val_ce(d: dict[str, Any], step: int, x: NDArray[Any], y: NDArray[Any]) -> float:
    """Mean cross-entropy (nats) of step ``step``'s network in layout ``d`` on inputs ``x`` (already standardised
    with d's mu/sd inside)."""
    xs = (x - d["mu"]) / d["sd"]
    ws = [d[f"w{step}_{k}"] for k in range(int(d["n_layers"]))]
    bs = [d[f"b{step}_{k}"] for k in range(int(d["n_layers"]))]
    lg = _forward_np(ws, bs, xs.astype(np.float64))
    lg = lg - lg.max(axis=1, keepdims=True)
    lse = np.log(np.exp(lg).sum(axis=1))
    return float(np.mean(lse - lg[np.arange(len(y)), y]))


def probs_np(d: dict[str, Any], step: int, x: NDArray[Any]) -> NDArray[Any]:
    xs = (x - d["mu"]) / d["sd"]
    ws = [d[f"w{step}_{k}"] for k in range(int(d["n_layers"]))]
    bs = [d[f"b{step}_{k}"] for k in range(int(d["n_layers"]))]
    lg = _forward_np(ws, bs, xs.astype(np.float64))
    lg = lg - lg.max(axis=1, keepdims=True)
    e = np.exp(lg)
    return e / e.sum(axis=1, keepdims=True)


def tv(p: NDArray[Any], q: NDArray[Any]) -> float:
    """Mean total-variation distance between two sets of bin distributions."""
    return float(0.5 * np.abs(p - q).sum(axis=1).mean())


def inputs(ex: dict[str, NDArray[Any]], idx: NDArray[Any], raw: NDArray[Any] | None = None) -> NDArray[np.float32]:
    """[history 27, tcp block 15, size 1] of the examples ``idx`` (raw TCP rows may be replaced by degraded ones)."""
    x = ex["x"][idx]
    blk = feat_of_raw(ex["raw"][idx] if raw is None else raw)
    return np.concatenate([x[:, :N_HIST], blk, x[:, N_HIST:]], axis=1)


def finetune(d0: dict[str, Any], tr: dict[str, NDArray[Any]], va: dict[str, NDArray[Any]], cfg: DegradeCfg | None,
             epochs: int, seed: int, lr: float = 3e-4, log: Any = print) -> tuple[dict[str, Any], dict[str, Any]]:
    """Fine-tune every step network of ``d0`` (the zero-init layout) on SimTCP rollouts. ``cfg`` not None: the TCP
    block is degraded afresh every epoch (augmentation). The TCP block's mu/sd are set from the training rows first
    (the zero weights make that a no-op). Returns (new layout, report with validation CE before/after, clean and
    degraded)."""
    import torch
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    d = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in d0.items()}
    allx = inputs(tr, np.arange(len(tr["y"])))
    d["mu"][N_HIST:N_HIST + N_BLK] = allx[:, N_HIST:N_HIST + N_BLK].mean(axis=0)
    d["sd"][N_HIST:N_HIST + N_BLK] = np.maximum(allx[:, N_HIST:N_HIST + N_BLK].std(axis=0), np.tile(SD_FLOOR, 1 + N_PAST_TCP))
    ref = d0                                              # the zero-init layout is the baseline
    rep: dict[str, Any] = {"steps": {}}
    vdeg = degrade_arrays(va["raw"], cfg or DegradeCfg(), np.random.default_rng(seed + 7))
    for step in range(int(d["n_steps"])):
        itr, iva = np.flatnonzero(tr["step"] == step + 1), np.flatnonzero(va["step"] == step + 1)
        if len(itr) < 32 or len(iva) < 8:
            rep["steps"][step] = {"skipped": f"{len(itr)} train / {len(iva)} val examples"}
            continue
        xv_clean, xv_deg = inputs(va, iva), inputs(va, iva, vdeg[iva])
        yv = va["y"][iva]
        base = {"zero_init_clean": val_ce(_with_moments(ref, d), step, xv_clean, yv)}
        net = [torch.nn.Linear(d[f"w{step}_{k}"].shape[0], d[f"w{step}_{k}"].shape[1]) for k in range(3)]
        for k, lin in enumerate(net):
            lin.weight.data = torch.tensor(d[f"w{step}_{k}"].T, dtype=torch.float32)
            lin.bias.data = torch.tensor(d[f"b{step}_{k}"], dtype=torch.float32)
        model = torch.nn.Sequential(net[0], torch.nn.ReLU(), net[1], torch.nn.ReLU(), net[2])
        opt = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=1e-4)
        mu, sd = torch.tensor(d["mu"], dtype=torch.float32), torch.tensor(d["sd"], dtype=torch.float32)
        best, best_state, bad = float("inf"), None, 0
        for ep in range(epochs):
            raw = degrade_arrays(tr["raw"][itr], cfg, rng) if cfg is not None else None
            x = torch.tensor(inputs(tr, itr, raw))
            y = torch.tensor(tr["y"][itr])
            perm = torch.randperm(len(itr))
            model.train()
            for s in range(0, len(itr), 512):
                b = perm[s:s + 512]
                loss = torch.nn.functional.cross_entropy(model((x[b] - mu) / sd), y[b])
                opt.zero_grad()
                loss.backward()
                opt.step()
            model.eval()
            with torch.no_grad():
                xv = torch.tensor(xv_deg if cfg is not None else xv_clean)
                v = float(torch.nn.functional.cross_entropy(model((xv - mu) / sd), torch.tensor(yv)))
            if v < best - 1e-5:
                best, bad = v, 0
                best_state = [(m.weight.data.clone(), m.bias.data.clone()) for m in net]
            else:
                bad += 1
                if bad >= 3:
                    break
        if best_state is not None:
            for lin, (w, b) in zip(net, best_state, strict=True):
                lin.weight.data, lin.bias.data = w, b
        for k, lin in enumerate(net):
            d[f"w{step}_{k}"] = lin.weight.data.numpy().T.astype(np.float64)
            d[f"b{step}_{k}"] = lin.bias.data.numpy().astype(np.float64)
        rep["steps"][step] = {**base, "tuned_clean": val_ce(d, step, xv_clean, yv),
                              "tuned_degraded": val_ce(d, step, xv_deg, yv),
                              "zero_init_degraded": val_ce(_with_moments(ref, d), step, xv_deg, yv),
                              "n_train": int(len(itr)), "n_val": int(len(iva)), "epochs": ep + 1,
                              "tv_zero_vs_tuned_clean": tv(probs_np(_with_moments(ref, d), step, xv_clean),
                                                           probs_np(d, step, xv_clean)),
                              "tv_tuned_clean_vs_degraded_input": tv(probs_np(d, step, xv_clean),
                                                                      probs_np(d, step, xv_deg))}
        log(f"    step {step + 1}: val CE zero-init {base['zero_init_clean']:.4f} -> tuned (clean inputs) "
            f"{rep['steps'][step]['tuned_clean']:.4f}, (degraded inputs) {rep['steps'][step]['tuned_degraded']:.4f}; "
            f"TV(zero-init, tuned) {rep['steps'][step]['tv_zero_vs_tuned_clean']:.3f}, "
            f"TV(clean, degraded input) {rep['steps'][step]['tv_tuned_clean_vs_degraded_input']:.3f}")
    return d, rep


def _with_moments(zero: dict[str, Any], tuned: dict[str, Any]) -> dict[str, Any]:
    """The zero-init weights with the tuned layout's mu/sd (a no-op for the zero rows)."""
    o = dict(zero)
    o["mu"], o["sd"] = tuned["mu"], tuned["sd"]
    return o


# ----------------------------------------------------------------------------------------------- validation vs real
FIELDS = ("rate", "cwnd", "in_flight", "min_rtt", "rtt")


def sim_at_real_times(trace: Any, ladder: Any, tcps: dict[str, float], send: list[float], t_dec: list[float]
                      ) -> list[TCP5]:
    """SimTCP's estimate for each segment k evaluated at the REAL session's request and decision times (so the
    comparison with the server's reading is at the same instants)."""
    from abr.policy.fugu13 import SimTCP
    s = SimTCP(trace, ladder, tcps["cwnd_over_bdp"], tcps["inflight_over_cwnd"])
    s.send, s.t_dec = list(send), list(t_dec)
    return [s.at_send(k) for k in range(len(send))]


def compare_sim_to_real(real: list[TCP5], sim: list[TCP5]) -> dict[str, Any]:
    """Field-wise log ratios real/sim (rate, cwnd, rtt, min_rtt), in_flight zero shares, rank correlation of the
    rates, and the lag regression log real_k = a log sim_k + (1 - a) log sim_{k-1} + c."""
    r, s = np.asarray(real, dtype=np.float64), np.asarray(sim, dtype=np.float64)
    out: dict[str, Any] = {"n": int(len(r))}
    for j, f in enumerate(FIELDS):
        if f == "in_flight":
            out[f] = {"real_zero_share": float(np.mean(r[:, j] <= 0)), "sim_zero_share": float(np.mean(s[:, j] <= 0))}
            continue
        lr = np.log(np.maximum(r[:, j], 1e-6) / np.maximum(s[:, j], 1e-6))
        mad = float(np.median(np.abs(lr - np.median(lr))) * 1.4826)
        out[f] = {"median_log_ratio": float(np.median(lr)), "robust_sigma": mad, "p10": float(np.quantile(lr, 0.1)),
                  "p90": float(np.quantile(lr, 0.9)), "median_ratio": float(math.exp(np.median(lr)))}
    a, b = np.argsort(np.argsort(r[:, 0])), np.argsort(np.argsort(s[:, 0]))
    out["rate_rank_corr"] = float(np.corrcoef(a, b)[0, 1]) if len(r) > 2 else float("nan")
    if len(r) > 4:                                       # lag: log real_k - log sim_{k-1} = a (log sim_k - log sim_{k-1}) + c
        lrr, ls = np.log(np.maximum(r[1:, 0], 1e-6)), np.log(np.maximum(s[:, 0], 1e-6))
        x, y = ls[1:] - ls[:-1], lrr - ls[:-1]
        A = np.stack([x, np.ones_like(x)], axis=1)
        coef = np.linalg.lstsq(A, y, rcond=None)[0]
        out["rate_weight_on_current"] = float(coef[0])
    return out


def fit_degrade(cmp: dict[str, Any], source: str) -> DegradeCfg:
    """DegradeCfg from ``compare_sim_to_real`` (the cwnd/rtt/rate sigmas are the robust sigmas of the log ratios; the
    previous-chunk weight is 1 - the lag regression's weight on the current estimate, clipped to [0, 0.8])."""
    w = cmp.get("rate_weight_on_current", 0.7)
    return DegradeCfg(rate_bias=cmp["rate"]["median_log_ratio"], rate_sigma=max(cmp["rate"]["robust_sigma"], 0.05),
                      rate_prev_mix=float(min(max(1.0 - w, 0.0), 0.8)),
                      cwnd_sigma=max(cmp["cwnd"]["robust_sigma"], 0.05), rtt_sigma=max(cmp["rtt"]["robust_sigma"], 0.02),
                      rtt_bias=cmp["rtt"]["median_log_ratio"],
                      p_inflight_zero=cmp["in_flight"]["real_zero_share"], source=source)


def validated(cmp: dict[str, Any]) -> dict[str, Any]:
    """The acceptance of the simulator estimate as a stand-in for real TCP_INFO (rules fixed here, before the pilot):
    rate and rtt medians within a factor 1.25, rate robust sigma <= 0.5 and rank correlation >= 0.6."""
    lim = math.log(1.25)
    chk = {"rate_median_within_1.25x": abs(cmp["rate"]["median_log_ratio"]) <= lim,
           "rtt_median_within_1.25x": abs(cmp["rtt"]["median_log_ratio"]) <= lim,
           "min_rtt_median_within_1.25x": abs(cmp["min_rtt"]["median_log_ratio"]) <= lim,
           "rate_sigma_le_0.5": cmp["rate"]["robust_sigma"] <= 0.5, "rate_rank_corr_ge_0.6": cmp["rate_rank_corr"] >= 0.6}
    return {"checks": chk, "all": all(chk.values())}


def real_examples(player_log: list[dict[str, Any]], server: list[dict[str, Any]], ladder: Any
                  ) -> dict[str, NDArray[Any]]:
    """Training/evaluation examples from ONE real browser session (realplayer13 logs): the history features from the
    player log (goodput = bytes / final_s, sizes, the last time-to-first-byte as RTT: an approximation of what
    ``MeasuredSession`` feeds; zero-init and tuned nets get the same inputs, so their comparison is unaffected), the
    server's TCP_INFO of segments d, d-1, d-2 and, per step i, the requested rung's size of segment d + i - 1 with the
    whole fetch time as label (ttp8_train's labelling)."""
    ps = {int(r["k"]): r for r in player_log}
    sv = {int(r["seg"]): r["tcp"] for r in server if r.get("tcp")}
    n = max(ps) + 1 if ps else 0
    xs, raws, ys, steps, ts = [], [], [], [], []
    tp_h: list[float] = []
    sz_h: list[float] = []
    min_rtt = float("inf")
    for d in range(1, n):
        prev = ps.get(d - 1)
        if prev is None or d not in sv:
            continue
        kbit = prev["bytes"] * 8 / 1000.0
        sz_h.append(kbit)
        tp_h.append(kbit / max(prev["final_s"], 1e-3))
        rtt_ms = prev["ttfb_s"] * 1000.0
        min_rtt = min(min_rtt, rtt_ms)
        f = history_features(tp_h, sz_h, rtt_ms, min_rtt)
        now = fugu5_of(sv[d])
        past = [fugu5_of(sv[j]) for j in range(max(0, d - N_PAST_TCP), d) if j in sv]
        raw = raw_block(now, past)
        for i in range(1, H_MAX + 1):
            j = d + i - 1
            if j not in ps:
                break
            row = ladder.real_sizes[int(ps[j]["decided"])]
            xs.append(with_size(f, float(row[j % len(row)])))
            raws.append(raw)
            ys.append(bin_of(float(ps[j]["fetch_s"])))
            ts.append(float(ps[j]["fetch_s"]))
            steps.append(i)
    if not xs:
        return {"x": np.zeros((0, N_HIST + 1), np.float32), "raw": np.zeros((0, N_BLK)), "y": np.zeros(0, np.int64),
                "step": np.zeros(0, np.int8), "t": np.zeros(0)}
    return {"x": np.asarray(xs, np.float32), "raw": np.asarray(raws, np.float64), "y": np.asarray(ys, np.int64),
            "step": np.asarray(steps, np.int8), "t": np.asarray(ts)}


def offline_report(ex: dict[str, NDArray[Any]], layouts: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Per network layout: cross-entropy of its step networks on ``ex`` (real or synthetic browser examples), and the
    ratio (expected transmission time under the predicted bins) / (actual fetch time) on the largest third of the
    sizes (the bias fairness-3 measured for Fugu's TTP: ratio < 1 means optimistic)."""
    out: dict[str, Any] = {}
    big = ex["x"][:, -1] >= np.quantile(ex["x"][:, -1], 2 / 3) if len(ex["y"]) else np.zeros(0, bool)
    for name, d in layouts.items():
        ces, ratios = [], []
        for step in range(int(d["n_steps"])):
            i = np.flatnonzero(ex["step"] == step + 1)
            if len(i) < 8:
                continue
            x = inputs(ex, i)
            ces.append(val_ce(d, step, x, ex["y"][i]))
            p = probs_np(d, step, x)
            et = p @ BIN_TIMES
            b = big[i]
            if b.sum() >= 8:
                ratios.append(float(np.mean(et[b]) / np.mean(ex["t"][i][b])))
        out[name] = {"ce_mean_over_steps": float(np.mean(ces)) if ces else float("nan"),
                     "pred_over_actual_time_top_third": float(np.mean(ratios)) if ratios else float("nan")}
    return out


def cfg_json(c: DegradeCfg) -> str:
    return json.dumps(asdict(c))
