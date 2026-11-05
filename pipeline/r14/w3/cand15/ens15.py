"""R14 X1 lever (A): ensemble capacity forecaster over the pick's five independently trained forecaster instances (ml_s0..ml_s4,
pipeline/p8_models/rc8_g8c_s{k}.pt).  Development only.

Each instance returns (15 taus, 12 horizons) log relative capacity quantiles; each table is sorted along the tau axis first (as every consumer does).
  mode "q": quantile averaging in capacity space   table = log( mean_k exp(table_k) )      (Vincentization of the capacity quantile functions)
  mode "l": averaging in log-capacity space          table = mean_k table_k                  (Vincentization of the log-capacity quantile functions)
Both are monotone in tau (a mean of monotone functions).  The level (features6) is common to all instances, so averaging relative tables is exact.
With an ensemble every ML 'seed' runs the same forecaster: the imod rule (instance i mod 5) collapses to one model where the forecaster is the only
per-instance component the policy uses (srch + ab_rule never: true for the pick; checked by run_ens's seed-equality check)."""
from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np

MODES = ("q", "l")
_NETS: list[Any] | None = None


def instance_forecasters() -> list[Any]:
    """The five instances' raw forecaster callables (feats -> (taus, horizons)), built once per process from the frozen sw15 specs."""
    global _NETS
    if _NETS is None:
        import os
        if os.environ.get("R15_FC_DIR"):                      # W3 learning-curve switch: the 5 instances retrained on a clean data subset
            from abr.training.capacity6 import as_forecaster, load
            _NETS = [as_forecaster(load(str(Path(os.environ["R15_FC_DIR"]) / f"rc8_lc_s{k}.pt"))[0]) for k in range(5)]
        else:
            import candidate15 as C15
            import candidate14 as CAND14
            _NETS = [CAND14.build(f"ml_s{k}", C15.BASE_VARIANT, C15.BASE_SHARED).policy._fc for k in range(5)]
    return _NETS


def combine(tables: list[np.ndarray], mode: str) -> np.ndarray:
    s = np.stack([np.sort(np.asarray(t, float), axis=0) for t in tables])
    if mode == "l":
        return s.mean(axis=0)
    if mode == "q":
        m = s.max(axis=0)
        return m + np.log(np.exp(s - m).mean(axis=0))
    raise ValueError(mode)


class Ensemble:
    def __init__(self, mode: str) -> None:
        if mode not in MODES:
            raise ValueError(f"fc_ens mode {mode!r}")
        self.mode = mode
        self.nets = instance_forecasters()

    def __call__(self, feats: Any) -> np.ndarray:
        return combine([f(feats) for f in self.nets], self.mode).astype(np.float32)
