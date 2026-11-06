"""Single entry point: event log (+ VMAF table) -> all metrics.

    python score_session.py LOG.json [--vmaf vmaf_table.json] [--ladder-kbps 200,400,...]

Segment `index` in the log is 0-based (position in per_segment; DASH $Number$ file names are 1-based: index = n-1).
vmaf_table.json: {"per_segment": {"<rung>": [vmaf for segment 0..59]}, ...} (written by compute_vmaf.py).
ssim_table.json: {"ssim_db": {"<rung>": [SSIM dB per segment]}, ...} (pipeline/r14/media/ssim_table.json).

DECISIONS 2026-11-04 17:20Z item 6: Yin's q is the NOMINAL ladder rate of the rung played (ladder_kbps[rung]);
the delivered-bytes form is kept as the descriptive "yin_qoe_bitrate_delivered". Added secondaries: SSIM dB mean,
mean |dSSIM dB| between consecutive played segments, Puffer's own objective (yin_qoe.puffer_objective), the Yin weight
sensitivity presets (yin_qoe.WEIGHTS), total_bytes (every segment download of the session) and redownload_bytes (bytes
of downloads of an index that a later download of the same index superseded; pass the UNFILTERED log).
R15 owner decision ("smoothness in the gate = real switching"): ssim_db_abs_change is split exactly into
ssim_db_rungmix_part (consecutive played segments at the same rung: content variation) + ssim_db_switch_part (rung
differs), same played sequence and denominator (ssim_db_split; W3 Stage 0 stage0.py split()).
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

LADDER_KBPS = [145, 365, 730, 1100, 2000, 3000, 4500, 6000]   # nominal; overridden by the VMAF table's ladder_kbps
# DECISIONS 22:20Z: these three are primary (exact, verified first); everything else is secondary, still reported.
PRIMARY = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")


def _bytes(log: list[dict[str, Any]]) -> tuple[float, float]:
    """(total bytes of every segment download, bytes of downloads superseded by a later download of the same index)."""
    segs = sorted((e for e in log if e["type"] == "segment_loaded"), key=lambda e: e["t"])
    last: dict[int, int] = {}
    for k, e in enumerate(segs):
        last[int(e["index"])] = k
    total = float(sum(e["bytes"] for e in segs))
    return total, float(sum(e["bytes"] for k, e in enumerate(segs) if last[int(e["index"])] != k))


def ssim_db_split(rungs: list[int], sd: list[float]) -> tuple[float, float]:
    """R15 owner decision ("smoothness in the gate = real switching"; W3 Stage 0, claude/r14-w3 138f64b5,
    pipeline/r14/w3/cand15/stage0.py split()): ssim_db_abs_change = rung-mix part + switch part, both over the same
    n = len(sd) - 1 consecutive played pairs. rung-mix = (1/n) sum |s_i - s_(i-1)| over pairs with r_i == r_(i-1)
    (same-rung content variation); switch = (1/n) sum over pairs with r_i != r_(i-1). Returns (rung-mix, switch)."""
    n = len(sd) - 1
    if n < 1:
        return 0.0, 0.0
    pairs = list(zip(zip(sd, sd[1:]), rungs, rungs[1:]))
    mix = sum(abs(b - a) for (a, b), r0, r1 in pairs if r0 == r1) / n
    sw = sum(abs(b - a) for (a, b), r0, r1 in pairs if r0 != r1) / n
    return mix, sw


def score(log: list[dict[str, Any]], vmaf: dict[str, Any] | None = None, ladder_kbps: list[float] = LADDER_KBPS,
          renditions: dict[int, dict[str, Any]] | None = None, ssim: dict[str, Any] | None = None) -> dict[str, Any]:
    if vmaf is not None:        # the media's own ladder and renditions (H.264, 24 fps) override the defaults
        ladder_kbps = vmaf.get("ladder_kbps", ladder_kbps)
        renditions = renditions or {int(r): {"codec": "h264", "fps": float(vmaf.get("fps", 24)), "resolution": res}
                                    for r, res in vmaf.get("resolution", {}).items()}
    m: dict[str, float | None] = dict(cta2066.metrics(log, ladder_kbps))
    played = cta2066.played_segments(log)
    rates = [float(ladder_kbps[int(e["rung"])]) for e in played]       # nominal ladder rate (17:20Z item 6)
    st, reb = m["startup_time_s"], m["stall_duration_s"]
    m["yin_qoe_bitrate"] = yin_qoe.yin_bitrate_qoe(rates, reb, st)
    for preset in yin_qoe.WEIGHTS:
        if preset != "balanced":
            m[f"yin_qoe_bitrate_{preset}"] = yin_qoe.yin_bitrate_qoe_weights(rates, reb, st, preset)
    m["yin_qoe_bitrate_delivered"] = yin_qoe.yin_bitrate_qoe(
        [e["bytes"] * 8 / e["media_duration_s"] / 1e3 for e in played], reb, st)
    m["total_bytes"], m["redownload_bytes"] = _bytes(log)
    if ssim is not None:
        sd = [float(ssim["ssim_db"][str(e["rung"])][int(e["index"])]) for e in played]
        m["ssim_db_mean"] = sum(sd) / len(sd) if sd else 0.0
        m["ssim_db_abs_change"] = (sum(abs(b - a) for a, b in zip(sd, sd[1:])) / (len(sd) - 1)) if len(sd) > 1 else 0.0
        m["ssim_db_rungmix_part"], m["ssim_db_switch_part"] = ssim_db_split([int(e["rung"]) for e in played], sd)
        m["puffer_objective"] = yin_qoe.puffer_objective(sd, reb)
    else:
        m["ssim_db_mean"] = m["ssim_db_abs_change"] = m["puffer_objective"] = None
        m["ssim_db_rungmix_part"] = m["ssim_db_switch_part"] = None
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
    m["primary"] = {k: m[k] for k in PRIMARY}
    return m


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("log")
    ap.add_argument("--vmaf")
    ap.add_argument("--ssim")
    a = ap.parse_args()
    print(json.dumps(score(json.loads(Path(a.log).read_text()), json.loads(Path(a.vmaf).read_text()) if a.vmaf else None,
                           ssim=json.loads(Path(a.ssim).read_text()) if a.ssim else None), indent=1))
