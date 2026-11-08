"""Diagnosis of a variant's paired loss against R15 on the windows it changed (reusable per iteration; reads only rows).

  python3 -I diagnose_r19.py VARIANT      -> pipeline/r19/DIAGNOSIS_<Variant>.json (+ printed)

Per changed window: loss of the metrics, the part of the VMAF loss that is the segment-0 rung change itself (unavoidable: vmaf[rung]
of segment 0), the part in later segments, rung counts below/above R15's, and the goodput the controller's history sees for segment 0
(size of the delivered copy / its arrival time) relative to R15's rung-2 download.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "pipeline" / "r14" / "fcabr")]
import r19_sim as S  # noqa: E402
from fcabr.media import load_media  # noqa: E402


def final(r):
    return [c[-1][0] for c in r["st"]["copies"]]


def main():
    v = sys.argv[1]
    md = load_media()
    ml = S.load_rows(S.C / "runs" / "m" / f"conf_r19_{v}", v)
    base = S.load_rows(S.R18ROWS, S.R15)
    ch = [i for i in sorted(ml) if ml[i]["m"] != base[i]["m"] or ml[i]["st"] != base[i]["st"]]
    n = len(ml)
    first = [i for i in ch if ml[i]["st"]["first_rung"] != base[i]["st"]["first_rung"]]
    ns = ml[ch[0]]["m"]["n_segments"]
    out = {"variant": v, "windows": n, "changed": len(ch), "changed_slow": sum(ml[i]["stratum"] == "slow" for i in ch), "changed_first_rung": len(first)}
    for m in ("vmaf_mean", "yin_qoe_bitrate", "rebuffer_ratio", "startup_time_s", "stall_duration_s", "delivered_bitrate_kbps", "switch_count"):
        x = np.array([ml[i]["m"][m] - base[i]["m"][m] for i in ch])
        out[f"d_{m}"] = {"mean": float(x.mean()), "median": float(np.median(x)), "frac_negative": float((x < 0).mean()), "pooled_effect": float(x.sum() / n)}
    d0 = np.mean([(md.vmaf[ml[i]["st"]["first_rung"]][0] - md.vmaf[base[i]["st"]["first_rung"]][0]) / ns for i in first])
    tot = out["d_vmaf_mean"]["mean"]
    out["vmaf_loss_segment0_only_per_changed_window"] = float(d0)
    out["vmaf_loss_total_per_changed_window"] = tot
    out["vmaf_loss_later_segments_share"] = float((tot - d0) / tot) if tot else None
    lower = [sum(a < b for a, b in zip(final(ml[i])[1:], final(base[i])[1:])) for i in ch]
    higher = [sum(a > b for a, b in zip(final(ml[i])[1:], final(base[i])[1:])) for i in ch]
    out["segments_k>=1_below_R15_mean"], out["segments_k>=1_above_R15_mean"] = float(np.mean(lower)), float(np.mean(higher))
    if first:
        rat = np.array([(md.sizes_kbit[ml[i]["st"]["first_rung"]][0] / ml[i]["st"]["copies"][0][-1][1]) / (md.sizes_kbit[base[i]["st"]["first_rung"]][0] / base[i]["st"]["copies"][0][-1][1]) for i in first])
        out["seg0_history_goodput_ratio_vs_R15"] = {"median": float(np.median(rat)), "frac_below_half": float((rat < 0.5).mean())}
    (HERE / f"DIAGNOSIS_R19{v[3:]}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
