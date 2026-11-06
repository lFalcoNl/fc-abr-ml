"""Replay the browser ML's /decide inputs (reconstructed from the request log) through the frozen fcabr controller; compare rungs."""
import json, sys, gzip, glob
sys.path.insert(0, "/home/user/fc-abr-w6/pipeline/r14/fcabr")
from fcabr.adapters import DeciderSession
from fcabr.controller import Controller
CFG = "/home/user/fc-abr-w6/pipeline/r14/fcabr/fcabr/configs/srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch.json"
sp = json.load(open("/home/user/fc-abr-ml/pipeline/r14/w3/r16/calib300_split.json")); A = set(sp["A"])
OFF = {"rp13": 0, "rp9": 100000}
want = [int(x) for x in sys.argv[1:]]
tot = same = 0; firstdiff = []
for lp in sorted(glob.glob("browser/*.logs.jsonl.gz")):
    wk = "rp13" if "_rp13_" in lp else "rp9"
    for line in gzip.open(lp, "rt"):
        w = json.loads(line); i = w["i"] + OFF[wk]
        if (want and i not in want) or (not want and i not in A) or "ml" not in w["logs"]: continue
        lg = w["logs"]["ml"]; rq = lg["extra"]["requests"]; off = rq[0]["end"] - rq[0]["t_end"]
        ff = [e["t"] for e in lg["events"] if e["type"] == "first_frame"][0]
        first = {}
        for r in rq: first.setdefault(r["index"], r)
        seed = int(lg["extra"]["decisions"] and w["logs"]["ml"].get("arm", "") or 0) if False else (w["i"] % 5)
        ds = DeciderSession(Controller.build(seed, CFG))
        n = s = 0; fd = None
        for d in lg["extra"]["decisions"]:
            k = d["k"]; p = first[k - 1]
            ds.record(type("D", (), {"rung": p["rung"], "size_kbit": p["bytes"] * 8 / 1000, "fetch_s": (p["end"] - p["start"]) / 1000, "final_s": (p["end"] - p["start"]) / 1000, "rtt_ms": (p["first_byte"] - p["start"])})())
            playing = k in first and (first[k]["start"] - off) >= ff
            r = ds.decide(d["buffer_s"], playing)
            n += 1; s += r == d["rung"]
            if r != d["rung"] and fd is None: fd = (k, d["rung"], r, d["buffer_s"], playing)
        tot += n; same += s
        if fd: firstdiff.append((i, fd))
print("decisions", tot, "replayed identical", same)
print("first differing decision per window (i, (k, logged, replay, buffer, playing)):", firstdiff[:15], "windows with any diff", len(firstdiff))
