"""Single entry point: event log (+ VMAF table) -> all metrics.

    python score_session.py LOG.json [--vmaf vmaf_table.json] [--ladder-kbps 200,400,...]

vmaf_table.json: {"per_segment": {"<rung>": [vmaf for segment 0..59]}, ...} (written by compute_vmaf.py).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cta2066  # noqa: E402
import p1203_inputs  # noqa: E402
import yin_qoe  # noqa: E402

LADDER_KBPS = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]


def score(log: list[dict[str, Any]], vmaf: dict[str, Any] | None = None, ladder_kbps: list[float] = LADDER_KBPS,
          renditions: dict[int, dict[str, Any]] | None = None) -> dict[str, float | None]:
    m: dict[str, float | None] = dict(cta2066.metrics(log, ladder_kbps))
    played = cta2066.played_segments(log)
    rates = [e["bytes"] * 8 / e["media_duration_s"] / 1e3 for e in played]
    st, reb = m["startup_time_s"], m["stall_duration_s"]
    m["yin_qoe_bitrate"] = yin_qoe.yin_bitrate_qoe(rates, reb, st)
    if vmaf is not None:
        v = [vmaf["per_segment"][str(e["rung"])][int(e["index"])] for e in played]
        m["vmaf_mean"] = sum(v) / len(v) if v else 0.0
        m["yin_qoe_vmaf"] = yin_qoe.yin_vmaf_qoe(v, reb, st)
        m["worst_segment_vmaf"] = min(v) if v else 0.0
        m["vmaf_p5"] = sorted(v)[int(0.05 * (len(v) - 1))] if v else 0.0
    else:
        m["vmaf_mean"] = m["yin_qoe_vmaf"] = m["worst_segment_vmaf"] = m["vmaf_p5"] = None
    p = p1203_inputs.p1203_scores(log, renditions)
    m["p1203_o46"] = None if p is None else p["O46"]
    return m


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("log")
    ap.add_argument("--vmaf")
    a = ap.parse_args()
    print(json.dumps(score(json.loads(Path(a.log).read_text()), json.loads(Path(a.vmaf).read_text()) if a.vmaf else None), indent=1))
