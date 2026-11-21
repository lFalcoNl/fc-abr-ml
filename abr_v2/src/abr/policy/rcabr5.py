"""RC-ABR with a tunable stall-safety quantile (loop iteration 3; abr.policy.rcabr stays untouched under PREREG4.lock).

RC-ABR 5 plans on the expected QoE over the forecast quantile scenarios, among rung sequences that do not stall on the
capacity curve at quantile index z of the forecaster's TAUS grid. In c2 the online risk control is off (eta ~ 0), so z is
the constant Z0 = 5 (the 10% quantile) for the whole session, and the constant was never tuned. A larger z0 relaxes the
constraint (more bitrate, more stall risk), a smaller one tightens it. ``RCABR5`` is RCABR with the starting (and, with
eta ~ 0, constant) index z0 as a setting; z0 = Z0 reproduces RCABR exactly.
"""

from __future__ import annotations

from abr.config import LadderConfig
from abr.policy.rcabr import RCABR, Predictor, RCABRConfig, Z0


class RCABR5(RCABR):
    """RCABR started at the quantile index ``z0`` instead of Z0."""

    def __init__(self, predictor: Predictor, ladder: LadderConfig, cfg: RCABRConfig, z0: float = Z0,
                 name: str = "rcabr5", use_rtt: bool = False) -> None:
        self._z0 = float(z0)                      # set before the parent constructor calls reset()
        super().__init__(predictor, ladder, cfg, name, use_rtt)

    def reset(self) -> None:
        super().reset()
        self.z = self._z0
