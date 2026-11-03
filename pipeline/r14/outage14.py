"""R14 fix candidate "outage forecast": model code (new file; no locked file is edited, the main checkout is only read).

An OUTAGE here is a collapse of the link's capacity: the mean capacity over the next H seconds falls below
COLLAPSE x the session's recent level (LEDGER.jsonl:177 "mean capacity over 4-12 s < 0.3 x level").  Three layers:

  1. ``trace_*``   (REAL) information-ceiling study on the Puffer traces themselves: how well can ANY causal function of
                   the link's own recent per-second capacity (and RTT) rank the moments that precede a collapse, and does
                   a new signal (RTT precursor, time) add to the capacity history the forecaster already has?  Policy
                   independent, numpy + a small torch fit, runs in a minute on dev data (train6 -> rp9).
  2. ``Hazard*``   (REAL, deployable form) a hazard head over the session's own download history (the only thing a
                   controller sees in the simulator): features = ``rcabr6.features6(context=True)`` + RTT-precursor
                   features; a logistic head (numpy weights) that returns p_out = P(collapse within H s | history).
  3. entries       (REAL code, STUB models until the bank is fitted):
                   * ``RCABR9Outage``  planner entry: p_out becomes one extra scenario atom of rcabr9's DP (the download
                     takes ``outage_s`` with probability p_out; the other atoms are scaled by 1 - p_out);
                   * ``hazard_threshold`` trigger entry: the trigger's threshold is scaled by (p_ref / p_out)^gamma, clipped,
                     so the same rule fires earlier when an outage is likely and later when it is not (fewer false alarms,
                     the browser's loss in rp13risk-1);
                   * ``OracleHazard``  the clairvoyant p_out (reads the trace's future): a bound, never a candidate.
What is stub and what is real is repeated in fix_outage_forecast.md.
"""
from __future__ import annotations

import math
import sys
import os
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
import numpy as np

HERE = Path(__file__).resolve().parent
MAIN = Path(os.environ.get("FCABR_REPO") or next(q for q in Path(__file__).resolve().parents if (q / "pipeline" / "lock_r13.py").is_file()))
PIPE = MAIN / "pipeline"
for _p in (str(MAIN / "abr_v2" / "src"), str(PIPE), str(MAIN / "realplayer11")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

COLLAPSE = 0.3                    # collapse: mean capacity over H s < COLLAPSE x level (LEDGER.jsonl:177)
HORIZONS = (4, 8, 12)             # seconds
STEP_S = 4                        # one sample per segment duration
T0_S, T1_S = 32, 224              # first/last sample time in a 240 s window (past 32 s, future 12 s)
DATA = MAIN / "datasets" / "puffer"
FILES = {"train6": "windows6_train6.npz", "rp9": "windows6_rp9.npz"}      # development data only (rp9: burned, LEDGER R11-start)
ALLOWED = set(FILES)


# ------------------------------------------------------------------------------------------------ trace-level study

def load_traces(split: str, n: int, stride: int = 1) -> dict[str, np.ndarray]:
    """First ``n`` windows (every ``stride``-th) of a development split: cap (kbit/s, 1 s), rtt (ms), recording id."""
    if split not in ALLOWED:
        raise SystemExit(f"development splits only ({sorted(ALLOWED)}), not {split!r}")
    z = np.load(DATA / FILES[split], allow_pickle=True)
    idx = np.arange(0, len(z["names"]), stride)[:n]
    names = z["names"][idx]
    rec = np.asarray([s.split("#")[0] for s in names])
    return {"idx": idx, "cap": z["cap"][idx].astype(np.float64), "rtt": z["rtt"][idx].astype(np.float64), "rec": rec}


def _cs(a: np.ndarray) -> np.ndarray:
    return np.concatenate([np.zeros((a.shape[0], 1)), np.cumsum(a, axis=1)], axis=1)


def trace_rows(tr: dict[str, np.ndarray], times: range | None = None) -> dict[str, np.ndarray]:
    """One row per (window, t): features of the PAST at second t (capacity set 'A', RTT-precursor set 'R', time 'T'),
    the level, and the collapse labels for HORIZONS.  Fully vectorised."""
    cap, rtt = tr["cap"], tr["rtt"]
    n, L = cap.shape
    ts = np.arange(T0_S, T1_S + 1, STEP_S) if times is None else np.asarray(list(times))
    ts = ts[ts + max(HORIZONS) <= L]
    cc, cr = _cs(cap), _cs(rtt)
    lc = np.log(np.maximum(cap, 1.0))
    clc = _cs(lc)
    feats_a, feats_r, feats_t, lvls, ys, grp, tt = [], [], [], [], [], [], []
    for t in ts:
        level = np.median(cap[:, t - 16:t], axis=1)                                   # forecaster: median of recent goodputs
        level = np.maximum(level, 50.0)
        fa = []
        for w in (1, 2, 4, 8, 16, 32):
            fa.append(np.log(np.maximum((cc[:, t] - cc[:, t - w]) / w, 1.0) / level))  # past mean capacity vs level
        fa.append(np.log(np.maximum(cap[:, t - 8:t].min(axis=1), 1.0) / level))        # worst second of the last 8
        fa.append(np.std(lc[:, t - 16:t], axis=1))                                    # spread of the last 16 log capacities
        past = cap[:, t - 32:t]
        dips = past < 0.5 * level[:, None]
        fa.append(dips.mean(axis=1))                                                  # share of dip seconds in the last 32 s
        since = np.where(dips.any(axis=1), dips[:, ::-1].argmax(axis=1), 32).astype(np.float64)  # seconds since the last dip second
        fa.append(np.minimum(since, 32.0) / 32.0)
        fa.append(np.log(level / 1000.0))
        r_now = (cr[:, t] - cr[:, t - 2]) / 2.0
        r_min = np.minimum(rtt[:, :t].min(axis=1), r_now)
        r_max8 = rtt[:, t - 8:t].max(axis=1)
        r_slope = ((cr[:, t] - cr[:, t - 4]) / 4.0) - ((cr[:, t - 4] - cr[:, t - 8]) / 4.0)
        fr = [np.log(np.maximum(r_now, 1.0) / np.maximum(r_min, 1.0)),                # RTT inflation over the session minimum
              np.log(np.maximum(r_max8, 1.0) / np.maximum(r_min, 1.0)),               # worst RTT of the last 8 s
              r_slope / np.maximum(r_min, 1.0),                                       # RTT rising?
              np.log(np.maximum(r_min, 1.0) / 50.0)]
        feats_a.append(np.stack(fa, axis=1))
        feats_r.append(np.stack(fr, axis=1))
        feats_t.append(np.full((n, 1), t / 240.0))
        lvls.append(level)
        y = np.stack([(cc[:, t + h] - cc[:, t]) / h < COLLAPSE * level for h in HORIZONS], axis=1)
        ys.append(y)
        grp.append(np.arange(n))
        tt.append(np.full(n, t))
    A, R, T = (np.concatenate(x) for x in (feats_a, feats_r, feats_t))
    return {"A": A, "R": R, "T": T, "y": np.concatenate(ys), "win": np.concatenate(grp), "t": np.concatenate(tt),
            "level": np.concatenate(lvls)}


def auc(score: np.ndarray, y: np.ndarray) -> float:
    """Mann-Whitney AUC with average ranks for ties."""
    y = np.asarray(y, dtype=bool)
    if y.sum() == 0 or (~y).sum() == 0:
        return float("nan")
    from scipy.stats import rankdata
    r = rankdata(score)
    p = int(y.sum())
    return float((r[y].sum() - p * (p + 1) / 2) / (p * (len(y) - p)))


def fit_logistic(x: np.ndarray, y: np.ndarray, l2: float = 1e-3, iters: int = 200) -> dict[str, np.ndarray]:
    """L2 logistic regression (standardised inputs) with torch L-BFGS; returns numpy weights (the deployable form)."""
    import torch
    torch.set_num_threads(1)
    mu, sd = x.mean(0), np.maximum(x.std(0), 1e-3)
    xt = torch.as_tensor(np.clip((x - mu) / sd, -8.0, 8.0), dtype=torch.float64)
    yt = torch.as_tensor(y.astype(np.float64))
    w = torch.zeros(x.shape[1], dtype=torch.float64, requires_grad=True)
    b = torch.tensor(math.log(max(y.mean(), 1e-5) / (1 - min(y.mean(), 1 - 1e-5))), dtype=torch.float64, requires_grad=True)
    opt = torch.optim.LBFGS([w, b], max_iter=iters, line_search_fn="strong_wolfe")

    def closure() -> Any:
        opt.zero_grad()
        z = xt @ w + b
        loss = torch.nn.functional.binary_cross_entropy_with_logits(z, yt) + l2 * (w * w).sum()
        loss.backward()
        return loss
    opt.step(closure)
    return {"w": w.detach().numpy(), "b": np.asarray(float(b.detach())), "mu": mu, "sd": sd}


def predict_logistic(m: dict[str, np.ndarray], x: np.ndarray) -> np.ndarray:
    z = np.clip((x - m["mu"]) / m["sd"], -8.0, 8.0) @ m["w"] + float(m["b"])
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))


def fit_mlp(x: np.ndarray, y: np.ndarray, hidden: int = 64, epochs: int = 12, seed: int = 0, pos_w: float = 1.0) -> Any:
    """Small MLP hazard head (torch); returns a callable on numpy arrays.  For the non-linear check of the ceiling study."""
    import torch
    torch.set_num_threads(1)
    g = torch.Generator().manual_seed(seed)
    torch.manual_seed(seed)
    mu, sd = x.mean(0), x.std(0) + 1e-6
    xt = torch.as_tensor((x - mu) / sd, dtype=torch.float32)
    yt = torch.as_tensor(y.astype(np.float32))
    net = torch.nn.Sequential(torch.nn.Linear(x.shape[1], hidden), torch.nn.ReLU(), torch.nn.Linear(hidden, hidden),
                              torch.nn.ReLU(), torch.nn.Linear(hidden, 1))
    opt = torch.optim.Adam(net.parameters(), lr=2e-3, weight_decay=1e-5)
    lossf = torch.nn.BCEWithLogitsLoss(pos_weight=torch.tensor(pos_w))
    n = len(xt)
    for _ in range(epochs):
        perm = torch.randperm(n, generator=g)
        for i in range(0, n, 2048):
            j = perm[i:i + 2048]
            opt.zero_grad()
            lossf(net(xt[j]).squeeze(1), yt[j]).backward()
            opt.step()

    def predict(xx: np.ndarray) -> np.ndarray:
        with torch.no_grad():
            return torch.sigmoid(net(torch.as_tensor((xx - mu) / sd, dtype=torch.float32)).squeeze(1)).numpy()
    return predict


def recall_at_flag(score: np.ndarray, y: np.ndarray, share: float) -> float:
    """Share of collapses caught when the top ``share`` of rows by score are flagged."""
    k = max(1, int(round(share * len(score))))
    top = np.argpartition(-score, k - 1)[:k]
    return float(y[top].sum() / max(1, y.sum()))


def window_bootstrap(win: np.ndarray, rec: np.ndarray, fn: Any, n_boot: int = 300, seed: int = 0) -> tuple[float, float]:
    """95% interval of ``fn(row_index_array)`` resampling RECORDINGS (the registered cluster, claim13) with replacement."""
    rng = np.random.default_rng(seed)
    recs, inv = np.unique(rec[win], return_inverse=True)
    order = np.argsort(inv, kind="stable")
    bounds = np.searchsorted(inv[order], np.arange(len(recs) + 1))
    out = []
    for _ in range(n_boot):
        pick = rng.integers(0, len(recs), len(recs))
        idx = np.concatenate([order[bounds[p]:bounds[p + 1]] for p in pick])
        out.append(fn(idx))
    return float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))


# ================================================================================================ controller layer
# (everything below imports the repository's controller code lazily, from the main checkout, read only)

N_RTT_FEATS = 4
BEHAVIOURS = {"ttp_mpc": {"kind": "ttp_mpc8", "net": "pipeline/p8_models/ttp8_fugu_s0.npz", "horizon": 5, "mu": 16.0},
              "bola": {"kind": "bola", "buffer_target_s": 6.0, "startup": "own"}, "random": {"kind": "random"}}   # as featval8.py
P_FLOOR = 1e-4


def rtt_precursors(rtts_ms: list[float]) -> list[float]:
    """RTT-precursor inputs from the session's per-download RTT history (what the player sees): inflation of the last RTT
    and of the worst RTT of the last 8 downloads over the session minimum, the change of the mean RTT between the
    last two download pairs, and the minimum RTT (log, /50 ms).  Zeros before the first download."""
    if not rtts_ms:
        return [0.0] * N_RTT_FEATS
    lo = max(min(rtts_ms), 1.0)
    now, worst = max(rtts_ms[-1], 1.0), max(max(rtts_ms[-8:]), 1.0)
    a, b = rtts_ms[-2:], rtts_ms[-4:-2] or rtts_ms[-2:]
    return [math.log(now / lo), math.log(worst / lo), (sum(a) / len(a) - sum(b) / len(b)) / lo, math.log(lo / 50.0)]


def hazard_inputs(sizes: list[float], dls: list[float], rtts: list[float]) -> tuple[np.ndarray, float]:
    """(x, level): ``rcabr6.features6(context=True)`` of the session so far plus the RTT precursors; the level (kbit/s)
    is the forecaster's reference level."""
    from abr.policy.rcabr6 import features6
    f, lvl = features6(sizes, dls, rtts, context=True)
    return np.concatenate([f, np.asarray(rtt_precursors(rtts), dtype=np.float32)]), lvl


class Head:
    """Hazard head: p_out = P(collapse within ``horizon_s`` | session history); logistic weights (numpy), optional
    column mask so the same file serves the 'features6 only' ablation."""

    def __init__(self, m: dict[str, np.ndarray], horizon_s: int = 8, use_rtt: bool = True) -> None:
        self.m, self.horizon_s, self.use_rtt = m, horizon_s, use_rtt

    def prob(self, x: np.ndarray) -> float:
        x = np.asarray(x, dtype=np.float64)
        if not self.use_rtt:
            x = x.copy()
            x[-N_RTT_FEATS:] = self.m["mu"][-N_RTT_FEATS:]
        return float(max(P_FLOOR, predict_logistic(self.m, x[None, :])[0]))

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        np.savez(path, horizon_s=self.horizon_s, **self.m)

    @classmethod
    def load(cls, path: Path, use_rtt: bool = True) -> Head:
        z = np.load(path)
        return cls({k: z[k] for k in ("w", "b", "mu", "sd")}, int(z["horizon_s"]), use_rtt)


class ConstHead:
    """p_out = const (stub for wiring tests and for the 'base-rate' control arm)."""

    horizon_s = 8

    def __init__(self, p: float) -> None:
        self.p = p

    def prob(self, x: np.ndarray) -> float:  # noqa: ARG002
        return self.p


def _bank_part(job: tuple[list[int], str, int]) -> dict[str, np.ndarray]:
    """Rows (hazard inputs, collapse labels for HORIZONS, level, window) of TRAIN windows under cheap behaviours
    (forecast8.rollout_a1: physics v4 loop under rule A1; the label reads the trace's future, the features only the past)."""
    pos, split, _ = job
    import torch
    torch.set_num_threads(1)
    import puffer6
    from forecast8 import _behaviour, rollout_a1

    from abr.config import REAL_TIME_PLAYBACK, Config
    from abr.policy.rcabr6 import History
    lad = Config().ladder
    xs, ys, ls, gs = [], [], [], []
    for p, tr in zip(pos, puffer6.load(split, pos), strict=True):
        bw = np.asarray([s.bandwidth_kbps for s in tr.samples], dtype=np.float64)
        n = len(bw)
        for label, spec in BEHAVIOURS.items():
            hist = History()

            def record(ps: Any, state: Any, hist: History = hist, bw: np.ndarray = bw, n: int = n, p: int = p) -> None:
                x, lvl = hazard_inputs(*hist.observe(state))
                t = int(ps.t_s)
                idx = (np.arange(t, t + max(HORIZONS)) % n) if REAL_TIME_PLAYBACK else np.minimum(np.arange(t, t + max(HORIZONS)), n - 1)
                fut = bw[idx] / lvl
                xs.append(x)
                ys.append([fut[:h].mean() < COLLAPSE for h in HORIZONS])
                ls.append(lvl)
                gs.append(p)

            rollout_a1(_behaviour(label, spec, p), tr, lad, record)
    return {"x": np.stack(xs), "y": np.asarray(ys, dtype=bool), "level": np.asarray(ls), "group": np.asarray(gs)}


def fit_head(bank: dict[str, np.ndarray], horizon_s: int = 8, l2: float = 1e-3) -> Head:
    return Head(fit_logistic(bank["x"].astype(np.float64), bank["y"][:, HORIZONS.index(horizon_s)], l2=l2), horizon_s)


# ----------------------------------------------------------------------------------------------- planner entry
def _planner_class(base: type) -> type:
    """``base`` (RCABR9 / RCABR10) with an outage scenario in the DP.  For the first ``n_hz`` planned segments the
    download takes ``rho`` x the reference level's worth of time with probability p_seg (a deep collapse); the other atoms
    are scaled by 1 - p_seg.  p_seg comes from the hazard head's p_out over H s: lambda = -ln(1 - p_out)/H,
    p_seg = 1 - exp(-lambda x segment).  rcabr9._plan with those three changes (marked HZ)."""
    class RCABROutage(base):                                              # type: ignore[misc, valid-type]
        def _plan(self, step_rates: Any, state: Any, sizes: Any, rtts: list[float]) -> Any:
            from abr.config import REAL_TIME_PLAYBACK
            from abr.policy.ttp_mpc import history_features, with_size
            hz = self._hz
            lad, cfg = self._lad, self.cfg
            seg, cap = lad.segment_duration_s, lad.buffer_cap_s
            h_ = self._hist
            x, lvl = hazard_inputs(h_.sizes_kbit, h_.dls_s, h_.rtts_ms)
            p_out = float(hz["head"].prob(x))
            self.p_out_last = p_out                                       # read by the trigger entry
            lam = -math.log(1.0 - min(p_out, 0.999)) / float(getattr(hz["head"], "horizon_s", 8))
            p_seg = 1.0 - math.exp(-lam * seg)                            # HZ: hazard per planned segment
            mu = cfg.stall_weight_after if self._cautious else cfg.stall_weight
            grid = np.arange(0.0, cap + 1e-9, cfg.buffer_grid_s)
            nb, nr = len(grid), lad.n_rungs
            start = np.minimum(grid, cap - seg) if REAL_TIME_PLAYBACK else grid
            rtt = state.rtt_ms / 1000.0
            hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                                  min(rtts) if rtts else state.rtt_ms)
            switch = cfg.switch_weight * np.abs(self._q[None, :] - self._q[:, None])
            b0 = int(np.clip(round(state.buffer_s / cfg.buffer_grid_s), 0, nb - 1))
            value = np.zeros((nb, nr))
            for h in range(cfg.horizon - 1, -1, -1):
                size = sizes[min(h, len(sizes) - 1)]
                net = self._ttp[min(h, len(self._ttp) - 1)]
                p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))
                ph = p_seg if h < hz["n_hz"] else 0.0                     # HZ: only the information horizon
                expected = np.empty((nb, nr))
                for r in range(nr):
                    times = np.concatenate([rtt + size[r] / step_rates[:, h], self._times,
                                            [rtt + size[r] / max(hz["rho"] * lvl, 1.0)]])          # HZ: outage atom
                    probs = np.concatenate([(1.0 - ph) * (1.0 - cfg.ttp_mix) * self._w, (1.0 - ph) * cfg.ttp_mix * p_ttp[r],
                                            [ph]])                                                   # HZ
                    stall = np.maximum(0.0, times[None, :] - start[:, None])
                    nxt = np.minimum(cap, np.maximum(0.0, start[:, None] - times[None, :]) + seg)
                    ni = np.clip(np.rint(nxt / cfg.buffer_grid_s).astype(int), 0, nb - 1)
                    expected[:, r] = ((self._q[r] - mu * stall + value[ni, r]) * probs[None, :]).sum(axis=1)
                q_val = expected[:, None, :] - switch[None, :, :]
                value = q_val.max(axis=2)
                if h == 0:
                    return np.asarray(q_val[b0, state.last_rung])
            raise AssertionError("horizon >= 1")
    RCABROutage.__name__ = f"{base.__name__}Outage"
    return RCABROutage


_CLS: dict[type, type] = {}


def attach_planner(pol: Any, head: Any, rho: float = 0.1, n_hz: int = 2) -> Any:
    """Turn a built RC-ABR 9/10 policy (``specs13.build`` of an ML spec) into its outage-planner twin, in place.  The
    policy's networks, prices and fetch rule are untouched; no repository file changes."""
    base = type(pol)
    if base not in _CLS:
        _CLS[base] = _planner_class(base)
    pol.__class__ = _CLS[base]
    pol._hz = {"head": head, "rho": float(rho), "n_hz": int(n_hz)}
    pol.p_out_last = 0.0
    return pol


# ------------------------------------------------------------------------------------------------ trigger entry
def hazard_multiplier(p_out: float, p_ref: float, gamma: float, lo: float, hi: float) -> float:
    """Threshold multiplier (p_ref / p_out)^gamma clipped to [lo, hi]: > 1 (fewer abandonments) when an outage is unlikely,
    < 1 (earlier abandonment) when it is likely."""
    return float(min(hi, max(lo, (p_ref / max(p_out, P_FLOOR)) ** gamma)))


def fetch_learned11_hz(policy: Any, net: Any, base_threshold: float, head: Any, p_ref: float, gamma: float, lo: float,
                       hi: float, margin_s: float = 0.0, fill: float = 0.5, guard_s: float = math.inf, min_k: float = 1.0,
                       steady_min_k: float = 1.0, persist: int = 1) -> Any:
    """``abandon11.fetch_learned11`` whose trigger threshold is scaled, per download, by the hazard multiplier.  The
    steady-rate test is untouched.  p_out comes from the planner entry when attached (same decision), else from the head."""
    from abr.eval.abandon11 import fetch_learned11

    def rule(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float, playing: bool,
             wrap: bool) -> Any:
        p = getattr(policy, "p_out_last", None) if getattr(policy, "_hz", None) else None
        if p is None:
            h = policy._hist
            p = head.prob(hazard_inputs(h.sizes_kbit, h.dls_s, h.rtts_ms)[0])
        policy.mult_last = hazard_multiplier(p, p_ref, gamma, lo, hi)
        inner = fetch_learned11(policy, net, base_threshold * policy.mult_last, margin_s, fill, guard_s, min_k,
                                steady_min_k, persist)
        return inner(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
    return rule


def make_learned11_hz(Base: type) -> type:
    """Stepwise twin for the real player (``abandon11.Learned11``'s protocol): threshold scaled at ``start``."""
    class Learned11Hz(Base):                                              # type: ignore[misc, valid-type]
        def configure(self, head: Any, p_ref: float, gamma: float, lo: float, hi: float) -> Learned11Hz:
            self._hzc = (head, p_ref, gamma, lo, hi)
            self._thr0 = self.threshold
            return self

        def start(self, rung: int, sizes: Any, seg_s: float, buffer_s: float, playing: bool) -> None:
            head, p_ref, gamma, lo, hi = self._hzc
            h = self.policy._hist
            p = getattr(self.policy, "p_out_last", None) or head.prob(hazard_inputs(h.sizes_kbit, h.dls_s, h.rtts_ms)[0])
            self.threshold = self._thr0 * hazard_multiplier(p, p_ref, gamma, lo, hi)
            super().start(rung, sizes, seg_s, buffer_s, playing)
    return Learned11Hz


# ------------------------------------------------------------------------------------------------------ bounds
def fetch_foresight(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float,
                    playing: bool, wrap: bool) -> Any:
    """BOUND (reads the trace's future): perfect outage foresight AT THE REQUEST.  If the planned rung's download would
    outlast the buffer, request instead the highest lower rung that arrives within it (else the lowest) - no abandonment,
    no lost second, no stale bytes.  The ceiling of every hazard entry that acts on the planner's choice."""
    from abr.eval.abandon import Fetch, _deliver
    end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
    if rung == 0 or not playing or end - t0 <= buffer_s:
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    r, e, c = rung, end, capped
    for r in range(rung - 1, -1, -1):
        e, _, c = _deliver(trace, t0, sizes[r], rtt_s, wrap)
        if e - t0 <= buffer_s:
            break
    return Fetch(r, e - t0, e - t0, False, 0.0, c)


class Floor:
    """Always the lowest rung (the stall floor: outages no rung survives)."""

    name = "floor"
    fetch_rule = None

    def reset(self) -> None:
        pass

    def decide(self, state: Any) -> int:  # noqa: ARG002
        return 0
