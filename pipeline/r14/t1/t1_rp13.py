"""R14 T1: RP13's real-browser abandonments of the ML (r11c), labelled with the trace counterfactual (BURNED week
2023-12-01..07, development data; LEDGER burn event af1f6bf).  Descriptive only (LEDGER hypothesis 039efc2): RP13 ran
without RP13_CHECKLOG, so the trigger's per-second inputs were never logged.

Per ML download above rung 0 while playing: window, seed, segment, decided rung, buffer at request, real fetch time,
whether r11c abandoned and at which second, and the trace's fetch time of the original rung from the request
(``_deliver`` on the window's capacity, round trip = 2 x the link's one-way delay).  The label "would have stalled if
continued" is trace_fetch > buffer (and, as a sensitivity, trace_fetch x the session's median real/trace ratio of its
own completed downloads).  The trace label's accuracy is measured on the downloads that WERE continued (all arms).
"""
from __future__ import annotations

import gzip
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MAIN = Path("/home/user/fc-abr")
for p in (str(MAIN / "abr_v2" / "src"), str(MAIN / "pipeline")):
    sys.path.insert(0, p)
OUT = HERE / "results"
SH = MAIN / "pipeline" / "p13_runs" / "sealed_rp13" / "shards"


def windows(idx: list[int]) -> dict[int, object]:
    import datetime as dt
    import puffer6
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    return dict(zip(idx, puffer6.load("rp13", idx), strict=True))


def main() -> None:
    from abr.config import Config
    from abr.eval.abandon import _deliver
    lad = Config().ladder
    sessions = []
    for f in sorted(SH.glob("m*.logs.jsonl.gz")):
        for line in gzip.open(f, "rt"):
            sessions.append(json.loads(line))
    names = {}
    for f in sorted(SH.glob("m*.jsonl")):
        for line in f.open():
            r = json.loads(line)
            names[r["i"]] = (r["name"], dict(r["order"])["ml"])
    idx = sorted(names)
    wins = windows(idx)
    assert all(wins[i].name == names[i][0] for i in idx), "window names differ from RP13's rows"
    rows, calib, sizes_ok = [], defaultdict(list), []
    for s in sessions:
        i = s["i"]
        win = wins[i]
        for arm, lg in s["logs"].items():
            rtt = 2.0 * lg["link"]["delay_ms"] / 1000.0
            ratios = []
            recs = []
            for x in lg["log"]:
                k = int(x["k"])
                rung = int(x["abandoned_info"]["from"]) if x["abandoned"] else int(x["rung"])
                if rung == 0 or k == 0:
                    continue
                sz = lad.real_sizes[rung]
                size = float(sz[k % len(sz)])
                if not x["abandoned"]:
                    sizes_ok.append(abs(size - x["bytes"] * 8 / 1000.0) < 1e-6 * max(1.0, size))
                t0, bb = float(x["request_t"]), float(x["buffer_before_s"])
                e, _, _ = _deliver(win, t0, size, rtt, True)
                ftr = e - t0
                if not x["abandoned"]:
                    if ftr > 1.0:
                        ratios.append(float(x["fetch_s"]) / ftr)
                    calib[arm].append((float(x["fetch_s"]) > bb, ftr > bb, bb))
                recs.append((k, rung, size, bb, float(x["fetch_s"]), bool(x["abandoned"]),
                             (x["abandoned_info"] or {}).get("at_s"), ftr))
            if arm != "ml":
                continue
            rat = statistics.median(ratios) if ratios else 1.0
            for k, rung, size, bb, fs, ab, at_s, ftr in recs:
                rows.append({"i": i, "seed": names[i][1], "k": k, "rung": rung, "size_kbit": size, "buffer_s": bb,
                             "fetch_real_s": fs, "abandoned": ab, "at_s": at_s, "fetch_trace_s": ftr,
                             "session_ratio": rat, "stall_cont_trace": max(0.0, ftr - bb),
                             "stall_cont_ratio": max(0.0, ftr * rat - bb), "stall_real": max(0.0, fs - bb)})
    OUT.mkdir(parents=True, exist_ok=True)
    with gzip.open(OUT / "rp13_ml_downloads.jsonl.gz", "wt") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")
    ab = [r for r in rows if r["abandoned"]]
    res = {"sessions": len(sessions), "ml_downloads_above_rung0": len(rows), "ml_abandons": len(ab),
           "abandons_per_window": round(len(ab) / len(sessions), 4),
           "fire_second_hist": dict(sorted(Counter(r["at_s"] for r in ab).items())),
           "abandons_false_by_trace": sum(r["stall_cont_trace"] == 0 for r in ab),
           "abandons_false_by_trace_x_ratio": sum(r["stall_cont_ratio"] == 0 for r in ab),
           "abandons_where_abandoning_stalled": sum(r["stall_real"] > 0 for r in ab),
           "ladder_size_matches_logged_bytes": f"{sum(sizes_ok)}/{len(sizes_ok)}",
           "continued_downloads_stalled_real": sum(r["stall_real"] > 0 for r in rows if not r["abandoned"])}
    cal = {}
    for arm, v in calib.items():
        a = np.array([(p, q) for p, q, _ in v])
        tp = int((a[:, 0] & a[:, 1]).sum())
        cal[arm] = {"continued": len(a), "real_stalled": int(a[:, 0].sum()), "trace_says_stalled": int(a[:, 1].sum()),
                    "both": tp, "trace_missed_real_stall": int((a[:, 0] & ~a[:, 1]).sum()),
                    "trace_false_stall": int((~a[:, 0] & a[:, 1]).sum())}
    res["trace_label_calibration_on_continued_downloads"] = cal
    (OUT / "rp13_summary.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
