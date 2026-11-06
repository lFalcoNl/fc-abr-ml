"""Per-request table for the R15 ML arm on calib300 browser logs: forecast-scenario predicted time vs browser vs sim-transport."""
import glob, gzip, json, sys, pickle
import numpy as np
S = sys.argv[1]; FC = sys.argv[2]; SPLIT = sys.argv[3]; OUT = sys.argv[4]
sys.path.insert(0, FC)
from fcabr.adapters import DeciderSession
from fcabr.controller import Controller
from fcabr.ttp import CapacityPath, transfer_time
CFG = FC + "/fcabr/configs/srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch.json"
sp = json.load(open(SPLIT)); half = {i: "A" for i in sp["A"]}; half.update({i: "B" for i in sp["B"]})
z = np.load(S + "/calib300_windows.npz"); byname = {str(n): j for j, n in enumerate(z["names"])}
OFF = {"rp13": 0, "rp9": 100000}
rows = []; nwin = 0; same = tot = 0
for lp in sorted(glob.glob(S + "/browser/*.logs.jsonl.gz")):
    wk = "rp13" if "_rp13_" in lp else "rp9"
    names = {}
    for f in glob.glob(S + "/rows/" + lp.split("/")[-1].replace(".logs.jsonl.gz", "")):
        for line in open(f): r = json.loads(line); names[r["i"]] = r["name"]
    print(lp, len(rows), flush=True)
    for line in gzip.open(lp, "rt"):
        w = json.loads(line); i = w["i"] + OFF[wk]
        if "ml" not in w["logs"] or i not in half: continue
        lg = w["logs"]["ml"]; rq = lg["extra"]["requests"]; off = rq[0]["end"] - rq[0]["t_end"]
        ev = lg["events"]; ff = [e["t"] for e in ev if e["type"] == "first_frame"][0]
        pr = [e["t"] for e in ev if e["type"] == "play_request"][0]
        tj = byname[names[w["i"]]]; cap = z["cap"][tj]; rtt = z["rtt"][tj]
        first = {}
        for r in rq: first.setdefault(r["index"], r)
        ctl = Controller.build(w["i"] % 5, CFG); ds = DeciderSession(ctl); nwin += 1
        for d in lg["extra"]["decisions"]:
            k = d["k"]; p = first[k - 1]
            ds.record(type("D", (), {"rung": p["rung"], "size_kbit": p["bytes"] * 8 / 1000, "fetch_s": (p["end"] - p["start"]) / 1000, "final_s": (p["end"] - p["start"]) / 1000, "rtt_ms": (p["first_byte"] - p["start"])})())
            playing = k in first and (first[k]["start"] - off) >= ff
            rr = ds.decide(d["buffer_s"], playing); tot += 1; same += rr == d["rung"]
            if k not in first or rr != d["rung"]: continue
            q = first[k]
            fc = ctl.forecaster.forecast(ctl.history)
            paths = ctl.risk.scenarios(fc)
            rtt_ms = float(ctl.history.rtts_ms[-1]); size = q["bytes"] * 8 / 1000
            pred = [transfer_time(CapacityPath(tuple(float(b) for b in pth), rtt_ms), 0.0, size, rtt_ms / 1000)[0] for pth in paths]
            t0 = (q["start"] - off - pr) / 1000.0
            simt = {}
            for sh in (-0.5, 0.0, 0.5):
                t = max(0.0, t0 + sh); r0 = float(rtt[int(t) % len(rtt)])
                simt[sh] = transfer_time(CapacityPath(tuple(float(c) for c in cap), r0), t, size, r0 / 1000)[0]
            rows.append(dict(i=i, half=half[i], stratum=sp["stratum"][str(i)], k=k, rung=q["rung"], size=size, rtt_ms=rtt_ms,
                             ttfb=(q["first_byte"] - q["start"]) / 1000, br=(q["end"] - q["start"]) / 1000, sim=simt, pred=pred,
                             level=fc.level_kbps, paths=np.asarray(paths, np.float32), buf=d["buffer_s"], t0=t0))
print("windows", nwin, "decisions", tot, "identical", same, "rows", len(rows))
pickle.dump(rows, open(OUT, "wb"))
