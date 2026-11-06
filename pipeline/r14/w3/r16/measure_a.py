"""R16: browser timing constants measured on calib300 half A only (LEDGER 'R16 browser-fidelity sim').  Input: extract_browser.py pickle (W1 score_rows at
dff65713 over claude/r14-w1-calib-* logs).  -> r16/measured_A.json: stall floor (buffer at 'waiting'), play request -> first request, transfer time vs
sim15 _download on the same trace (dl_scale = sum ratio of k >= 2, overhead = median excess latency first_byte - start - rtt), req_overhead_s = mean (browser start->end minus sim15 _download incl. RTT) per request k >= 2 (a constant per-request cost: the excess is ~flat in link rate, 20-44 ms), per-arm request dead
time (median gap previous end -> next start while buffer < 6 s, k >= 3; and at k = 1, 2).
  python3 -I r16/measure_a.py BROWSER_PKL"""
import json
import pickle
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ARMS = ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
COMP = {"ml": "ml", "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "robustmpc": "released_robustmpc", "fugu": "released_fugu"}


def main():
    B = pickle.load(open(sys.argv[1], "rb"))
    sp = json.loads((HERE / "calib300_split.json").read_text())
    A = set(sp["A"])
    sys.path.insert(0, str(HERE.parent / "cand15"))
    import run15 as R
    R.init()
    import importlib.util as u
    spc = u.spec_from_file_location("screen", str(HERE.parent / "cand15" / "screen.py")); S = u.module_from_spec(spc); sys.modules["screen"] = S; spc.loader.exec_module(S)
    from abr.eval.simulator import _download, _sample_at
    S.set_list(str(HERE.parent / "cand15" / "lists" / "calib300_rp13.json"))
    mk = S.loader()
    floor, start, ratio_b, ratio_s, lat, tot = [], [], [], [], [], []
    gaps = {a: {"k1": [], "k2": [], "k": []} for a in ARMS}
    for (i, slot), v in sorted(B.items()):
        if i not in A or not v["requests"]:
            continue
        rq = v["requests"]
        off = rq[0]["end"] - rq[0]["t_end"]
        pr = [e["t"] for e in v["events"] if e["type"] == "play_request"][0] + off
        floor += [e["buffer_s"] for e in v["events"] if e["type"] == "waiting" and e.get("buffer_s") is not None]
        start.append((rq[0]["start"] - pr) / 1000)
        gaps[slot]["k1"].append((rq[1]["start"] - rq[0]["end"]) / 1000)
        gaps[slot]["k2"].append((rq[2]["start"] - rq[1]["end"]) / 1000)
        gaps[slot]["k"] += [(rq[k]["start"] - rq[k - 1]["end"]) / 1000 for k in range(3, len(rq)) if rq[k - 1].get("buffer_s") is not None and rq[k - 1]["buffer_s"] < 6]
        tr = mk("rp9" if i >= 100000 else "rp13", i % 100000)
        for k in range(2, len(rq)):
            r = rq[k]
            ts = (r["start"] - pr) / 1000
            rtt = _sample_at(tr, ts).rtt_ms / 1000
            ratio_b.append((r["end"] - r["first_byte"]) / 1000)
            ratio_s.append(_download(tr, ts, r["bytes"] * 8 / 1000, 0.0)[0])
            lat.append((r["first_byte"] - r["start"]) / 1000 - rtt)
            tot.append((r["end"] - r["start"]) / 1000 - _download(tr, ts, r["bytes"] * 8 / 1000, rtt)[0])
    out = {"source": "calib300 half A (r16/calib300_split.json), all arms", "stall_floor_s": float(np.median(floor)), "start_delay_s": float(np.median(start)),
           "dl_scale": float(np.sum(ratio_b) / np.sum(ratio_s)), "overhead_s": float(np.median(lat)),
           "req_overhead_s": float(np.mean(tot)),
           "gaps": {COMP[a]: {"gap1_s": float(np.median(g["k1"])), "gap2_s": float(np.median(g["k2"])), "gap_s": float(np.median(g["k"]))} for a, g in gaps.items()},
           "n": {"waiting": len(floor), "requests": len(lat)}}
    (HERE / "measured_A.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
