"""R19k precompute (no ML run): the forecaster's own capacity read at decision k = 1 on half-A windows, from R15's first download (size of rung 2 segment 0, its arrival time, the
trace's first rtt) fed to the real forecaster/risk model. cap = mean of the q50 scenario path over its first 6 s. Reports, per stratum, how many windows exceed x times the top rung's
mean bitrate for x in {1, 1.5, 2, 3}, next to the goodput flag (>1.5x) and the R15 outcome (final rung of segment 1 below 7 = late ramp).
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
W3 = ROOT / "pipeline" / "r14" / "w3"
os.environ.setdefault("R15_SELNPZ", str(W3 / "r18" / "draw" / "draw18_windows.npz"))
sys.path[:0] = [str(ROOT / "pipeline" / "r14" / "fcabr"), str(W3 / "cand15"), str(HERE)]
import run15 as R  # noqa: E402,F401
import r19_sim as S  # noqa: E402
from fcabr.pipeline.screen import Stack  # noqa: E402
from fcabr.state import Download, History  # noqa: E402
from fcabr.variants.named import build_named  # noqa: E402

CFG = S.R15
st = Stack(ROOT, "draw18")
base = S.load_rows(S.R18ROWS, S.R15)
res = {}
rows = []
for w in st.windows:
    i = w["i"]
    if i % 2:
        continue
    r = base[i]
    ctl = build_named(i % 5, CFG)
    top = sum(ctl.media.sizes_kbit[-1]) / (len(ctl.media.sizes_kbit[-1]) * ctl.media.segment_s)
    trace = st.load(w["set"], w["pos"])
    size = ctl.media.sizes_kbit[2][0]
    t = r["st"]["copies"][0][-1][1]
    d = Download(size, t, float(trace.samples[0].rtt_ms), size / t)
    h = History(); h.add(d)
    f = ctl.forecaster.forecast(h)
    paths = ctl.risk.scenarios(f)
    cap = float(np.mean(paths[2][:6]))
    fin1 = r["st"]["copies"][1][-1][0]
    rows.append((r["stratum"], size / t / top, cap / top, fin1))
a = np.array([(x[1], x[2], x[3]) for x in rows]); strat = np.array([x[0] for x in rows])
out = {"n": len(rows)}
for s in ("normal", "slow"):
    m = strat == s
    g, c, f1 = a[m, 0], a[m, 1], a[m, 2]
    o = {"n": int(m.sum()), "late_ramp_share_R15_(rung_of_segment1<7)": float((f1 < 7).mean()), "goodput_flag_>1.5x": float((g > 1.5).mean()),
         "cap_quantiles_10_25_50_75_90_(x top)": [round(float(q), 2) for q in np.quantile(c, [.1, .25, .5, .75, .9])]}
    for x in (1, 1.5, 2, 3):
        fl = c > x
        o[f"cap>{x}x"] = {"flagged": float(fl.mean()), "of_late_ramp_flagged": float((fl & (f1 < 7)).sum() / max(1, (f1 < 7).sum())), "flagged_that_are_late_ramp": float(((f1 < 7) & fl).sum() / max(1, fl.sum())),
                          "flagged_not_by_goodput_flag": float((fl & (g <= 1.5)).mean())}
    out[s] = o
(HERE / "PRECOMPUTE_R19k.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
