"""Offline replay of the R19n forecaster on the R19 BROWSER histories of the ML arm (ml_calls.json), against the trace capacity.
Per decision k>=1: forecast table (15 x 12) from the History the browser decider had (first-completed request per index), realised mean capacity over the
forecast horizons from the decision time, buffer, rung chosen.  Per new-segment download: size, goodput, transfer goodput, mean trace capacity during the
download, idle gap before the request.  Output: out/browser_fc_<tag>.npz
  python3 scripts/browser_replay.py TAG PARITY(0|1|all) STRATUM(slow|normal|all) [MAXN]"""
import json
import sys
from pathlib import Path

import numpy as np

DF = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DF / "tree/pipeline/r14/fcabr"))
from fcabr.config import CONFIGS, load_config  # noqa: E402
from fcabr.forecaster import build_forecaster  # noqa: E402
from fcabr.state import Download, History  # noqa: E402

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"


def main():
    tag, par, strat = sys.argv[1], sys.argv[2], sys.argv[3]
    maxn = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    cfg = load_config(CONFIGS / f"{BASE}.json")
    fcs = [build_forecaster(cfg, s) for s in range(5)]
    grid = np.asarray(fcs[0].net.grid_s, float)
    z = np.load(DF / "tree/pipeline/r19/draw/draw19_windows.npz", allow_pickle=True)
    cap = z["cap"]
    W = {w["i"]: w for w in json.load(open("/home/user/desc_work/work/windows.json"))}
    calls = json.load(open("/home/user/desc_work/work/ml_calls.json"))
    dec_rows, rates, real, dl_rows = [], [], [], []
    n = 0
    for key in sorted(calls, key=int):
        i = int(key)
        if par != "all" and i % 2 != int(par):
            continue
        if strat != "all" and W[i]["stratum"] != strat:
            continue
        v = calls[key]
        t0 = next((e["t"] for e in v["ev"] if e["type"] == "play_request"), None)
        if t0 is None or not v["requests"]:
            continue
        n += 1
        if n > maxn:
            break
        c = np.tile(cap[i], 4)
        cum = np.concatenate([[0.0], np.cumsum(c)])
        tt = np.arange(len(cum), dtype=float)

        def mcap(a, b):
            b = max(b, a + 1e-3)
            return (np.interp(b, tt, cum) - np.interp(a, tt, cum)) / (b - a)

        first_start, done, prev_end = {}, {}, None
        order = []
        for r in v["requests"]:
            te = (r["t_end"] - t0) / 1000.0
            ts = te - (r["end"] - r["start"]) / 1000.0
            idx = r["index"]
            first_start.setdefault(idx, ts)
            new = idx not in done
            if new:
                done[idx] = dict(rung=r["rung"], size=r["bytes"] * 8 / 1000.0, fetch=te - first_start[idx], final=(r["end"] - r["start"]) / 1000.0,
                                 ttfb=(r["first_byte"] - r["start"]) / 1000.0, te=te, ts=ts)
                order.append(idx)
            d = (r["end"] - r["start"]) / 1000.0
            tf = (r["end"] - r["first_byte"]) / 1000.0
            sz = r["bytes"] * 8 / 1000.0
            dl_rows.append((i, idx, r["rung"], sz, d, tf, (r["first_byte"] - r["start"]) / 1000.0, ts, mcap(max(ts, 0), max(te, 0.001)),
                            -1.0 if prev_end is None else ts - prev_end, 1.0 if new else 0.0, r["buffer_s"] if r["buffer_s"] is not None else -1.0))
            prev_end = te
        decs = {d["k"]: d for d in v["decisions"]}
        h = History()
        fc = fcs[i % 5]
        for k in range(1, len(order) + 1):
            if order[k - 1] != k - 1 or k not in decs:
                break
            d = done[k - 1]
            h.add(Download(d["size"], d["fetch"], d["ttfb"] * 1000.0, d["size"] / d["final"] if d["final"] > 1e-9 else 0.0))
            f = fc.forecast(h)
            t = max(d["te"], 0.0)
            dec_rows.append((i, k, t, decs[k]["buffer_s"], d["rung"], decs[k]["rung"], f.level_kbps, 1.0 if W[i]["stratum"] == "slow" else 0.0))
            rates.append(np.asarray(f.rates, np.float32))
            real.append([mcap(t, t + g) for g in grid])
    np.savez_compressed(DF / f"out/browser_fc_{tag}.npz", dec=np.asarray(dec_rows, float), rates=np.stack(rates), real=np.asarray(real, np.float32),
                        dl=np.asarray(dl_rows, float), grid=grid,
                        dec_cols=np.asarray(["i", "k", "t", "buffer_s", "last_rung", "rung", "level", "slow"]),
                        dl_cols=np.asarray(["i", "index", "rung", "size_kbit", "dur_s", "transfer_s", "ttfb_s", "t_start", "cap_during", "gap_before_s", "is_new", "buffer_s"]))
    print("sessions", n - (n > maxn), "decisions", len(dec_rows), "downloads", len(dl_rows))


if __name__ == "__main__":
    main()
