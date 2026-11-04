"""sim14 abandonment events of the frozen sw15 ML (seed = rp13 position % 5) on the 240 pre-check windows (burned RP13
week; list notes14/precheck240.json).  For W1's sim-vs-browser abandonment comparison.  Descriptive (LEDGER 4c9d1559).
  python3 -I sim_abandons_precheck.py OUT.jsonl
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIM = HERE.parent / "sim14"
sys.path.insert(0, str(SIM))
import sim14  # noqa: E402

if __name__ == "__main__":
    out = Path(sys.argv[1])
    sim14.configure(SIM / "frozen" / "sw15_variant.json", SIM / "frozen" / "r14_shared_sw15.json")
    sim14.init()
    import puffer6
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    lst = json.loads((SIM / "notes14" / "precheck240.json").read_text())["windows"]
    slow = {p for _, p in lst["slow"]}
    pos = sorted(slow | {p for _, p in lst["normal"]})
    done = {json.loads(x)["pos"] for x in out.read_text().splitlines() if x.strip()} if out.exists() else set()
    rec: list = []
    orig = sim14.run_session

    def run_session(pol, rule, w, first):
        calls = {"n": 0}

        def wrapped(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap):
            f = rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            k = calls["n"]
            calls["n"] += 1
            if f.abandoned:
                rec.append({"k": k, "from": int(rung), "to": int(f.rung), "t0": round(t0, 3), "buffer_s": round(buffer_s, 3),
                            "fired_after_s": round(f.wasted_s, 3), "playing": bool(playing)})
            return f
        return orig(pol, wrapped if rule is not None else rule, w, first)
    sim14.run_session = run_session
    with out.open("a") as fh:
        for p in pos:
            if p in done:
                continue
            w = puffer6.load("rp13", [p])[0]
            rec.clear()
            s = sim14.session("ml", w, p % 5)
            m = sim14.score14.score14(s, sim14.K)
            fh.write(json.dumps({"pos": p, "name": w.name, "seed": p % 5, "slow": p in slow, "abandons_session": int(s.abandons),
                                 "events": list(rec), "stall_count": m["stall_count"], "rebuffer_ratio": m["rebuffer_ratio"]}) + "\n")
            fh.flush()
