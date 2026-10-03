#!/usr/bin/env python3
"""Side-by-side summary of two scripts_val_headroom.py outputs (e.g. old vs fixed physics)."""
import json, statistics as st, sys
for path in sys.argv[1:]:
    d = json.load(open(path))["episodes"]
    pols = [k for k in d[0]["q"] if k != "ceiling"]
    print(f"\n### {path}")
    print("| substrate | " + " | ".join(pols) + " | per-session best | ceiling |")
    print("|---|" + "---|" * (len(pols) + 2))
    for sub in ("synthetic", "real", "all"):
        E = [e for e in d if sub == "all" or e["substrate"] == sub]
        m = {k: st.mean(e["q"][k] for e in E) for k in pols + ["ceiling"]}
        best = st.mean(max(e["q"][p] for p in pols if p != "fcabr_full") for e in E)
        print(f"| {sub} | " + " | ".join(f"{m[k]:.3f}" for k in pols) + f" | {best:.3f} | {m['ceiling']:.3f} |")
    E = [e for e in d if e["substrate"] == "real"]
    print("| real rebuffer s | " + " | ".join(f"{st.mean(e['terms'][k]['total_rebuffer_s'] for e in E):.2f}" for k in pols) + " | | |")
    print("| real bitrate | " + " | ".join(f"{st.mean(e['terms'][k]['mean_bitrate_mbps'] for e in E):.2f}" for k in pols) + " | | |")
