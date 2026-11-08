"""R19m guarded capacity-factor selection on half A (window i even). Pre-stated principle (before any result): among capacity factor {1, 1.5, 2, 3}, the SMALLEST factor whose half-A paired
(candidate - base) shows (i) no significantly worse primary cell (Holm over the 10, one-sided 0.05) and (ii) no worse stall_count and stall_duration_s (one-sided 0.05, unadjusted).

  python3 -I r19_tuneD.py BASE CAND...     BASE = variant whose rows are the reference (r19c), CAND rows in cand15/runs/m/conf_r19_tuneM/
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "pipeline" / "r14" / "w3" / "gate14"), str(HERE.parents[1] / "pipeline" / "r14" / "w3" / "r18")]
import r19_sim as S  # noqa: E402
import score_gate14 as SG  # noqa: E402
import score_r19 as SC  # noqa: E402


def main():
    base_v, cands = sys.argv[1], sys.argv[2:]
    A, _ = SG.load_analysis("origin/main", Path(tempfile.mkdtemp()))
    comps = {a: S.load_rows(S.R18ROWS, a) for a in S.COMPS}
    base = S.load_rows(S.C / "runs" / "m" / f"conf_r19_{base_v}", base_v)
    out = {}
    for v in cands:
        ml = S.load_rows(S.C / "runs" / "m" / "conf_r19_tuneM", v)
        ids = sorted(i for i in ml if i % 2 == 0)
        assert len(ids) == 2000, (v, len(ids))
        boot = A.Boot([A.recording_of(ml[i]) for i in ids], 10000, 14050)
        prim = SC.primary_cells(A, ml, base, comps, ids, boot)
        met = SC.all_metrics(A, {i: ml[i] for i in ids}, {i: base[i] for i in ids}, ids, 10000)["pooled"]["metrics"]
        stall = {m: met[m] for m in ("stall_count", "stall_duration_s")}
        worse_stall = [m for m, x in stall.items() if x["p_variant_worse"] < 0.05]
        sig = [(p["comparator"], p["metric"]) for p in prim if p["significantly_worse"]]
        out[v] = {"n": len(ids), "primary_significantly_worse": sig, "stall_worse": worse_stall, "ok": not sig and not worse_stall,
                  "vmaf_diff_vs_base": met["vmaf_mean"]["mean_diff"], "delivered_bitrate_diff": met["delivered_bitrate_kbps"]["mean_diff"], "vmaf_p5_diff": met["vmaf_p5"]["mean_diff"],
                  "yin_diff": met["yin_qoe_bitrate"]["mean_diff"], "stall_count_diff": met["stall_count"]["mean_diff"], "rebuffer_diff": met["rebuffer_ratio"]["mean_diff"],
                  "windows_changed": sum(ml[i]["m"] != base[i]["m"] for i in ids)}
        print(v, json.dumps(out[v]))
    ok = [v for v in cands if out[v]["ok"]]
    out["selected"] = min(ok, key=lambda v: float(v.split("_c")[1].replace("15", "1.5"))) if ok else None
    print("SELECTED", out["selected"])
    (HERE / "TUNE_R19m_halfA.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
