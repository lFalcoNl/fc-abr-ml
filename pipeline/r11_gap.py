#!/usr/bin/env python3
"""R11: why the real player costs the ML more QoE than TTP-MPC (RP9's rows and player logs; development data since
RP9's final look, LEDGER R11-start).

    python3 pipeline/r11_gap.py          # prints the analysis; writes pipeline/r11_runs/gap.json

1. QoE = bitrate - 16 (rebuffer + startup) / 49 - switching (exact on every RP9 row): ML-minus-TTP-MPC, real and
   simulated, by part.
2. Where the real-minus-simulated gap sits: by the ML's extra real abandonments and by window difficulty.
3. The ML's real abandonments from the player logs: when they fire, from and to which rung, the buffer left.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
import gate_rp9 as g  # noqa: E402

N_SEG, MU = 49, 16.0


def parts(m: dict) -> dict:
    return {"bitrate": m["bitrate_mbps"], "rebuffer": -MU * m["rebuffer_s"] / N_SEG, "startup": -MU * m["startup_s"] / N_SEG,
            "switching": -m["switches"] * m["switch_size_mbps"] / N_SEG, "qoe": m["qoe_lin"]}


def main() -> None:
    rows = g.read_rows(g.OUT / "rows_look3.jsonl")
    out: dict = {"windows": len(rows)}
    bad = sum(abs(sum(v for k, v in parts(r[s][p]).items() if k != "qoe") - r[s][p]["qoe_lin"]) > 1e-6
              for r in rows for s in ("real", "sim") for p in r[s])
    out["decomposition_mismatches"] = bad
    dec = {}
    for comp in ("ttp_mpc", "ttp_mpc6"):
        dec[comp] = {}
        for k in ("bitrate", "rebuffer", "startup", "switching", "qoe"):
            re = float(np.mean([parts(r["real"]["ml"])[k] - parts(r["real"][comp])[k] for r in rows]))
            si = float(np.mean([parts(r["sim"]["ml"])[k] - parts(r["sim"][comp])[k] for r in rows]))
            dec[comp][k] = {"real": round(re, 4), "sim": round(si, 4), "real_minus_sim": round(re - si, 4)}
    out["ml_minus"] = dec
    gap = np.array([(r["real"]["ml"]["qoe_lin"] - r["real"]["ttp_mpc"]["qoe_lin"])
                    - (r["sim"]["ml"]["qoe_lin"] - r["sim"]["ttp_mpc"]["qoe_lin"]) for r in rows])
    extra = np.array([r["real"]["ml"]["abandons"] - r["sim"]["ml"]["abandons"] for r in rows])
    out["gap_by_extra_abandons"] = {name: {"windows": int(m.sum()), "mean_gap": round(float(gap[m].mean()), 4),
                                           "share_of_total": round(float(gap[m].sum() / gap.sum()), 2)}
                                    for name, m in (("more_real", extra > 0), ("equal", extra == 0), ("fewer_real", extra < 0))}
    sel = [r for r, e in zip(rows, extra) if e > 0]
    out["extra_abandon_windows"] = {
        f"{s}_{p}": {k: round(float(np.mean([r[s][p][k] for r in sel])), 4)
                     for k in ("qoe_lin", "bitrate_mbps", "rebuffer_s", "stalled", "abandons", "switches")}
        for s in ("sim", "real") for p in ("ml", "ttp_mpc", "bola", "robustmpc")}
    calm = [r for r in sel if r["real"]["ttp_mpc"]["stalled"] == 0 and r["real"]["ttp_mpc6"]["stalled"] == 0]
    out["extra_abandon_windows_where_ttp_never_stalled"] = {
        "windows": len(calm), "ml_minus_ttp_qoe_sum": round(sum(r["real"]["ml"]["qoe_lin"] - r["real"]["ttp_mpc"]["qoe_lin"] for r in calm), 1),
        "ml_minus_ttp_qoe_sum_all_windows": round(sum(r["real"]["ml"]["qoe_lin"] - r["real"]["ttp_mpc"]["qoe_lin"] for r in rows), 1)}
    ab = []
    for f in sorted(g.SHARD_DIR.glob("m*.logs.jsonl.gz")):
        for e in g.log_lines(f):
            log = e["logs"]["ml"]["log"]
            for j, x in enumerate(log):
                if x["abandoned"]:
                    ab.append({"at_s": x["abandoned_info"]["at_s"], "from": x["abandoned_info"]["from"], "to": x["rung"],
                               "buf": x["buffer_before_s"], "final": x["final_s"], "ttfb": x["ttfb_s"],
                               "next_buf": log[j + 1]["buffer_before_s"] if j + 1 < len(log) else None})
    q = lambda v: [round(float(x), 2) for x in np.quantile(v, [0.1, 0.25, 0.5, 0.75, 0.9])]   # noqa: E731
    nb = [a["next_buf"] for a in ab if a["next_buf"] is not None]
    out["ml_real_abandons_windows_1024_on"] = {
        "n": len(ab), "at_s": dict(Counter(a["at_s"] for a in ab)), "from_rung": dict(Counter(a["from"] for a in ab)),
        "to_rung": dict(Counter(a["to"] for a in ab)), "buffer_at_request_q10_25_50_75_90": q([a["buf"] for a in ab]),
        "buffer_left_when_abandoned_q": q([a["buf"] - a["at_s"] for a in ab]),
        "refetch_final_s_q": q([a["final"] for a in ab]), "refetch_ttfb_s_q": q([a["ttfb"] for a in ab]),
        "buffer_at_next_request_q": q(nb), "next_buffer_below_2s_share": round(float(np.mean(np.array(nb) < 2)), 4)}
    dest = PIPE / "r11_runs" / "gap.json"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
