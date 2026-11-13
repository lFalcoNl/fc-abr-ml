"""Dev probe (half A only): play sessions with one config, log decisions, summarize. Not a scored run.
  cd $W3 && $PY -I /home/user/r20_work/cand20/tools2/probe.py LISTNAME IDSFILE CONFIG OUT.json"""
import json, sys
from pathlib import Path
TREE = Path("/home/user/r20_work/cand20/tree")
W3 = TREE / "pipeline/r14/w3"
sys.path.insert(0, str(TREE / "pipeline/r14/fcabr")); sys.path.insert(0, str(W3 / "cand15"))
import numpy as np
import run15, screen
screen.set_list(sys.argv[1]); run15.init(); load = screen.loader()
wins = {w["i"]: w for w in json.loads(Path(screen.LIST).read_text())["windows"]}
from fcabr.adapters import SimPolicy
from fcabr.variants.named import build_named
ids = [int(x) for x in Path(sys.argv[2]).read_text().split()]
cfg = sys.argv[3]; recs = []
for i in ids:
    assert i % 2 == 0
    w = wins[i]; trace = load(w["set"], w["pos"]); ctl = build_named(i % 5, cfg)
    pol = SimPolicy(ctl)
    run15.sim15.run_session15(pol, pol.fetch_rule, trace, ctl.first_rung(), False, run15.SCREEN_OPTS_V2)
    for L in ctl.log:
        recs.append({"i": i, "k": L.k, "buf": L.buffer_s, "last": L.last, "rung": L.rung, "comb": list(map(float, L.combined)),
                     "vals": [list(map(float, v)) for v in L.values]})
json.dump(recs, open(sys.argv[4], "w"))
print("done", len(recs))
