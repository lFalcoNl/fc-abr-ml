"""Identical inputs through both code paths:
 A = browser adapter: decider14.make_session('pensieve') + realplayer13 decider.answer() with the /decide JSON bodies arms.js sends
 B = simulator arm: abr PlayerState updated as sim15._simulate15 does for a svc new-segment download, build_state(v4), pensieve20 PensievePolicy.decide
Input sets: (1) the browser's logged per-decision inputs (pilot 2 rows), (2) the simulator's per-decision inputs (sim15 dump, same windows)."""
import json, os, sys, numpy as np
KIT = sys.argv[1]; SCR = sys.argv[2]
os.environ["RD14_MEDIA_SPEC"] = f"{KIT}/realdash14/media14/media_spec.json"
sys.path.insert(0, f"{KIT}/realdash14")
import decider14 as D
from decider import answer
from abr.eval.simulator import PlayerState, build_state
from abr.policy.lcb import ConformalLCB
from p4 import sim_config
sys.path.insert(0, f"{KIT}/pipeline/r14/pensieve20"); import pensieve20; assert hasattr(pensieve20, "PensievePolicy")
sc = sim_config(True)
def path_A(inputs):
    ms = D.make_session("pensieve", "diag"); ms.warmup()
    answer(ms, {"path": "/decide", "k": 0, "buffer_s": 0.0, "playing": False, "last": None})
    out = []
    for x in inputs:
        r = answer(ms, {"path": "/decide", "k": x["k"], "buffer_s": x["buffer_s"], "playing": x["playing"],
                        "last": {"rung": x["last_rung"], "bytes": x["bytes"], "fetch_s": x["dl_s"], "final_s": x["final_s"], "ttfb_s": x["ttfb_s"], "abandoned": False}})["rung"]
        out.append((r, ms.policy.s.copy()))
    return out
LAD = None
def path_B(inputs):
    global LAD
    ms = D.make_session("pensieve", "diagB"); LAD = ms.ladder                       # same ladder object (media spec sizes) for the sim's bookkeeping
    pol = pensieve20.PensievePolicy([list(r) for r in LAD.real_sizes], 50)
    ps = PlayerState(lcb=ConformalLCB(sc.policy.step_delta)); pol.reset()
    out = []
    for x in inputs:                                                                # sim15: observe = is_new -> size/dl history, last_rung, segment_index
        kbit = x["bytes"] * 8 / 1000.0
        ps.size_history.append(kbit); ps.dl_history.append(x["dl_s"]); ps.last_rtt_ms = x["ttfb_s"] * 1000
        tp = kbit / x["dl_s"]; ps.lcb.update(tp); ps.tp_history.append(tp); ps.last_rung = x["last_rung"]; ps.segment_index = x["k"]
        ps.buffer_s, ps.playing = x["buffer_s"], x["playing"]
        r = pol.decide(build_state(ps, None, sc.feature.window, None, "v4", LAD))
        out.append((r, pol.s.copy()))
    return out
S = json.load(open(f"{SCR}/pens_sessions.json")); SIM = json.load(open(f"{SCR}/sim_states.json"))
res = {}
for label, sets in (("browser_inputs", [([{"k": d[0], "buffer_s": d[1], "playing": d[2], "last_rung": d[6], "bytes": d[7], "dl_s": d[8], "final_s": d[9], "ttfb_s": d[10]} for d in o["dec"]],
                                          [d[3] for d in o["dec"]]) for o in S]),
                    ("sim_inputs", [([{"k": j + 1, "buffer_s": x["buffer_s"], "playing": True, "last_rung": x["last_rung"], "bytes": x["kbit"] * 125.0, "dl_s": x["dl_s"],
                                       "final_s": x["dl_s"], "ttfb_s": x["rtt_ms"] / 1000} for j, x in enumerate(SIM[str(o["i"])]["decisions"])],
                                     [x["rung"] for x in SIM[str(o["i"])]["decisions"]]) for o in S])):
    n = dA = dB = dAB = 0; smax = 0.0; sref = 0.0
    for idx, (inp, logged) in enumerate(sets):
        A = path_A(inp); B = path_B(inp)
        for j, ((ra, sa), (rb, sb), rl) in enumerate(zip(A, B, logged)):
            n += 1; dA += ra != rl; dB += rb != rl; dAB += ra != rb; smax = max(smax, float(np.abs(sa - sb).max()))
            if label == "sim_inputs":
                sref = max(sref, float(np.abs(np.array(SIM[str(S[idx]["i"])]["decisions"][j]["s"]) - sa).max()))
    res[label] = {"sessions": len(sets), "decisions": n, "adapter_vs_logged": dA, "simpath_vs_logged": dB, "adapter_vs_simpath": dAB,
                  "max_abs_state_diff_adapter_vs_simpath": smax, **({"max_abs_state_diff_adapter_vs_sim15_dump": sref} if label == "sim_inputs" else {})}
print(json.dumps(res, indent=1))
json.dump(res, open(f"{SCR}/both_paths.json", "w"), indent=1)
