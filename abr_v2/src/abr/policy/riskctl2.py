"""RC-ABR v2: state-conditional risk allocation, certified by conformal risk control along one direction.

v1 (riskctl.RiskControlledMPC) starts every session at one risk level z0 for every situation. On the real
scenarios offline calibration put z0 at the top quantile, and within a 4-minute session the online update
moves too little to change a decision, so the risk control did not act per session. The stalls that did
happen were concentrated: on validation 27% of the segments after a stall and 33% of the segments at a
low buffer stalled, against 1.3% overall (evidence/real10/DEVELOPMENT.md, d3).

v2 spends the stall budget where it is cheapest in QoE:

1. **Cells.** Every decision falls in exactly one cell of a partition of the causally observed player state
   (CELL_NAMES, by priority: after a stall, low buffer, volatile link, low level, calm). Each cell has its
   own risk level z_c, so the planner can be cautious right after a stall and bolder on a calm link from the
   first segment of a session.
2. **Learned allocation.** The start levels o_c are chosen on TRAINING windows to maximise mean QoE subject
   to a stall share of at most alpha (coordinate search, scripts_real10_v2.allocate). The level scale
   extends above the top forecast quantile (z > Z_TOP: the 0.9 quantile scaled up by exp(Z_SHRINK (z -
   Z_TOP))), so a calm cell can be given more risk than any forecast quantile allows.
3. **Certificate along one direction.** The allocation is a vector, the controller is closed loop (a level
   in one cell changes which cells are visited), and multi-parameter calibration on 73 validation windows
   has little power. The start levels are therefore certified as z0_c(lam) = clip(o_c + lam), a ONE
   dimensional family; conformal risk control (Angelopoulos et al.) on validation sessions picks the largest
   shift lam whose bound (n R_max(lam) + 1) / (n + 1) is at most alpha, R_max being the running maximum of
   the mean session stall share (which makes the loss monotone in lam, as CRC requires). Under
   exchangeability of validation and test sessions, the expected stall share of a new session is at most
   alpha. v1 is the special case o_c = const.
4. **Online, per cell and global.** Each cell's level is updated on its own segments, z_c <- clip(z_c +
   eta_c (alpha - loss)); a global level z, started at max_c z0_c, is updated on every segment; the action
   uses min(z, z_c). For ANY loss sequence the realised stall share of the segments of cell c obeys

       share_c <= alpha + (z0_c - Z_MIN) / (eta_c T_c) + F_c / T_c

   and globally share <= alpha + (z0 - Z_MIN) / (eta T) + F / T, F counting stalls at a level within one
   step of Z_MIN (the same telescoping argument as v1; clipping at the top only lowers a level).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import LadderConfig
from abr.policy.base import State
from abr.policy.lookahead import causal_features
from abr.policy.riskctl import CUM_GRID_S, TAUS, Z_MIN, Z_SHRINK, CapacityPredictor, RiskConfig, RiskControlledMPC

CELL_NAMES = ("after_stall", "low_buffer", "volatile", "low_level", "calm")
Z_TOP = float(len(TAUS) - 1)      # the top forecast quantile (tau 0.9); levels above extrapolate upward


def cell_of(level_kbps: float, spread: float, buffer_s: float, recent_stall: bool) -> str:
    """The one cell a decision belongs to (the v1 regimes, made a partition by priority)."""
    if recent_stall:
        return "after_stall"
    if buffer_s < 6.0:
        return "low_buffer"
    if spread > 0.5:
        return "volatile"
    if level_kbps < 1000.0:
        return "low_level"
    return "calm"


@dataclass(frozen=True)
class CellRiskConfig(RiskConfig):
    """v1 settings plus the per-cell start levels and the extended level scale."""

    z0_cells: tuple[float, ...] = (14.0, 14.0, 14.0, 14.0, 14.0)   # in CELL_NAMES order
    z_max: float = Z_TOP              # highest level any cell may reach (online clip and start)
    cells: bool = True                # False: one level for every cell (v1 behaviour with z0 = max z0_cells)
    # online recalibration of the forecast (0: off): one additive log offset per forecast quantile level,
    # updated by quantile tracking on the realised throughput of every downloaded segment
    recal_eta: float = 0.0
    # gate (0: apply the offsets from the first segment). Otherwise the offsets are tracked all the time but
    # the planner uses them only after a test martingale on the forecast's PIT rejects calibration at level
    # recal_gate (Ville's inequality: a calibrated forecaster triggers it with probability <= recal_gate)
    recal_gate: float = 0.0
    recal_bet: float = 1.5
    recal_carry: bool = False         # with carry_z: keep the offsets and the test across sessions too


class CellRiskMPC(RiskControlledMPC):
    """The v1 planner with a risk level per cell of the player state."""

    def __init__(self, predictor: CapacityPredictor, ladder: LadderConfig, cfg: CellRiskConfig | None = None,
                 name: str = "rcabr_v2") -> None:
        cfg = cfg or CellRiskConfig()
        if len(cfg.z0_cells) != len(CELL_NAMES):
            raise ValueError("z0_cells needs one level per cell")
        z0 = min(cfg.z_max, max(cfg.z0_cells))
        super().__init__(predictor, ladder, _with_z0(cfg, z0), name=name)
        self._zmax = float(cfg.z_max)

    def reset(self) -> None:
        """Start a session at the allocated cell levels (or where the client's last session left them)."""
        cfg: CellRiskConfig = self.cfg     # type: ignore[assignment]
        super().reset()
        if not (cfg.carry_z and hasattr(self, "zc")):
            self.zc = {c: float(min(cfg.z_max, max(Z_MIN, z))) for c, z in zip(CELL_NAMES, cfg.z0_cells,
                                                                                  strict=True)}
        self.cell_losses: dict[str, list[float]] = {c: [] for c in CELL_NAMES}
        self.cell_floor: dict[str, int] = {c: 0 for c in CELL_NAMES}
        self._cell_pending: str | None = None
        carry_recal = cfg.carry_z and cfg.recal_carry
        if not (carry_recal and hasattr(self, "theta")):
            self.theta = np.zeros(len(TAUS))
        if not (carry_recal and hasattr(self, "log_e")):
            self.log_e = np.zeros(2)            # the two one-sided betting martingales (PIT too high / too low)
            self.recal_on = cfg.recal_gate <= 0
        self._recal_pending: tuple[NDArray[Any], float, float, float] | None = None
        self.recal_hits: list[NDArray[Any]] = []
        self.recal_pit: list[float] = []
        self.recal_trigger: int | None = 0 if self.recal_on else None

    def _recal_update(self, state: State) -> None:
        """Quantile tracking of every forecast level on the segment just downloaded.

        The forecaster predicts link CAPACITY (the trace bandwidth) relative to the level, while the player
        measures goodput, size / (RTT + transfer). The realised outcome is therefore the capacity seen by the
        transfer, y = log(size / (download time - RTT) / level); the forecast of it is each quantile row of
        the (offset) table at the horizon equal to the realised download time.
        theta_i <- theta_i - eta (1{y <= q_i} - tau_i), the update of Gibbs and Candes (2021) per level, whose
        long-run miscoverage at each level is at most (max |theta_i| + eta) / (eta T) for any sequence.

        Gate: the PIT u of y under the RAW forecast feeds two betting martingales,
        E+ = prod(1 + b (u - 1/2)) and E- = prod(1 - b (u - 1/2)), b < 2. If E[u_t | past] = 1/2 (the
        forecaster is calibrated in the mean), each is a nonnegative martingale and, by Ville's inequality,
        P(max(E+, E-) ever reaches 2 / delta) <= delta. Reaching it switches the offsets on.
        """
        pend = self._recal_pending
        self._recal_pending = None
        if pend is None or not state.throughput_history_kbps:
            return
        raw, lvl, size, rtt_s = pend
        cfg: CellRiskConfig = self.cfg     # type: ignore[assignment]
        tp = max(float(state.throughput_history_kbps[-1]), 1e-9)
        dl = size / tp
        cap = size / max(dl - rtt_s, 0.05 * dl)
        d = min(max(dl, float(CUM_GRID_S[0])), float(CUM_GRID_S[-1]))
        y = math.log(cap / lvl)
        q_raw = np.asarray([np.interp(d, CUM_GRID_S, row) for row in raw])
        q = np.sort(q_raw + self.theta)
        hit = (y <= q).astype(np.float64)
        self.recal_hits.append(hit)
        self.theta = self.theta - cfg.recal_eta * (hit - TAUS)
        u = pit(y, q_raw)
        self.recal_pit.append(u)
        if not self.recal_on:
            b = cfg.recal_bet
            self.log_e += np.log1p(np.asarray([b, -b]) * (u - 0.5))
            if self.log_e.max() >= math.log(2.0 / cfg.recal_gate):
                self.recal_on = True
                self.recal_trigger = len(self.recal_pit)

    def _observe(self, state: State) -> None:
        """v1's scoring of the previous segment and global update, then the update of that segment's cell."""
        cfg: CellRiskConfig = self.cfg     # type: ignore[assignment]
        if cfg.recal_eta > 0:
            self._recal_update(state)
        cell = self._cell_pending
        n_before = len(self.losses)
        super()._observe(state)
        if cell is None or len(self.losses) == n_before:
            return
        self._cell_pending = None
        loss = self.losses[-1]
        self.cell_losses[cell].append(loss)
        if loss and self.zc[cell] < Z_MIN + self._eta_g:
            self.cell_floor[cell] += 1
        if self.cfg.online:
            self.zc[cell] = min(self._zmax, max(Z_MIN, self.zc[cell] + self._eta_g * (self.cfg.alpha - loss)))

    def _table_at(self, table: NDArray[Any], z: float) -> NDArray[Any]:
        """v1's interpolation, extended above the top quantile by the same geometric step as below 0."""
        if z > Z_TOP:
            return np.asarray(table[-1] + Z_SHRINK * (z - Z_TOP))
        return super()._table_at(table, z)

    def decide(self, state: State) -> int:
        """Choose the rung with the level min(global, this cell's level)."""
        cfg: CellRiskConfig = self.cfg     # type: ignore[assignment]
        self._observe(state)
        self._rtts.append(state.rtt_ms)
        hist = [x for x in state.throughput_history_kbps if x > 0]
        seg_index = self._seg_index
        self._seg_index += 1
        cell: str | None = None
        z_eff = self.z
        if not hist:
            rung = 0
        else:
            feats, lvl = causal_features(hist, self._rtts, self._pred.use_rtt)
            recent = any(self.losses[-3:]) if self.losses else False
            spread = float(np.std(np.log(np.maximum(hist[-5:], 1.0) / lvl)))
            cell = cell_of(lvl, spread, state.buffer_s, bool(recent))
            if cfg.cells:
                z_eff = min(self.z, self.zc[cell])
            table = self._pred(feats, hist, lvl) + math.log(cfg.pred_scale)
            raw = table
            if cfg.recal_eta > 0 and self.recal_on:
                table = np.sort(table + self.theta[:, None], axis=0)
            row = self._table_at(table, z_eff)
            if cfg.mode == "chance":
                rung = self._plan_chance(np.exp(table) * lvl, np.exp(row) * lvl, state, seg_index)
            else:
                rung = self._plan(np.exp(row) * lvl, state, seg_index)
        self.z_trace.append(z_eff)
        size = float(self._sizes[rung, seg_index % self._sizes.shape[1]])
        self._pending = (size, state.buffer_s, state.playing, ())
        self._cell_pending = cell if cfg.cells else None
        if cfg.recal_eta > 0 and hist:
            self._recal_pending = (raw, lvl, size, state.rtt_ms / 1000.0)
        return rung


def pit(y: float, q: NDArray[Any]) -> float:
    """Probability integral transform of y under the quantile column q (levels TAUS, sorted), in [0, 1].

    Linear between the forecast quantiles; the mass outside them sits at its midpoint (TAUS[0] / 2 below,
    (TAUS[-1] + 1) / 2 above), so a calibrated forecaster gives E[u] = 1/2 up to the interpolation.
    """
    q = np.sort(q)
    if y < q[0]:
        return float(TAUS[0] / 2)
    if y > q[-1]:
        return float((TAUS[-1] + 1) / 2)
    return float(np.interp(y, q, TAUS))


def _with_z0(cfg: CellRiskConfig, z0: float) -> CellRiskConfig:
    from dataclasses import replace
    return replace(cfg, z0=z0, regimes=False)


def shifted(o: tuple[float, ...], lam: float, z_max: float) -> tuple[float, ...]:
    """The certified family z0_c(lam) = clip(o_c + lam, Z_MIN, z_max)."""
    return tuple(float(min(z_max, max(Z_MIN, x + lam))) for x in o)


def cell_bounds(pol: CellRiskMPC) -> dict[str, dict[str, float]]:
    """Realised stall share and its deterministic bound for each cell of one controller's history."""
    cfg: CellRiskConfig = pol.cfg     # type: ignore[assignment]
    out = {}
    for c, z0 in zip(CELL_NAMES, cfg.z0_cells, strict=True):
        ls = pol.cell_losses[c]
        if not ls:
            continue
        n = len(ls)
        z0c = min(cfg.z_max, max(Z_MIN, z0))
        out[c] = {"segments": n, "stall_share": float(np.mean(ls)),
                  "bound": cfg.alpha + (z0c - Z_MIN) / (pol._eta_g * n) + pol.cell_floor[c] / n}
    return out
