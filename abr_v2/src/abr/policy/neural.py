"""The lean neural policy: model choice constrained by the certified safety layer.

This replaces the v1 3032-line, 1783-line-``decide()`` gate stack. The decision is:
1. compute the certified-safe rung set (safety first);
2. if no model or no features, take the highest safe rung (greedy is in-set optimal, per the U2 result);
3. otherwise mask the actor logits to the safe set and take the argmax;
4. apply a stall-risk veto (step down within the safe set if the chosen rung's calibrated stall risk is
   high) and a smoothness up-cap;
5. on ANY inference error, fall back to the highest safe rung.
There is no per-trace tuning and no hand-gate stack.
"""

from __future__ import annotations

import numpy as np
import numpy.typing as npt
import torch

from abr.config import LadderConfig, PolicyConfig
from abr.model.network import ABRNetwork
from abr.policy.base import State
from abr.policy.safety import certified_safe_set

FloatArray = npt.NDArray[np.float32]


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

    @property
    def name(self) -> str:
        """Controller name."""
        return self._name

    def reset(self) -> None:
        """No cross-segment state to reset (the feature window lives in the harness's extractor)."""

    def _safe_set(self, state: State) -> list[int]:
        return certified_safe_set(state.buffer_s, state.lcb_kbps, state.rtt_ms, self._ladder, self._policy)

    def decide(self, state: State) -> int:
        """Choose a rung: model argmax within the certified-safe set, with veto, cap, and fallback."""
        safe = self._safe_set(state)
        top_safe = safe[-1]
        try:
            if self._model is None or state.features is None:
                return self._smooth_cap(top_safe, state.last_rung, safe)
            # Input validation at the boundary: a malformed feature width segfaults torch's LSTM at the
            # C level (uncatchable), so reject it in Python and fall back to the certified-safe rung.
            feats = state.features
            if feats.ndim != 2 or feats.shape[1] != self._model.n_features:
                return self._smooth_cap(top_safe, state.last_rung, safe)
            with torch.no_grad():
                x = torch.from_numpy(np.ascontiguousarray(state.features)).unsqueeze(0).float()
                out = self._model(x)
                logits = out.actor_logits.squeeze(0).numpy()
                stall_risk = out.stall_risk.squeeze(0).numpy()
            chosen = self._argmax_in_set(logits, safe)
            chosen = self._stall_veto(chosen, stall_risk, safe)
            return self._smooth_cap(chosen, state.last_rung, safe)
        except Exception:
            # never crash a live player: the safe greedy rung is always a legal, certified choice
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

    def _smooth_cap(self, chosen: int, last_rung: int, safe: list[int]) -> int:
        """Cap upward jumps to max_up (down moves are unrestricted for safety)."""
        if chosen > last_rung + self._policy.max_up:
            capped = last_rung + self._policy.max_up
            allowed = [s for s in safe if s <= capped]
            return allowed[-1] if allowed else safe[0]
        return chosen
