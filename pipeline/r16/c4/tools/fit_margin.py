#!/usr/bin/env python3
"""R16 C4: the refill margin m from calib300 half A only (rule in LEDGER_C4):
over A-half slow ML decisions (frozen R15 replay), playing, k >= 4, chosen rung >= 1, buffer < B = 4 s,
x = delivered throughput of that decision's own request / the forecast P20 (2 s mean capacity) it acted on;
m = 1 / Q20(x) - 1, rounded to 0.05. Half B is reported for reference only.

    python pipeline/r16/c4/tools/fit_margin.py --logs DIR --w1 W1 --fcabr FCABR --split SPLIT --out pipeline/r16/c4
"""
import argparse, json, statistics as st, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import characterise as C  # noqa: E402

B_S = 4.0


def main():
    ap = argparse.ArgumentParser()
    for a in ("--logs", "--w1", "--fcabr", "--split", "--out"):
        ap.add_argument(a, required=True)
    a = ap.parse_args()
    sys.path[:0] = [str(Path(a.w1) / "realdash14"), a.fcabr]
    import numpy as np
    import score_rows as SR
    from fcabr.adapters import DeciderSession
    from fcabr.controller import Controller
    cfg = str(Path(a.fcabr) / "fcabr/configs/srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch.json")
    sp = json.loads(Path(a.split).read_text())
    half = {i: "A" for i in sp["A"]} | {i: "B" for i in sp["B"]}
    X = {h: {"slow": [], "normal": []} for h in "AB"}
    for f in sorted(Path(a.logs).glob("*.logs.jsonl.gz")):
        wk = "rp13" if "_rp13_" in f.name else "rp9"
        for w in SR.iter_windows(f):
            i = w["i"] + C.OFF[wk]
            if "ml" in w["logs"] and i in half:
                rep = C.ml_replay(w["logs"]["ml"], i, Controller, DeciderSession, cfg, np)
                X[half[i]][sp["stratum"][str(i)]] += [x for x in rep if x["playing"] and x["k"] >= 4]
    out = {"B_s": B_S}
    for h in "AB":
        for s in ("slow", "normal"):
            v = sorted(x["own_thr"] / x["q20"] for x in X[h][s] if x["replay"] >= 1 and x["buf"] < B_S and x["own_thr"])
            out[f"{h}_{s}"] = {"n_decisions": len(X[h][s]), "n_eligible": len(v),
                               "Q20_x": round(v[len(v) // 5], 4) if v else None, "median_x": round(st.median(v), 4) if v else None,
                               "share_x_below_1": round(sum(t < 1 for t in v) / len(v), 4) if v else None}
    q = out["A_slow"]["Q20_x"]
    out["m_raw"] = round(1 / q - 1, 4)
    out["m"] = round(round((1 / q - 1) / 0.05) * 0.05, 2)
    (Path(a.out) / "FIT_MARGIN.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
