"""Markdown tables of the Pensieve arms vs R19n and the four comparators from score_variant.py JSON files (runs/<arm>_<half>/score.json)."""
import json
R = "/home/user/r20_work/pensieve/runs"
M = [("yin_qoe", "Yin QoE", "{:.1f}"), ("vmaf_mean", "VMAF", "{:.2f}"), ("vmaf_p5", "VMAF p5", "{:.2f}"), ("any_stall", "share w/ stall", "{:.3f}"),
     ("stall_count", "stalls/sess", "{:.3f}"), ("stall_s", "stall s/sess", "{:.2f}"), ("startup_s", "start-up s", "{:.3f}"), ("switches", "switches", "{:.2f}"),
     ("bitrate_kbps", "kbps", "{:.0f}")]
ARMS = ["r19n", "dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
for h in "AB":
    a = json.load(open(f"{R}/pensieve_{h}/score.json")); b = json.load(open(f"{R}/pensieve_norepl_{h}/score.json"))
    for st in ("slow", "normal"):
        L = a["levels"][st]
        cols = [("pensieve", L["pensieve"]), ("pensieve_norepl", b["levels"][st]["pensieve_norepl"])] + [(k, L[k]) for k in ARMS]
        print(f"\n**Half {h}, {st} (n = {L['pensieve']['n']})**\n\n| metric | " + " | ".join(c for c, _ in cols) + " |\n|---|" + "---|" * len(cols))
        for k, lab, f in M:
            print(f"| {lab} | " + " | ".join(f.format(v[k]) for _, v in cols) + " |")
        print("\npensieve - R19n (paired, 95% recording-clustered bootstrap CI): " + "; ".join(
            f"{lab} {a['paired']['r19n'][st]['metrics'][k]['diff']:+.3g} [{a['paired']['r19n'][st]['metrics'][k]['ci_lo']:+.3g}, {a['paired']['r19n'][st]['metrics'][k]['ci_hi']:+.3g}]"
            for k, lab, _ in M[:7]))
