"""The lean neural policy: model choice constrained by the certified safety layer.

This replaces the v1 3032-line, 1783-line-``decide()`` gate stack. The decision is:
1. compute the certified-safe rung set (safety first);
2. if no model or no features, take the highest safe rung (greedy is in-set optimal, per the U2 result);
3. otherwise mask the actor logits to the safe set and take the argmax;
4. apply a stall-risk veto (step down within the safe set if the chosen rung's calibrated stall risk is
   high) and a smoothness up-cap;
5. on ANY inference error, fall back to the highest safe rung.
There is no per-trace tuning and no hand-gate stack.

Certificate input (the LCB): by default the classical split-conformal bound carried in the State. When the
model provides a learned lower-quantile throughput head (predictor dim 4, pinball-trained at tau = delta),
the policy conformalizes it ONLINE with the same residual-quantile machinery as the classical bound
(collect the head's over-prediction residuals within the session, subtract their (1 - delta) quantile) and
feeds THAT to the certificate. The lemma is unchanged: if realized throughput stays at or above the LCB the
certified trajectory dominates; only the point predictor got smarter (precursor-aware). Before the online
residuals calibrate, the policy falls back to the classical bound; a model without the quantile head (older
checkpoints) always uses the classical bound.

Cold start: before any download completes the classical LCB is zero although the player already has the
manifest-level bandwidth estimate that the classical controllers consume on their first decision. For
parity the policy uses ``throughput_kbps * (1 - delta)`` as the provisional bound until the conformal
estimator calibrates.
"""

from __future__ import annotations

from collections import deque

import numpy as np
import numpy.typing as npt
import torch

from abr.config import LadderConfig, PolicyConfig
from abr.model.network import ABRNetwork
from abr.policy.base import State
from abr.policy.conformal import conformal_margin, min_calibration
from abr.policy.lcb import ConformalLCB
from abr.policy.safety import certified_safe_set

FloatArray = npt.NDArray[np.float32]

_QLCB_SCALE = 10000.0    # kbps normalization of the quantile dims (matches training/dataset.py)
# Online residuals required before the learned bound is trusted. Derived from delta at
# construction, not fixed: at delta = 0.2 a (1 - delta) conformal quantile does not exist
# below 4 residuals, so a fixed 3 produced a bound with no finite-sample meaning.
_RESID_WINDOW = 50
# multi-quantile head layout (9-dim predictor): dims 4/5/6 are the tau = 0.1/0.2/0.3 lower quantiles;
# a legacy 7-dim head carries a single tau = 0.2 quantile at dim 4
_TAU_DIMS_9: tuple[tuple[float, int], ...] = ((0.10, 4), (0.20, 5), (0.30, 6))


def _quantile_dim(predictor_dims: int, delta: float) -> int | None:
    """The predictor dim whose training tau is nearest the deployed delta (None if no quantile head)."""
    if predictor_dims >= 9:
        return min(_TAU_DIMS_9, key=lambda td: abs(td[0] - delta))[1]
    if predictor_dims == 7:
        return 4
    return None


class NeuralPolicy:
    """Model-driven rung choice, constrained to the certified-safe set."""

    def __init__(
        self,
        model: ABRNetwork | None,
        ladder: LadderConfig,
        policy: PolicyConfig,
        name: str = "neural",
    ) -> None:
        """Wrap a (possibly None) network with the ladder and policy config."""
        self._model = model.eval() if model is not None else None
        self._ladder = ladder
        self._policy = policy
        self._name = name
        self._q_resid: deque[float] = deque(maxlen=int(getattr(policy, "resid_window", _RESID_WINDOW)))
        self._min_calib = min_calibration(policy.bound_delta)
        # the policy-owned classical bound (bound_mode "own" / "union")
        self._own = ConformalLCB(policy.bound_delta)
        self._own_seen = 0
        self._last_q: float | None = None
        self.last_safe: list[int] = [0]  # the safe set of the most recent decision (for tests/debugging)

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """Clear per-session state (the online conformal residuals of the learned bound)."""
        self._q_resid.clear()
        self._last_q = None
        self.last_safe = [0]
        self._own.reset()
        self._own_seen = 0

    def _own_lcb(self, state: State) -> float:
        """The classical conformal bound, maintained by the policy from its own history.

        decide() runs exactly once per downloaded segment, in the simulator and in the player,
        and every call after the first carries one new measured throughput as the last entry
        of its history. Ingesting exactly that entry feeds this bound what the simulator feeds
        its own, so in the simulator the two agree; in the browser, which has no such bound,
        this is the only way to run the same certificate. (The history is a sliding window,
        so its length cannot be used to count new entries once it saturates.)
        """
        hist = state.throughput_history_kbps
        if hist:
            self._own.update(hist[-1])
            self._own_seen += 1
        v = self._own.lcb()
        if v > 0.0:
            return v
        if state.throughput_kbps > 0.0:
            return state.throughput_kbps * (1.0 - self._policy.bound_delta)
        return 0.0

    def _classical_lcb(self, state: State) -> float:
        """The classical bound, with the manifest-prior fallback before conformal calibration."""
        if state.lcb_kbps > 0.0:
            return state.lcb_kbps
        if state.throughput_kbps > 0.0:
            return state.throughput_kbps * (1.0 - self._policy.step_delta)
        return 0.0

    def _learned_lcb(self, q_raw_kbps: float, measured_kbps: float) -> float | None:
        """Online-conformalized learned bound; None until enough residuals accumulate.

        Standard split-conformal form: subtract the (1 - delta) empirical quantile of the RAW residuals.
        The quantile may be negative (the head under-predicting), in which case the correction RAISES the
        bound; clamping it at zero would silently forbid that direction and leave a systematically
        conservative head uncorrected (measured: a -1.6 QoE under-ride on wifi_home). Coverage is the same
        in both cases under exchangeability. The final bound is still floored at zero kbps.
        """
        if self._last_q is not None and measured_kbps > 0.0:
            self._q_resid.append(self._last_q - measured_kbps)
        self._last_q = q_raw_kbps
        if len(self._q_resid) < self._min_calib:
            return None
        margin = conformal_margin(list(self._q_resid), self._policy.bound_delta)
        if margin is None:
            return None
        return max(0.0, q_raw_kbps - margin)

    def _safe_set(self, state: State, lcb_kbps: float) -> list[int]:
        return certified_safe_set(state.buffer_s, lcb_kbps, state.rtt_ms, self._ladder, self._policy,
                                  state.playing)

    def decide(self, state: State) -> int:
        """Choose a rung: model argmax within the certified-safe set, with veto, cap, and fallback."""
        mode = getattr(self._policy, "bound_mode", "sim")
        cls_lcb = self._classical_lcb(state) if mode == "sim" else self._own_lcb(state)
        classical = self._safe_set(state, cls_lcb)
        top_safe = classical[-1]
        self.last_safe = classical
        try:
            cold = not state.throughput_history_kbps
            if (self._model is None or state.features is None
                    or (cold and not getattr(self._policy, "cold_start_model", False))):
                return self._smooth_cap(top_safe, state.last_rung, classical, state.playing)
            # Input validation at the boundary: a malformed feature width segfaults torch's LSTM at the
            # C level (uncatchable), so reject it in Python and fall back to the certified-safe rung.
            feats = state.features
            if feats.ndim != 2 or feats.shape[1] != self._model.n_features:
                return self._smooth_cap(top_safe, state.last_rung, classical, state.playing)
            with torch.no_grad():
                x = torch.from_numpy(np.ascontiguousarray(state.features)).unsqueeze(0).float()
                out = self._model(x)
                logits = out.actor_logits.squeeze(0).numpy()
                stall_risk = out.stall_risk.squeeze(0).numpy()
                predictor = out.predictor.squeeze(0).numpy()
            safe = classical
            qdim = _quantile_dim(self._model.predictor_dims, self._policy.bound_delta)
            if qdim is not None:
                q_raw = float(predictor[qdim]) * _QLCB_SCALE
                learned = self._learned_lcb(q_raw, state.throughput_kbps)
                if learned is not None:
                    safe = self._safe_set(state, max(cls_lcb, learned) if mode == "union" else learned)
            self.last_safe = safe
            chosen = self._argmax_in_set(logits, safe)
            chosen = self._stall_veto(chosen, stall_risk, safe)
            return self._smooth_cap(chosen, state.last_rung, safe, state.playing)
        except Exception:
            # never crash a live player: the safe greedy rung is always a legal, certified choice
            self.last_safe = classical
            return top_safe

    @staticmethod
    def _argmax_in_set(logits: FloatArray, safe: list[int]) -> int:
        """Argmax over the actor logits restricted to the safe set."""
        best = safe[0]
        best_val = -np.inf
        for r in safe:
            if logits[r] > best_val:
                best_val, best = float(logits[r]), r
        return best

    def _stall_veto(self, chosen: int, stall_risk: FloatArray, safe: list[int]) -> int:
        """Step down to the highest safe rung whose calibrated stall risk is acceptable."""
        thr = self._policy.stall_veto_threshold
        r = chosen
        while r > safe[0] and stall_risk[r] > thr:
            lower = [s for s in safe if s < r]
            if not lower:
                break
            r = lower[-1]
        return r

    def _smooth_cap(self, chosen: int, last_rung: int, safe: list[int], playing: bool = True) -> int:
        """Cap upward jumps to max_up (down moves are unrestricted for safety).

        The cap is EXEMPT during the startup fill: for a monotone climb the scorer's total switch penalty
        telescopes to ``q_final - q_start`` regardless of step size, quality is strictly higher the earlier
        the top rung is reached, and the phase-aware certificate guarantees the fill is stall-free. So
        capping the startup climb is provably pure loss under the committed metric; mid-session the cap
        stays (it protects against oscillation, where the telescoping argument does not apply).
        """
        if not playing:
            return chosen
        if chosen > last_rung + self._policy.max_up:
            capped = last_rung + self._policy.max_up
            allowed = [s for s in safe if s <= capped]
            return allowed[-1] if allowed else safe[0]
        return chosen
