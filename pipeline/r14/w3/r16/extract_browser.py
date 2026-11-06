"""Score W1's calib300 browser logs with W1's score_rows (dff65713) and dump per (window, arm): metrics + per-request + stall events."""
import glob, json, sys, gzip, pickle
from pathlib import Path
R16 = Path(__file__).resolve().parent
sys.path.insert(0, str(R16 / "w1tree" / "realdash14"))
import score_rows as SR
vmaf = json.loads((R16 / "w1tree/pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((R16 / "w1tree/pipeline/r14/media/ssim_table.json").read_text())
OFF = {"rp13": 0, "rp9": 100000}
out = {}
for lp in sorted(glob.glob(str(R16 / "browser/*.logs.jsonl.gz"))):
    wk = "rp13" if "_rp13_" in lp else "rp9"
    for win in SR.iter_windows(Path(lp)):
        arms, bad = SR.score_window(win, vmaf, ssim)
        i = win["i"] + OFF[wk]
        for slot, lg in win["logs"].items():
            ev = lg.get("events") or []
            req = (lg.get("extra") or {}).get("requests") or []
            out[(i, slot)] = {"m": arms.get(slot), "events": [e for e in ev if e.get("type") in ("waiting", "playing", "first_frame", "play_request", "segment_loaded", "stalled", "ended")],
                              "requests": req, "server": lg.get("server"), "link": lg.get("link"), "played_s": lg.get("played_s")}
pickle.dump(out, open(R16 / "browser.pkl", "wb"))
print(len(out), sum(v["m"] is not None for v in out.values()))
