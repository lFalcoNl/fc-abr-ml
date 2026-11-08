"""Per weak spot diagnosis from the rows (reusable): where, in which strata and windows, the ML arm is behind a comparator, and the metrics that move with it.

  python3 -I weakspots_r19.py VARIANT      -> pipeline/r19/WEAKSPOTS_R19<x>.json / .md

For each (metric, comparator): per stratum the ML and comparator means, the difference in the ML's favour (analysis14's sign: positive = ML better), the share of windows where the ML is worse,
the share of the total deficit carried by the 10% worst windows, and the same for the metrics that explain it (rung level, switching, re-download, stalls, startup).
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import r19_sim as S  # noqa: E402

LOWER = {"rebuffer_ratio", "stall_count", "stall_duration_s", "startup_time_s", "switch_count", "switch_magnitude_rungs", "switch_magnitude_kbps", "total_bytes", "redownload_bytes", "ssim_db_abs_change",
         "worst_stall_s", "ssim_db_switch_part"}
SPOTS = [("delivered_bitrate_kbps", "released_fugu"), ("vmaf_p5", "released_fugu"), ("ssim_db_abs_change", "released_fugu"), ("ssim_db_mean", "released_fugu"),
         ("total_bytes", "dashjs_bola"), ("rebuffer_ratio", "dashjs_bola")]
RELATED = ["vmaf_mean", "delivered_bitrate_kbps", "vmaf_p5", "worst_segment_vmaf", "switch_count", "switch_magnitude_rungs", "ssim_db_abs_change", "redownload_bytes", "total_bytes",
           "stall_count", "stall_duration_s", "rebuffer_ratio", "startup_time_s"]


def adv(a, b, m):
    return (b - a) if m in LOWER else (a - b)


def main():
    v = sys.argv[1]
    ml = S.load_rows(S.C / "runs" / "m" / f"conf_r19_{v}", v)
    comps = {a: S.load_rows(S.R18ROWS, a) for a in S.COMPS}
    ids = sorted(ml)
    out = {"variant": v, "spots": {}}
    for m, c in SPOTS:
        spot = {}
        for s in ("pooled", "slow", "normal"):
            sel = [i for i in ids if s == "pooled" or ml[i]["stratum"] == s]
            a = np.array([ml[i]["m"][m] for i in sel]); b = np.array([comps[c][i]["m"][m] for i in sel])
            d = adv(a, b, m)
            neg = np.sort(d[d < 0])
            k = max(1, len(d) // 10)
            worst10 = float(neg[:k].sum()) if len(neg) else 0.0
            e = {"n": len(sel), "ml_mean": float(a.mean()), "comp_mean": float(b.mean()), "ml_advantage": float(d.mean()), "share_windows_ml_worse": float((d < 0).mean()),
                 "share_windows_ml_better": float((d > 0).mean()), "deficit_share_of_worst_10pct_windows": float(worst10 / neg.sum()) if len(neg) and neg.sum() != 0 else None, "related_ml_advantage": {}}
            for r in RELATED:
                ra = np.array([ml[i]["m"][r] for i in sel]); rb = np.array([comps[c][i]["m"][r] for i in sel])
                e["related_ml_advantage"][r] = float(adv(ra, rb, r).mean())
            spot[s] = e
        out["spots"][f"{m} vs {c}"] = spot
    # rung mix
    def mix(rows, sel):
        r = np.concatenate([[x[-1][0] for x in rows[i]["st"]["copies"]] for i in sel])
        return [float((r == k).mean()) for k in range(8)]
    out["rung_share_by_stratum"] = {s: {"ml": mix(ml, [i for i in ids if ml[i]["stratum"] == s]), "fugu": mix(comps["released_fugu"], [i for i in ids if ml[i]["stratum"] == s]),
                                        "bola": mix(comps["dashjs_bola"], [i for i in ids if ml[i]["stratum"] == s])} for s in ("slow", "normal")}
    (HERE / f"WEAKSPOTS_R19{v[3:]}.json").write_text(json.dumps(out, indent=1) + "\n")
    L = [f"# Weak spots of {v} (from rows; ML advantage, positive = ML better)", ""]
    for k, spot in out["spots"].items():
        L += [f"## {k}", "", "| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |", "|---|---|---|---|---|---|---|"]
        for s, e in spot.items():
            ra = e["related_ml_advantage"]
            L.append(f"| {s} | {e['ml_mean']:.5g} | {e['comp_mean']:.5g} | {e['ml_advantage']:.4g} | {100*e['share_windows_ml_worse']:.0f}% | "
                     f"{'' if e['deficit_share_of_worst_10pct_windows'] is None else format(100*e['deficit_share_of_worst_10pct_windows'],'.0f')+'%'} | "
                     f"vmaf {ra['vmaf_mean']:.3g}, kbps {ra['delivered_bitrate_kbps']:.3g}, p5 {ra['vmaf_p5']:.3g}, sw {ra['switch_count']:.3g}, mag {ra['switch_magnitude_rungs']:.3g}, redo {ra['redownload_bytes']:.3g}, stalls {ra['stall_count']:.3g}, startup {ra['startup_time_s']:.3g} |")
        L.append("")
    L += ["## Share of segments at each rung (final copy), by stratum", ""] + [f"- {s}: " + "; ".join(f"{a} " + " ".join(f"{x:.2f}" for x in v_) for a, v_ in d.items()) for s, d in out["rung_share_by_stratum"].items()]
    (HERE / f"WEAKSPOTS_R19{v[3:]}.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
