"""Pensieve arm in sim15 (R19 evaluator, SCREEN_OPTS_V2): (a) decision latency of policy.decide() over the decisions of N sessions
(same windows / method as cand20/tools/latency.py: list lat_all, one process, one thread), (b) a decision dump for the browser-adapter
parity check (per decision: rung, buffer, size and fetch time of the last download, chosen rung).
  . cand20/env.sh; cd $W3 && $PY -I sim_latency_dump.py IDSFILE NSESS OUT.json"""
import json, sys, time
from pathlib import Path
TREE = Path("/home/user/r20_work/cand20/tree")
W3 = TREE / "pipeline/r14/w3"
sys.path[:0] = [str(TREE / "pipeline/r14/fcabr"), str(W3 / "cand15"), str(W3 / "sim15"), str(W3 / "sim14"), str(TREE / "pipeline/r14/pensieve20")]
import numpy as np
import run15, screen, sim14
screen.set_list("lat_all"); run15.init(); load = screen.loader()
import pensieve20, released14 as rel
from abr.config import Config
lad = Config().ladder
wins = {w["i"]: w for w in json.loads(Path(screen.LIST).read_text())["windows"]}
ids = [int(x) for x in Path(sys.argv[1]).read_text().split()][: int(sys.argv[2])]
pol = pensieve20.PensievePolicy([list(r) for r in lad.real_sizes], sim14.K)
ts, dump = [], []
d0 = pol.decide
cur = []
def decide(st):
    t = time.perf_counter(); r = d0(st); ts.append(time.perf_counter() - t)
    cur.append({"last_rung": int(st.last_rung), "buffer_s": float(st.buffer_s), "playing": bool(st.playing), "kbit": float(st.size_history_kbit[-1]),
                "dl_s": float(st.download_history_s[-1]), "rung": int(r)})
    return r
pol.decide = decide
for i in ids:
    w = wins[i]; tr = load(w["set"], w["pos"]); cur = []
    s = run15.sim15.run_session15(pol, rel.fetch_none, tr, 2, False, run15.SCREEN_OPTS_V2)
    dump.append({"i": i, "rungs": list(s.rungs), "decisions": cur})
t = np.asarray(ts) * 1000
out = {"n_decisions": len(t), "n_sessions": len(ids), "mean_ms": float(t.mean()), "p50_ms": float(np.percentile(t, 50)), "p95_ms": float(np.percentile(t, 95)),
       "p99_ms": float(np.percentile(t, 99)), "max_ms": float(t.max()), "max_ms_excl_first_call": float(t[1:].max())}
print(json.dumps(out))
json.dump({"latency": out, "sessions": dump}, open(sys.argv[3], "w"))
