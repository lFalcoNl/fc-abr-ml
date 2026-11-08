"""X2 fixes 2/3 (pipeline/r14/x2/MISTAKES.md section 4): rq level-bin maps refitted ON-POLICY (the pick's own decisions; x2/rqfix) and, optionally, separate maps
for the first decisions of a session.  Serving only; the map files are fitted by x2/rqfix/rq_fit.py.

RQEarly wraps rq.RQForecaster (mode 'bins'): for a decision whose new-segment index k <= early_k (the policy sets ``k`` before each decision), the map
"e<i>" of the level bin i is used instead of "b<i>".  Without the early maps / with early_k None it is rq.RQForecaster unchanged."""
from __future__ import annotations

from typing import Any

import numpy as np


def make(rqm: Any, fc: Any, doc: dict, early_k: int | None) -> Any:
    class RQEarly(rqm.RQForecaster):
        def __init__(self) -> None:
            super().__init__(fc, doc["h"], "bins", doc["bins"])
            self.early_k = early_k
            self.k: int | None = None

        def __call__(self, feats: Any) -> Any:
            if self.early_k is None or self.k is None or self.k > self.early_k:
                return super().__call__(feats)
            assert self.lvl is not None
            key = f"e{int(np.searchsorted(self.bins, self.lvl, side='right'))}"
            t = np.asarray(self.fc(feats))
            s = np.sort(t.astype(float), axis=0)
            return rqm.apply_map(s, self.maps[key]).astype(t.dtype)
    return RQEarly()
