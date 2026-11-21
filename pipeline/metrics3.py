"""The 14 metrics of PREREG3 section 2 for one simulated session."""
from __future__ import annotations

import math
from typing import Any

# metric -> +1 if higher is better, -1 if lower is better (PREREG3 section 2); startup is non-inferiority only
DIRECTION = {"qoe_lin": 1, "qoe_log": 1, "qoe_hd": 1, "p1203": 1, "top_share": 1, "rebuffer_s": -1,
             "rebuffer_ratio": -1, "stall_count": -1, "longest_stall_s": -1, "stalled": -1, "bitrate_mbps": 1,
             "switches": -1, "switch_size_mbps": -1, "startup_s": -1}
WIN_METRICS = [k for k in DIRECTION if k != "startup_s"]
HD_Q = (1.0, 1.0, 2.0, 3.0, 12.0, 15.0, 20.0, 20.0)     # by rung (0.2 ... 16 Mb/s), PREREG3 metric 3
TOP_MBPS = 10.0


def _qoe(q: list[float], rebuf: list[float], startup: float, mu: float) -> float:
    n = len(q)
    if n == 0:
        return 0.0
    smooth = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return sum(q) / n - (mu * sum(rebuf) + mu * startup) / n - smooth


def metrics14(session: Any) -> dict[str, float]:
    from abr.eval.extra_metrics import session_metrics
    rates = [session.ladder.bitrates_kbps[r] / 1000.0 for r in session.rungs]
    rebuf = list(session.rebuffer_s)
    n = len(rates)
    seg = session.ladder.segment_duration_s
    stalls = [x for x in rebuf if x > 1e-6]
    sw = [abs(rates[i] - rates[i - 1]) for i in range(1, n) if session.rungs[i] != session.rungs[i - 1]]
    total_rebuf = sum(rebuf)
    sm = session_metrics(session, None, with_p1203=True)
    return {
        "qoe_lin": _qoe(rates, rebuf, session.startup_s, 16.0),
        "qoe_log": _qoe([math.log(r / 0.2) for r in rates], rebuf, session.startup_s, 2.66),
        "qoe_hd": _qoe([HD_Q[r] for r in session.rungs], rebuf, session.startup_s, 8.0),
        "p1203": float(sm.get("p1203_o46", float("nan"))),
        "top_share": sum(1 for r in rates if r >= TOP_MBPS - 1e-9) / n if n else 0.0,
        "rebuffer_s": total_rebuf,
        "rebuffer_ratio": total_rebuf / (total_rebuf + n * seg) if n else 0.0,
        "stall_count": float(len(stalls)),
        "longest_stall_s": max(stalls) if stalls else 0.0,
        "stalled": 1.0 if stalls else 0.0,
        "bitrate_mbps": sum(rates) / n if n else 0.0,
        "switches": float(len(sw)),
        "switch_size_mbps": sum(sw) / len(sw) if sw else 0.0,
        "startup_s": float(session.startup_s),
    }
