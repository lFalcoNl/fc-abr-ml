"""R13: Puffer's SSIM-based metrics for one session (R13_DESIGN.md section 3), from its rungs and stalls.

Chunk k of a session plays segment k of the 60-segment media (mod 60) at rung ``rungs[k]``; its quality is the
SSIM table's dB value (``pipeline/p13/ssim_ladder.json``, ``ssim13.py``). Per session:
- ``ssim_db``: mean SSIM (dB) over the chunks played (Puffer's "average SSIM");
- ``ssim_var_db``: mean absolute change of SSIM (dB) between consecutive chunks (Puffer's "SSIM variation");
- ``ssim_qoe``: Fugu's objective per chunk, (sum of SSIM dB - sum of |change| - 20 x rebuffer s) / chunks;
the stall time is the existing ``rebuffer_s`` / ``rebuffer_ratio``.
"""
from __future__ import annotations

import json
from functools import cache
from pathlib import Path
from typing import Any

TABLE = Path(__file__).resolve().parent / "p13" / "ssim_ladder.json"
REBUF_COEFF = 20.0


@cache
def table() -> list[list[float]]:
    return json.loads(TABLE.read_text())["db"]


def ssim_metrics(rungs: list[int] | tuple[int, ...], rebuffer_s: list[float] | tuple[float, ...]) -> dict[str, float]:
    t = table()
    n_seg = len(t[0])
    q = [t[r][k % n_seg] for k, r in enumerate(rungs)]
    n = len(q)
    if n == 0:
        return {"ssim_db": 0.0, "ssim_var_db": 0.0, "ssim_qoe": 0.0}
    var = [abs(q[k] - q[k - 1]) for k in range(1, n)]
    return {"ssim_db": sum(q) / n, "ssim_var_db": (sum(var) / len(var)) if var else 0.0,
            "ssim_qoe": (sum(q) - sum(var) - REBUF_COEFF * sum(rebuffer_s)) / n}


def session_ssim(session: Any) -> dict[str, float]:
    return ssim_metrics(session.rungs, session.rebuffer_s)
