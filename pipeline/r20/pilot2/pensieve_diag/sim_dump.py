"""Dump per-decision Pensieve state of the sim15 arm (as run_pensieve / screen.play_one_v2) for the pdiag_ids windows."""
import json, sys
from pathlib import Path
TREE = Path("/home/user/r20_work/cand20/tree")
W3 = TREE / "pipeline/r14/w3"
sys.path[:0] = [str(TREE / "pipeline/r14/fcabr"), str(W3 / "cand15"), str(W3 / "sim15"), str(W3 / "sim14"), str(TREE / "pipeline/r14/pensieve20")]
import numpy as np
import run15, screen, sim14
screen.set_list("pdiag_ids"); run15.init(); load = screen.loader()
import pensieve20, released14 as rel
from abr.config import Config
lad = Config().ladder
wins = {w["i"]: w for w in json.loads(Path(screen.LIST).read_text())["windows"]}
pol = pensieve20.PensievePolicy([list(r) for r in lad.real_sizes], sim14.K)
d0 = pol.decide
cur = []
def decide(st):
    r = d0(st)
    cur.append({"last_rung": int(st.last_rung), "buffer_s": float(st.buffer_s), "kbit": float(st.size_history_kbit[-1]),
                "dl_s": float(st.download_history_s[-1]), "rtt_ms": float(st.rtt_ms), "rung": int(r), "s": pol.s.tolist(), "p": pol.last_probs.tolist()})
    return r
pol.decide = decide
out = {}
for i in sorted(wins):
    w = wins[i]; tr = load(w["set"], w["pos"]); cur = []
    s = run15.sim15.run_session15(pol, rel.fetch_none, tr, 2, False, run15.SCREEN_OPTS_V2)
    rtt = [float(x.rtt_ms) for x in tr.samples[:400]]
    bw = [float(x.bandwidth_kbps) for x in tr.samples[:400]]
    out[i] = {"rungs": list(s.rungs), "first_copy": [c[0][0] for c in s.sim15["copies"]], "decisions": cur, "rtt_ms": rtt, "bw_kbps": bw,
              "tick_s": tr.tick_s, "stratum": w.get("stratum"), "startup_s": s.startup_s, "rebuf": list(s.rebuffer_s), "seq": s.sim15["seq"]}
json.dump(out, open(sys.argv[1], "w"))
print("done", len(out))
