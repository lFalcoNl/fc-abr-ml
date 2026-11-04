"""imit15 features: the decider-observable feature vector of the imitation net, the observation tracker, and the numpy MLP.  Development only.

FEATURES (FEAT_NAMES, D = len; float32; every entry is computed from what the browser decider has: the State of the decision, its own record of the previous
requests, the ML's own forecaster; nothing of the trace ahead, no simulator state):
  scalars   buf (buffer_s / 30), playing, k / 50, n_hist / 8 (downloads seen, capped), rtt (rtt_ms / 1000), in_ab (ABANDON_LOAD mirror flag), ab_rem (mirror's
            remaining refusal time / 10 s), since_sw (segments since the last switch of the played rung, capped 20, / 20), slow (online W4b slow flag on the
            measured goodputs seen, as candidate15.slow_classified), lvl (log of the forecaster's level kbit/s, / 10), ecov_has, ecov_rel ((rung buffered at
            cov - last) / 7), cov_rel ((k - 1 - cov) / 10: how many buffered segments lie after cov)
  last      one-hot of the last played rung (8)
  trig      per rung q: 1 if choosing q is an up-switch that triggers a fastSwitch replacement (fs_replay n_rep > 0)   (8)
  nrep      per rung q: n_rep / 10    (8)
  tput      the last 8 per-segment goodputs size/download time (log(kbit/s / 1000); older entries padded with the oldest available)   (8)
  dl        the last 8 download times (s / 4)   (8)
  fc        the forecaster's log relative capacity table (as srch15 builds it: sort(fc(features6(...)), axis 0)) at tau in {.05,.1,.2,.5,.8} x grid
            index {0,1,3,5,8,11} (grid seconds 1,2,4,8,16,..)   (30)
  dlest     log(next-segment size at rung r / forecast rate) at tau in {.05,.2,.5}, grid index 3:  log of the transfer time estimate (3 x 8 = 24)
  size      next 3 segments' sizes per rung, Mbit   (3 x 8)
  vmaf      next 3 segments' VMAF per rung / 100   (3 x 8)
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
for p in (W3 / "cand15", W3 / "sim15", W3 / "sim14"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
import rcabr15 as F1  # noqa: E402

N = 8
SEG_S = 2.0
SAFE_S = 3.0
ABANDON_LOAD_S = 10.0
AB_FRAC = 0.9
TAU_PICK = (0.05, 0.1, 0.2, 0.5, 0.8)
GRID_PICK = (0, 1, 3, 5, 8, 11)
TAU_EST = (0.05, 0.2, 0.5)
GRID_EST = 3

FEAT_NAMES = (["buf", "playing", "k", "n_hist", "rtt", "in_ab", "ab_rem", "since_sw", "slow", "lvl", "ecov_has", "ecov_rel", "cov_rel"]
              + [f"last{r}" for r in range(N)] + [f"trig{r}" for r in range(N)] + [f"nrep{r}" for r in range(N)]
              + [f"tput{j}" for j in range(8)] + [f"dl{j}" for j in range(8)]
              + [f"fc_t{t}_g{g}" for t in TAU_PICK for g in GRID_PICK]
              + [f"dlest_t{t}_r{r}" for t in TAU_EST for r in range(N)]
              + [f"size{j}_r{r}" for j in range(3) for r in range(N)] + [f"vmaf{j}_r{r}" for j in range(3) for r in range(N)])
D = len(FEAT_NAMES)


def _slow_of(thr: list[float]) -> bool:
    if not thr:
        return False
    a = np.asarray(thr, float)
    m8 = np.convolve(a, np.ones(4) / 4, "valid").min() if len(a) >= 4 else a.mean()
    return bool(m8 < 1500 or np.median(a) < 6000)


class Obs:
    """The decider's own bookkeeping for the features: E[] (rung of the latest request of every index 0..k-1), ABANDON_LOAD mirror (candidate15._f1_mirror,
    the same formulas), goodputs seen, last switch.  begin() before the decision, commit(rung) after it."""

    def __init__(self, first_rung: int) -> None:
        self.first = int(first_rung)
        self.reset()

    def reset(self) -> None:
        self.E: list[int] = [self.first]
        self.thr: list[float] = []
        self.k = 1
        self._T = self._T0 = 0.0
        self._ab_until = -1e18
        self._prev: dict[str, Any] | None = None
        self.k_sw = 0
        self._cur: dict[str, Any] = {}

    def begin(self, state: Any, k: int, target_s: float, abandoned: bool | None = None) -> dict[str, Any]:
        self.k = k
        del self.E[k:]
        while len(self.E) < k:
            self.E.append(int(state.last_rung))
        self.E[k - 1] = int(state.last_rung)
        buf, last = float(state.buffer_s), int(state.last_rung)
        p = F1.playhead(k, buf, target_s)
        pv = self._prev
        if pv is not None:
            dl = float(state.download_history_s[-1]) if len(state.download_history_s) else 0.0
            dp = max(0.0, p - pv["p"])
            self._T0 = self._T
            self._T += max(dp, dl)
            delivered = last
            if abandoned is None:
                abandoned = delivered < pv["d"] and not (pv["refused"] and delivered == pv["l0"])
            if abandoned:
                self._ab_until = self._T0 + AB_FRAC * (self._T - self._T0) + ABANDON_LOAD_S
        in_ab = self._T < self._ab_until - 1e-9
        if state.throughput_kbps:
            self.thr.append(float(state.throughput_kbps))
        if k >= 2 and last != self.E[k - 2]:
            self.k_sw = k - 1
        fs = [F1.fs_replay(self.E, k, buf, last, q, target_s, in_ab, bool(state.playing)) for q in range(N)]
        self._cur = {"in_ab": in_ab, "p": p, "last": last, "fs": fs, "ab_rem": max(0.0, self._ab_until - self._T) if in_ab else 0.0}
        return self._cur

    def commit(self, rung: int) -> None:
        c = self._cur
        n_rep, cov, _ = c["fs"][rung]
        if n_rep:
            for i in range(cov, self.k):
                self.E[i] = rung
        self._prev = {"d": rung, "l0": c["last"], "refused": bool(c["in_ab"] and rung > c["last"]), "p": c["p"]}
        if rung != c["last"]:
            self.k_sw = self.k


def forecast_table(inner: Any, state: Any, observe: bool) -> tuple[np.ndarray, float]:
    """The ML's forecaster table (taus, grid) of log relative capacity and the level, as RCABR9.scores / srch15 build them.  observe=True records the
    download of the decision in the policy's History (call exactly once per decision; the planner does it itself when it runs first, then observe=False)."""
    from abr.policy.rcabr6 import features6
    if observe:
        sizes, dls, rtts = inner._hist.observe(state)
    else:
        h = inner._hist
        sizes, dls, rtts = h.sizes_kbit, h.dls_s, h.rtts_ms
    feats, lvl = features6(sizes, dls, rtts, context=True)
    return np.sort(inner._fc(feats), axis=0), float(lvl)


def build(obs: Obs, state: Any, k: int, table: np.ndarray, lvl: float, vmaf: np.ndarray, taus6: np.ndarray) -> np.ndarray:
    """Feature vector (D,) float32.  ``vmaf`` = ladder14.VMAF (8, n); obs.begin() must have run for this decision."""
    c = obs._cur
    last = c["last"]
    buf = float(state.buffer_s)
    f = np.zeros(D, np.float32)
    i = 0
    nh = min(len(state.download_history_s), 8)
    p, ecov = c["p"], c["fs"][0][2]
    cov = c["fs"][0][1]
    ab_rem = c["ab_rem"]
    sc = [buf / 30.0, float(bool(state.playing)), k / 50.0, nh / 8.0, float(state.rtt_ms) / 1000.0, float(c["in_ab"]), ab_rem / 10.0,
          min(k - obs.k_sw, 20) / 20.0, float(_slow_of(obs.thr)), float(np.log(max(lvl, 1.0))) / 10.0,
          float(ecov is not None), 0.0 if ecov is None else (ecov - last) / 7.0, 0.0 if not (0 <= cov <= k - 1) else (k - 1 - cov) / 10.0]
    f[i:i + len(sc)] = sc
    i += len(sc)
    oh = np.zeros(N); oh[last] = 1
    f[i:i + N] = oh; i += N
    f[i:i + N] = [float(x[0] > 0) for x in c["fs"]]; i += N
    f[i:i + N] = [x[0] / 10.0 for x in c["fs"]]; i += N
    sz = np.asarray(state.size_history_kbit[-8:], float)
    dl = np.asarray(state.download_history_s[-8:], float)
    tp = np.log(np.maximum(sz / np.maximum(dl, 1e-3), 1.0) / 1000.0) if len(sz) else np.zeros(0)
    if len(tp) < 8:
        pad = tp[0] if len(tp) else 0.0
        tp = np.concatenate([np.full(8 - len(tp), pad), tp])
        dl = np.concatenate([np.full(8 - len(dl), dl[0] if len(dl) else 0.0), dl])
    f[i:i + 8] = tp; i += 8
    f[i:i + 8] = dl / 4.0; i += 8
    ti = [int(np.argmin(np.abs(taus6 - t))) for t in TAU_PICK]
    for t in ti:
        for g in GRID_PICK:
            f[i] = table[t, g]; i += 1
    ahead = np.asarray(state.sizes_ahead_kbit, float)           # (>=3, 8) next segments' sizes
    s0 = ahead[0]
    for t in TAU_EST:
        rate = np.exp(table[int(np.argmin(np.abs(taus6 - t))), GRID_EST]) * lvl
        f[i:i + N] = np.log(np.maximum(s0 / max(rate, 1.0), 1e-3)); i += N
    for j in range(3):
        row = ahead[j] if j < len(ahead) else ahead[-1]
        f[i:i + N] = row / 1000.0; i += N
    for j in range(3):
        f[i:i + N] = [vmaf[r][(k + j) % vmaf.shape[1]] / 100.0 for r in range(N)]; i += N
    assert i == D, (i, D)
    return f.astype(np.float16).astype(np.float32)          # features are stored (and used) at float16 precision


class Net:
    """numpy MLP loaded from an npz: mean/std (D,), W0 b0 W1 b1 ... (ReLU between layers), logits (8,).  float32 weights."""

    def __init__(self, path: str | Path) -> None:
        z = np.load(path)
        self.mean, self.std = z["mean"].astype(np.float32), z["std"].astype(np.float32)
        self.L = []
        j = 0
        while f"W{j}" in z.files:
            self.L.append((z[f"W{j}"].astype(np.float32), z[f"b{j}"].astype(np.float32)))
            j += 1
        assert int(z["D"]) == D, "model feature dimension differs from feat.py"

    def logits(self, x: np.ndarray) -> np.ndarray:
        h = (x.astype(np.float32) - self.mean) / self.std
        for j, (W, b) in enumerate(self.L):
            h = h @ W + b
            if j < len(self.L) - 1:
                h = np.maximum(h, 0.0)
        return h

    def logprob(self, x: np.ndarray) -> np.ndarray:
        z = self.logits(x).astype(np.float64)
        z -= z.max()
        return z - np.log(np.exp(z).sum())


class Core:
    """Per-session feature machinery shared by the labeller and candidate15's `imit` lever: one Obs, the ladder tables, the forecaster taps.
    decision(inner, state, k, observe, abandoned) -> feature vector; then commit(rung)."""

    def __init__(self, first_rung: int) -> None:
        import ladder14 as L
        from abr.policy.rcabr6 import TAUS6
        self.L, self.taus6 = L, np.asarray(TAUS6)
        self.vmaf = np.asarray(L.VMAF, float)
        self.n = L.N_RUNGS
        self.obs = Obs(first_rung)

    def reset(self) -> None:
        self.obs.reset()

    def decision(self, inner: Any, state: Any, k: int, observe: bool, abandoned: bool | None = None) -> np.ndarray:
        last = int(state.last_rung)
        self.obs.begin(state, k, self.L.target_s(last, self.n), abandoned)
        table, lvl = forecast_table(inner, state, observe)
        return build(self.obs, state, k, table, lvl, self.vmaf, self.taus6)

    def commit(self, rung: int) -> None:
        self.obs.commit(int(rung))
