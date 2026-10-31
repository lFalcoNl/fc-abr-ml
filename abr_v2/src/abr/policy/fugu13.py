"""R13: Fugu (Yan et al., NSDI 2020) as Puffer runs it, and Puffer's linear BBA (pipeline/R13_DESIGN.md section 2).

This is a port of Puffer's code (github.com/StanfordSNR/puffer, ``src/abr/puffer.cc``, ``puffer_ttp.cc``,
``linear_bba.cc``, ``src/scripts/ttp.py``), not an approximation of it:

* **TTP.** One network per horizon step (5), each 62 -> 64 -> 64 -> 21 with ReLU, softmax over 21 transmission-time
  bins of 0.5 s (bin 0 is [0, 0.25) s, bin k is [k - 0.5, k + 0.5) x 0.5 s, bin 20 is >= 9.75 s). Input (raw units as
  ttp.py): for each of the 8 past chunks (oldest first) delivery_rate / 1500, cwnd, in_flight, min_rtt (s), rtt (s),
  size / 1500, trans_time (s); then the TCP fields of the chunk about to be sent; then the candidate chunk's size /
  1500. Inputs are normalised with each step's training mean and standard deviation (``obs_mean``, ``obs_std``).
* **Stochastic MPC** (puffer.cc ``update_value`` / ``get_qvalue``): value iteration over the next 5 chunks on a 0.5 s
  buffer grid up to the 15 s cap, maximising the expected sum of SSIM (dB) - |SSIM change| - 20 x rebuffer (s).
  The last bin's probability is 1 - (the others' sum, after dropping those below 1e-5); a format whose
  probability of finishing within 10 s is below 0.5 is banned (``BAN_PROB_``); if all are, the smallest is kept with
  the last bin certain (``deal_all_ban``). The first chunk is scored without the switching term (``is_init_``).
* **Sizes and SSIM** are the next chunks' real ones: sizes from the state's ``sizes_ahead_kbit``, SSIM (dB) from the
  study's per-segment SSIM table (``pipeline/ssim13.py``).

One change follows this study's player, as for every MPC-type comparator (audit finding A1): the planning buffer is
the buffer at which the download will start, ``min(buffer, cap - segment)``, because the player idles with a full
buffer until one more segment fits.

TCP_INFO comes from a source object: ``SimTCP`` in the simulator, which has no TCP stack, estimates it from the trace
(design note section 2d); in the real player, ``realplayer13`` reads the server socket's TCP_INFO.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Protocol

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.base import State

PAST, FUTURE, DIM_IN, DIM_OUT = 8, 5, 62, 21
BIN_SIZE = 0.5
PKT = 1500.0
UNIT_BUF = 0.5
MAX_BUFFER_S = 15.0
REBUFFER_COEFF = 20.0
SSIM_DIFF_COEFF = 1.0
ST_PROB_EPS = 1e-5
BAN_PROB = 0.5
MIN_SSIM, MAX_SSIM = 0.0, 60.0

TCP5 = tuple[float, float, float, float, float]      # delivery_rate pkts/s, cwnd, in_flight, min_rtt s, rtt s


def ssim_db(s: float) -> float:
    return MAX_SSIM if s >= 1.0 else max(MIN_SSIM, min(MAX_SSIM, -10.0 * math.log10(1.0 - s)))


def time_bin(t_s: NDArray[Any]) -> NDArray[Any]:
    """ttp.py ``discretize_output``."""
    return np.clip(np.floor((np.asarray(t_s) + 0.5 * BIN_SIZE) / BIN_SIZE).astype(int), 0, DIM_OUT - 1)


class TTP13:
    """The five step networks (numpy inference) with their normalisation statistics."""

    def __init__(self, nets: list[dict[str, Any]]) -> None:
        assert len(nets) == FUTURE
        self.layers = [[(np.asarray(w, dtype=np.float64), np.asarray(b, dtype=np.float64)) for w, b in n["layers"]]
                       for n in nets]
        self.mean = [np.asarray(n["obs_mean"], dtype=np.float64) for n in nets]
        self.std = [np.asarray(n["obs_std"], dtype=np.float64) for n in nets]

    @classmethod
    def load(cls, path: str | Path) -> TTP13:
        return cls(json.loads(Path(path).read_text())["nets"])

    def probs(self, step: int, x: NDArray[Any]) -> NDArray[Any]:
        """(n, 62) raw inputs -> (n, 21) probabilities, for planning step ``step`` (0-based)."""
        sd = np.where(self.std[step] != 0, self.std[step], 1.0)
        h = (x - self.mean[step]) / sd
        layers = self.layers[step]
        for i, (w, b) in enumerate(layers):
            h = h @ w + b
            if i < len(layers) - 1:
                h = np.maximum(h, 0.0)
        h = h - h.max(axis=1, keepdims=True)
        e = np.exp(h)
        return e / e.sum(axis=1, keepdims=True)


class TCPSource(Protocol):
    def observe(self, state: State) -> None: ...
    def at_send(self, k: int) -> TCP5: ...          # TCP fields when chunk k was (or is about to be) sent


class SimTCP:
    """TCP_INFO estimated from the trace, for the simulator (R13_DESIGN.md section 2d).

    The simulator has no TCP stack, so the fields are what a TCP sender on that link would roughly report:
    - delivery_rate: the trace's capacity at the end of the previous download (TCP's estimate comes from the last
      ACKed flight; the first chunk takes the capacity at its send time);
    - rtt: the trace's RTT at the send time; min_rtt: the smallest trace RTT of the session up to then;
    - cwnd: CWND_OVER_BDP x the bandwidth-delay product (delivery_rate x min_rtt, packets), at least 10;
    - in_flight: INFLIGHT_OVER_CWND x cwnd.
    The two ratios are the medians in Puffer TRAIN's video_sent (``pipeline/puffer13.py stats``).
    The send time of chunk k is rebuilt from the states the policy saw: t(k+1) = t(k) + wait(k) + download(k), where
    wait is the full-buffer idle of the simulator's ``player_step``.
    """

    def __init__(self, trace: Any, ladder: LadderConfig, cwnd_over_bdp: float, inflight_over_cwnd: float) -> None:
        from abr.eval.simulator import _sample_at
        self.trace, self.lad, self._sample = trace, ladder, _sample_at
        self.c_bdp, self.c_fl = float(cwnd_over_bdp), float(inflight_over_cwnd)
        self.t_dec = [0.0]                 # decision time of chunk k
        self.send = [0.0]                  # send (download start) time of chunk k; chunk 0 starts at once
        self.min_rtt = math.inf
        self._scanned = 0                  # trace seconds folded into min_rtt

    def observe(self, state: State) -> None:
        """Called at each decision k = 1, 2, ... in order (k = len(state.download_history_s))."""
        k = len(state.download_history_s)
        assert len(self.send) == k, (len(self.send), k)
        self.t_dec.append(self.send[k - 1] + float(state.download_history_s[-1]))
        seg, cap = self.lad.segment_duration_s, self.lad.buffer_cap_s
        wait = max(0.0, state.buffer_s + seg - cap) if (REAL_TIME_PLAYBACK and state.playing) else 0.0
        self.send.append(self.t_dec[k] + wait)

    def _rtt_s(self, t: float) -> float:
        return max(1e-3, float(self._sample(self.trace, t).rtt_ms) / 1000.0)

    def at_send(self, k: int) -> TCP5:
        t = self.send[k]
        while self._scanned <= int(t):
            self.min_rtt = min(self.min_rtt, self._rtt_s(float(self._scanned)))
            self._scanned += 1
        t_rate = self.t_dec[k] - 1e-3 if k > 0 else t
        rate = max(0.0, float(self._sample(self.trace, max(0.0, t_rate)).bandwidth_kbps)) * 1000.0 / 8.0 / PKT
        rtt = self._rtt_s(t)
        min_rtt = min(self.min_rtt, rtt)
        cwnd = max(10.0, self.c_bdp * rate * min_rtt)
        return (rate, cwnd, self.c_fl * cwnd, min_rtt, rtt)


class FuguPolicy:
    """Fugu: the TTP's distributions into Puffer's stochastic MPC with the SSIM objective."""

    def __init__(self, ttp: TTP13, ladder: LadderConfig, ssim_db_table: list[list[float]], name: str = "fugu",
                 horizon: int = FUTURE, a1_start: bool = True) -> None:
        self.ttp, self.lad, self._name, self.horizon, self.a1_start = ttp, ladder, name, int(horizon), a1_start
        self.ssim = np.asarray(ssim_db_table, dtype=np.float64)          # (rungs, segments) dB
        self.tcp: TCPSource | None = None
        self.n_buf = int((MAX_BUFFER_S + UNIT_BUF * 0.5) / UNIT_BUF)       # dis_buf_length_ = 30
        self.chunk_len = int((ladder.segment_duration_s + UNIT_BUF * 0.5) / UNIT_BUF)   # 8
        self.reset()

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self.rungs: list[int] = []       # rung delivered for each past chunk (from the state's sizes)
        self.sent: list[TCP5] = []       # TCP fields at each past chunk's send time

    def bind(self, tcp: TCPSource) -> None:
        self.tcp = tcp

    def _ssim(self, rung: int, seg: int) -> float:
        return float(self.ssim[rung, seg % self.ssim.shape[1]])

    def _past(self, state: State) -> list[tuple[TCP5, float, float]]:
        """(TCP fields at send, size packets, transmission time s) of the last chunks, oldest first."""
        sizes, dls = state.size_history_kbit, state.download_history_s
        n = min(len(sizes), len(dls), PAST)
        k = len(dls)
        out = []
        for j in range(k - n, k):
            out.append((self.tcp.at_send(j), sizes[j - k] * 1000.0 / 8.0 / PKT, float(dls[j - k])))   # type: ignore
        return out

    def raw_input(self, past: list[tuple[TCP5, float, float]], now: TCP5) -> list[float]:
        """puffer_ttp.cc ``reinit_sending_time``'s raw input, the candidate size left at 0."""
        x: list[float] = []
        if not past:
            for _ in range(PAST):
                x += [*now, 0.0, 0.0]
        else:
            n = len(past)
            it = 0
            for i in range(PAST):
                tcp, size, tt = past[it]
                x += [*tcp, size, tt]
                if i + n >= PAST:
                    it += 1
        return x + [*now, 0.0]

    def decide(self, state: State) -> int:
        assert self.tcp is not None, "FuguPolicy needs a TCP_INFO source (bind)"
        self.tcp.observe(state)
        k = len(state.download_history_s)                       # index of the chunk being chosen
        past = self._past(state)
        now = self.tcp.at_send(k)
        seg_index = k
        last_ssim = None
        if state.size_history_kbit:
            last_ssim = self._ssim(state.last_rung, seg_index - 1)
        r = self.plan(past, now, state, seg_index, last_ssim)
        return r

    def plan(self, past: list[tuple[TCP5, float, float]], now: TCP5, state: State, seg_index: int,
             last_ssim: float | None) -> int:
        n_f = self.lad.n_rungs
        ahead = state.sizes_ahead_kbit
        H = min(self.horizon, len(ahead)) if ahead else self.horizon
        sizes = np.asarray([ahead[min(i, len(ahead) - 1)] if ahead else
                            [b * self.lad.segment_duration_s for b in self.lad.bitrates_kbps] for i in range(H)],
                           dtype=np.float64) * 1000.0 / 8.0 / PKT                     # (H, F) packets
        ssims = np.asarray([[self._ssim(f, seg_index + i) for f in range(n_f)] for i in range(H)])   # (H, F)
        raw = np.asarray(self.raw_input(past, now), dtype=np.float64)
        prob = np.zeros((H, n_f, DIM_OUT))
        ban = np.zeros((H, n_f), dtype=bool)
        for i in range(H):
            x = np.repeat(raw[None, :], n_f, axis=0)
            x[:, DIM_IN - 1] = sizes[i]
            out = self.ttp.probs(i, x)
            p = np.where(out[:, :DIM_OUT - 1] < ST_PROB_EPS, 0.0, out[:, :DIM_OUT - 1])
            good = p.sum(axis=1)
            prob[i, :, :DIM_OUT - 1] = p
            prob[i, :, DIM_OUT - 1] = 1.0 - good
            ban[i] = good < BAN_PROB
            if ban[i].all():                                                           # deal_all_ban
                j = int(np.argmin(sizes[i]))
                ban[i, j] = False
                prob[i, j] = 0.0
                prob[i, j, DIM_OUT - 1] = 1.0
        buf = state.buffer_s
        if self.a1_start and REAL_TIME_PLAYBACK and state.playing:
            buf = min(buf, self.lad.buffer_cap_s - self.lad.segment_duration_s)
        b0 = min(self.n_buf, int((max(buf, 0.0) + UNIT_BUF * 0.5) / UNIT_BUF))
        return self._dp(prob, ban, ssims, b0, last_ssim)

    def _dp(self, prob: NDArray[Any], ban: NDArray[Any], ssims: NDArray[Any], b0: int, last_ssim: float | None
            ) -> int:
        """puffer.cc's recursion, tabulated: v[i][b][f] for i = H .. 1, then the best first format from (b0, init).

        Level i (1..H) is chunk i of the lookahead (0-based i-1 in the arrays); its value from buffer b with format f
        = ssim[i][f] + max over next g (not banned) of [-|ssim_i f - ssim_{i+1} g| + E_st(v[i+1][next_b][g] - 20 x
        rebuffer)], and the last level's value is its own SSIM."""
        H, n_f, _ = prob.shape
        B = self.n_buf + 1
        st = np.arange(DIM_OUT)
        b = np.arange(B)
        reb = st[None, :] - b[:, None]                                       # (B, S) in units
        nxt = np.minimum(np.maximum(-reb, 0) + self.chunk_len, self.n_buf)  # (B, S)
        real_reb = np.maximum(reb, 0) * UNIT_BUF                             # (B, S) seconds
        # v_next[b, g]: value of being at level i+1 with buffer b having chosen g
        v = np.repeat(ssims[H - 1][None, :], B, axis=0)                      # level H: its own SSIM
        for i in range(H - 1, -1, -1):
            # expected continuation of choosing g at level i+1 (array index i) from buffer b: (B, G)
            cont = np.einsum("gs,bsg->bg", prob[i], v[nxt] - REBUFFER_COEFF * real_reb[:, :, None])
            cont = np.where(ban[i][None, :], -np.inf, cont)
            if i == 0:
                cur = last_ssim
                pen = 0.0 if cur is None else SSIM_DIFF_COEFF * np.abs(cur - ssims[0])
                q = cont[b0] - pen
                return int(np.argmax(q))
            # value at level i (array index i-1) with format f: ssim + max_g(-|diff| + cont)
            diff = SSIM_DIFF_COEFF * np.abs(ssims[i - 1][:, None] - ssims[i][None, :])     # (F, G)
            v = ssims[i - 1][None, :] + (cont[:, None, :] - diff[None, :, :]).max(axis=2)  # (B, F)
        raise AssertionError


class LinearBBA:
    """Puffer's linear BBA (``linear_bba.cc``; Huang et al., SIGCOMM 2014): below 20% of the 15 s buffer the
    smallest chunk, above 80% the largest, in between the highest-SSIM chunk no larger than a size that grows
    linearly with the buffer. With SSIM increasing in rung, that is the highest rung under the size."""

    def __init__(self, ladder: LadderConfig, lower: float = 0.2, upper: float = 0.8, name: str = "bba") -> None:
        self.lad, self.lo, self.hi, self._name = ladder, float(lower), float(upper), name

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        pass

    def decide(self, state: State) -> int:
        cap = MAX_BUFFER_S
        buf = min(max(state.buffer_s, 0.0), cap)
        ahead = state.sizes_ahead_kbit
        sizes = (np.asarray(ahead[0], dtype=np.float64) if ahead
                 else np.asarray(self.lad.bitrates_kbps, dtype=np.float64) * self.lad.segment_duration_s)
        i_max, i_min = int(np.argmax(sizes)), int(np.argmin(sizes))
        if buf >= self.hi * cap:
            return i_max
        if buf <= self.lo * cap:
            return i_min
        slope = (sizes[i_max] - sizes[i_min]) / ((self.hi - self.lo) * cap)
        serve = sizes[i_min] + slope * (buf - self.lo * cap)
        ok = np.flatnonzero(sizes <= serve)
        return int(ok.max()) if len(ok) else i_min
