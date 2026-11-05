"""Simulate dashjs_bola / dashjs_throughput on the burned windows; per-window reductions -> results/sim_<cfg>.json.
   python3 -I run_sim.py CFG [WINDOWS.json]   CFG: name in CFGS (opts_v2 overrides)"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import v1lib as V

CFGS = {
    "old": {},                                            # SCREEN_OPTS_V2 (replace, abandon_block, qc 0.36, dashjs14, v2 logging)
    "sim14like": dict(replace=False, abandon_block=False, qc_delay_s=0.0),
    "repl_noqc": dict(qc_delay_s=0.0),
    "fix": dict(bola_fix=True),
}

def main():
    cfg = sys.argv[1]
    wl = json.load(open(sys.argv[2]))
    B = json.load(open(Path(__file__).resolve().parent / "results" / "browser.json"))
    o = V.opts_v2(**CFGS[cfg])
    out = {}
    t0 = time.time()
    for x in wl:
        key = f"{x['set']}:{x['pos']}"
        if len(B[key]) < 2:
            continue
        out[key] = {}
        for arm in ("dashjs_bola", "dashjs_throughput"):
            s = V.run(arm, x["set"], x["pos"], o)
            r = V.sim_reduce(s)
            r["dig"] = V.digest(s)
            if arm == "dashjs_bola" or True:
                pol = V.sim_init()["sim15"].sim14._D["pols"].get(f"dj14_{arm}")
                r["reasons"] = list(pol.reasons) if pol else []
            out[key][arm] = r
    (Path(__file__).resolve().parent / "results" / f"sim_{cfg}.json").write_text(json.dumps(out))
    print(cfg, len(out), "windows", round(time.time() - t0), "s")

main()
