"""Risk-controlled predictive ABR: a learned capacity forecaster in MPC, held to a stall budget online.

Idea. FC-ABR's certificate subtracts a split-conformal margin from a throughput forecast. Split conformal
assumes the residuals to come look like the residuals seen, which is exactly what a fade breaks, and the
certificate-only controller collapses on the hard scenarios. Here the conservativeness of the forecast is
instead steered by the realised stall loss itself, with the update of online conformal risk control
(the adaptive conformal inference update of Gibbs and Candes, 2021, applied to a decision loss):

    z_{t+1} = clip(z_t + eta * (alpha - loss_t), Z_MIN, z_max)

where z indexes the quantile of the forecast the planner trusts (low z = pessimistic) and loss_t is 1 when
segment t stalled. Without any distributional assumption the running stall frequency obeys

    (1/T) sum_t loss_t <= alpha + (z_0 - Z_MIN) / (eta * T) + (stalls while z was within eta of Z_MIN) / T

(telescoping: z_T - z_0 = eta * sum_t (alpha - loss_t) - (clip removals at the top) + (clip additions at
the bottom), with z_T >= Z_MIN; a bottom clip adds at most eta and happens only on a stall at Z_MIN). The
last term is the honest weak point: stalls the most cautious plan could not avoid are not controlled.

The learned part (QuantileCapacityNet) maps the causal features of lookahead.causal_features (goodput
ratios and the RTT queue precursor) to quantiles of the cumulative capacity the link will deliver over the
next 1..32 seconds, relative to the current level. The planner solves a horizon-H MPC on the faithful QoE
with the capacity curve at the quantile z selects.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Protocol

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.base import State
from abr.policy.lookahead import causal_features

CUM_GRID_S = np.asarray([1, 2, 3, 4, 6, 8, 12, 16, 24, 32], dtype=np.float64)
Z_MIN = -12.0          # lowest risk level: the 1% forecast quantile scaled by exp(Z_SHRINK * Z_MIN) = 0.05
Z_SHRINK = 0.25
TAUS = np.asarray([0.01, 0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])


def capacity_targets(fut: NDArray[Any]) -> NDArray[Any]:
    """Log of the mean relative capacity over [0, s) for each s in CUM_GRID_S, from per-second futures."""
    cum = np.cumsum(np.maximum(fut, 1e-3), axis=1)
    idx = CUM_GRID_S.astype(np.int64) - 1
    return np.asarray(np.log(cum[:, idx] / CUM_GRID_S), dtype=np.float32)


class CapacityPredictor(Protocol):
    """Maps a decision's causal inputs to (len(TAUS), len(CUM_GRID_S)) log relative mean capacities."""

    use_rtt: bool

    def __call__(self, feats: NDArray[Any], hist: list[float], lvl: float) -> NDArray[Any]:
        """Quantile table, rows non-decreasing in tau."""
        ...


class NetPredictor:
    """The learned forecaster (training.capacity.QuantileCapacityNet)."""

    def __init__(self, net: Any, use_rtt: bool = True) -> None:
        import torch
        self._torch = torch
        self.net = net.eval()
        self.use_rtt = use_rtt

    def __call__(self, feats: NDArray[Any], hist: list[float], lvl: float) -> NDArray[Any]:
        """Quantile table from the network, sorted to remove quantile crossing."""
        with self._torch.no_grad():
            out = self.net(self._torch.as_tensor(feats[None, :], dtype=self._torch.float32))[0].numpy()
        return np.sort(out.reshape(len(TAUS), len(CUM_GRID_S)), axis=0)


class EmpiricalPredictor:
    """Classical ablation: the quantiles of the last ``window`` goodputs, flat over the horizon."""

    use_rtt = False

    def __init__(self, window: int = 8) -> None:
        self.window = window

    def __call__(self, feats: NDArray[Any], hist: list[float], lvl: float) -> NDArray[Any]:
        """Same table shape, every horizon given the empirical goodput quantile."""
        h = np.log(np.maximum(np.asarray(hist[-self.window:], dtype=np.float64), 1.0) / lvl)
        q = np.quantile(h, TAUS)
        return np.repeat(q[:, None], len(CUM_GRID_S), axis=1)


@dataclass(frozen=True)
class RiskConfig:
    """Planner and risk-control settings (development data only)."""

    alpha: float = 0.03          # target share of played segments that stall
    eta: float = 0.5             # step of the online update, in quantile-index units
    z0: float = 6.0              # starting quantile index (into TAUS), from training calibration
    online: bool = True          # False: fixed z0 (the ablation without risk control)
    horizon: int = 5
    max_step: int = 2            # largest rung change per step inside a plan
    mu: float = 16.0
    terminal_w: float = 0.0      # value of the end buffer, Mb/s-seconds per second of buffer
    # "quantile": maximise QoE on the capacity curve at quantile z. "chance": maximise the QoE expected over
    # every forecast quantile, among plans that do not stall on the curve at quantile z (if none, the plan
    # with the least stall there): a chance-constrained MPC whose risk level z is the controlled knob
    mode: str = "quantile"
    stall_tol_s: float = 0.0     # "chance": stall on the z curve still counted as feasible
    carry_z: bool = False        # keep z across sessions (one client's stream) instead of restarting at z0
    pred_scale: float = 1.0      # stress tests only: multiply the forecast capacity (a miscalibrated model)
    # regime-conditional budgets: one level per causally detected network regime (REGIMES); the action
    # uses the most cautious level among the regimes active at the decision, and each regime's level is
    # updated only on its own segments, so the stall bound holds within every regime separately
    regimes: bool = False
    eta_regime: float | None = None   # step of the regime levels (None: eta); each regime's bound uses its own step


def scenario_weights(cfg: Any) -> NDArray[Any]:
    """Probability weight of each forecast quantile scenario (TAUS). With cfg.cvar_w > 0 (default 0: plain
    expectation), that share of the weight moves to the lower tail TAUS <= cfg.cvar_beta (CVaR blend)."""
    w = np.diff(np.concatenate([[0.0], (TAUS[1:] + TAUS[:-1]) / 2, [1.0]]))
    lam = float(getattr(cfg, "cvar_w", 0.0))
    if lam > 0:
        tail = w * (TAUS <= float(getattr(cfg, "cvar_beta", 0.25)))
        w = (1.0 - lam) * w + lam * tail / tail.sum()
    return w


# Regimes are read from what the player has observed before the decision, never from the future.
REGIME_NAMES = ("low_level", "volatile", "after_stall", "low_buffer")


def active_regimes(level_kbps: float, spread: float, buffer_s: float, recent_stall: bool) -> tuple[str, ...]:
    """The regimes a decision belongs to (they may overlap; the global budget always applies)."""
    out = []
    if level_kbps < 1000.0:
        out.append("low_level")
    if spread > 0.5:
        out.append("volatile")
    if recent_stall:
        out.append("after_stall")
    if buffer_s < 6.0:
        out.append("low_buffer")
    return tuple(out)


def _sequences(n_rungs: int, horizon: int, max_step: int) -> NDArray[Any]:
    seqs = [[r] for r in range(n_rungs)]
    for _ in range(horizon - 1):
        seqs = [s + [r] for s in seqs for r in range(n_rungs) if abs(r - s[-1]) <= max_step]
    return np.asarray(seqs, dtype=np.int64)


class RiskControlledMPC:
    """MPC over a quantile of the forecast capacity, the quantile steered by online risk control."""

    def __init__(self, predictor: CapacityPredictor, ladder: LadderConfig, cfg: RiskConfig | None = None,
                 name: str = "riskctl_ml") -> None:
        self._pred = predictor
        self._lad = ladder
        self.cfg = cfg or RiskConfig()
        self._name = name
        self._q = np.asarray(ladder.bitrates_kbps, dtype=np.float64) / 1000.0
        seg = ladder.segment_duration_s
        if ladder.real_sizes:
            self._sizes = np.asarray([list(r) for r in ladder.real_sizes], dtype=np.float64)
        else:
            self._sizes = (np.asarray(ladder.bitrates_kbps, dtype=np.float64) * seg)[:, None]
        self._seqs = _sequences(ladder.n_rungs, self.cfg.horizon, self.cfg.max_step)
        self._zmax = float(len(TAUS) - 1)
        self._eta_g = self.cfg.eta if self.cfg.eta_regime is None else self.cfg.eta_regime
        self.z_trace: list[float] = []
        self.reset()

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """Start a session at the calibrated quantile (or where the client's last session left it)."""
        if not (self.cfg.carry_z and hasattr(self, "z")):
            self.z = self.cfg.z0
        self._seg_index = 0
        self._rtts: list[float] = []
        self._pending: tuple[float, float, bool, tuple[str, ...]] | None = None
        self.losses: list[float] = []
        self.regime_losses: dict[str, list[float]] = {g: [] for g in REGIME_NAMES}
        # stalls that happened while a level was within eta of Z_MIN: the residual term of each bound
        self.floor_stalls: dict[str, int] = {g: 0 for g in ("global", *REGIME_NAMES)}
        if not (self.cfg.carry_z and hasattr(self, "zg")):
            self.zg = {g: self.cfg.z0 for g in REGIME_NAMES}

    def _observe(self, state: State) -> None:
        """Score the previous segment (did it stall?) from causal observations, then update z."""
        if self._pending is None or not state.throughput_history_kbps:
            return
        size, buf, playing, active = self._pending
        self._pending = None
        if not playing:
            return
        dl = size / max(state.throughput_history_kbps[-1], 1e-9)
        seg = self._lad.segment_duration_s
        wait = max(0.0, buf + seg - self._lad.buffer_cap_s) if REAL_TIME_PLAYBACK else 0.0
        loss = 1.0 if dl > (buf - wait) + 1e-6 else 0.0
        self.losses.append(loss)
        for g in active:
            self.regime_losses[g].append(loss)
        if loss:
            if self.z < Z_MIN + self.cfg.eta:
                self.floor_stalls["global"] += 1
            for g in active:
                if self.zg[g] < Z_MIN + self._eta_g:
                    self.floor_stalls[g] += 1
        if self.cfg.online:
            step = self.cfg.eta * (self.cfg.alpha - loss)
            self.z = min(self._zmax, max(Z_MIN, self.z + step))
            if self.cfg.regimes:
                step_g = self._eta_g * (self.cfg.alpha - loss)
                for g in active:
                    self.zg[g] = min(self._zmax, max(Z_MIN, self.zg[g] + step_g))

    def _table_at(self, table: NDArray[Any], z: float) -> NDArray[Any]:
        """Capacity row at fractional quantile index z (linear between neighbouring quantiles)."""
        if z < 0:
            # below the lowest forecast quantile the curve keeps shrinking geometrically, so the knob can
            # always reach a plan more cautious than any the forecaster alone would suggest
            return np.asarray(table[0] + Z_SHRINK * z)
        lo = int(math.floor(z))
        hi = min(lo + 1, len(TAUS) - 1)
        w = z - lo
        return np.asarray((1 - w) * table[lo] + w * table[hi])

    def decide(self, state: State) -> int:
        """Choose the rung for this segment."""
        self._observe(state)
        self._rtts.append(state.rtt_ms)
        hist = [x for x in state.throughput_history_kbps if x > 0]
        seg_index = self._seg_index
        self._seg_index += 1
        active: tuple[str, ...] = ()
        z_eff = self.z
        if not hist:
            rung = 0
        else:
            feats, lvl = causal_features(hist, self._rtts, self._pred.use_rtt)
            recent = any(self.losses[-3:]) if self.losses else False
            active = active_regimes(lvl, float(np.std(np.log(np.maximum(hist[-5:], 1.0) / lvl))),
                                    state.buffer_s, bool(recent))
            if self.cfg.regimes and active:
                z_eff = min([self.z] + [self.zg[g] for g in active])
            table = self._pred(feats, hist, lvl) + math.log(self.cfg.pred_scale)
            row = self._table_at(table, z_eff)
            if self.cfg.mode == "chance":
                rung = self._plan_chance(np.exp(table) * lvl, np.exp(row) * lvl, state, seg_index)
            else:
                rung = self._plan(np.exp(row) * lvl, state, seg_index)
        self.z_trace.append(z_eff)
        size = float(self._sizes[rung, seg_index % self._sizes.shape[1]])
        self._pending = (size, state.buffer_s, state.playing, active)
        return rung

    def _plan(self, mean_rate: NDArray[Any], state: State, seg_index: int) -> int:
        """Horizon-H search over rung sequences on the capacity curve C(s) = s * mean_rate(s)."""
        val, _ = self._rollout(mean_rate, state, seg_index)
        return int(self._seqs[int(np.argmax(val)), 0])

    def _plan_chance(self, rates: NDArray[Any], safe_rate: NDArray[Any], state: State, seg_index: int) -> int:
        """Expected QoE over the quantile scenarios, subject to no stall on the risk-level curve."""
        w = scenario_weights(self.cfg)
        ev = np.zeros(len(self._seqs))
        for wi, rate in zip(w, rates, strict=True):
            ev += wi * self._rollout(rate, state, seg_index)[0]
        _, stall = self._rollout(safe_rate, state, seg_index)
        excess = np.maximum(0.0, stall - self.cfg.stall_tol_s)
        ok = excess <= excess.min() + 1e-9
        return int(self._seqs[int(np.argmax(np.where(ok, ev, -np.inf))), 0])

    def _rollout(self, mean_rate: NDArray[Any], state: State, seg_index: int) -> tuple[NDArray[Any], NDArray[Any]]:
        """(QoE value, total stall s) of every sequence on the capacity curve C(s) = s * mean_rate(s)."""
        cfg, lad = self.cfg, self._lad
        s_grid = np.concatenate([[0.0], CUM_GRID_S])
        c_grid = np.concatenate([[0.0], np.maximum.accumulate(CUM_GRID_S * mean_rate)])
        tail_rate = max(float(mean_rate[-1]), 1.0)

        def cap(t: NDArray[Any]) -> NDArray[Any]:
            inside = np.interp(t, s_grid, c_grid)
            return np.where(t > s_grid[-1], c_grid[-1] + (t - s_grid[-1]) * tail_rate, inside)

        def inv(c: NDArray[Any]) -> NDArray[Any]:
            # strictly increasing guard for interp
            cg = c_grid + np.arange(len(c_grid)) * 1e-6
            inside = np.interp(c, cg, s_grid)
            return np.where(c > cg[-1], s_grid[-1] + (c - cg[-1]) / tail_rate, inside)

        seqs = self._seqs
        n = len(seqs)
        seg = lad.segment_duration_s
        rtt = state.rtt_ms / 1000.0
        t = np.zeros(n)
        buf = np.full(n, state.buffer_s)
        playing = np.full(n, state.playing)
        last_q = np.full(n, self._q[state.last_rung])
        val = np.zeros(n)
        tot_stall = np.zeros(n)
        for h in range(cfg.horizon):
            r = seqs[:, h]
            size = self._sizes[r, (seg_index + h) % self._sizes.shape[1]]
            if REAL_TIME_PLAYBACK:
                wait = np.where(playing, np.maximum(0.0, buf + seg - lad.buffer_cap_s), 0.0)
                t = t + wait
                buf = buf - wait
            start = t + rtt
            dl = inv(cap(start) + size) - t
            was_playing = playing
            stall = np.where(playing, np.maximum(0.0, dl - buf), dl)    # startup wait is priced too
            buf = np.where(playing, np.maximum(0.0, buf - dl) + seg, buf + seg)
            buf = np.minimum(buf, lad.buffer_cap_s)
            playing = playing | (buf >= lad.startup_buffer_s)
            q = self._q[r]
            switch = np.abs(q - last_q) if (h > 0 or seg_index > 0) else np.zeros(n)
            val += q - cfg.mu * stall - switch
            tot_stall += np.where(was_playing, stall, 0.0)
            last_q = q
            t = t + dl
        val += cfg.terminal_w * buf
        return val, tot_stall
