"""Sim twin lists of W1's R15 browser calibration slice (claude/r14-w1 96424d36 realdash14/lists/calib300_{meta,rp13,rp9}.json; 300 burned rp13/rp9 windows,
development use only).  One list per week, in W1's order; i = pos (W1's play14 window index), ML instance = pos % 5 (play14 arm 'svc:ml_s{i % 5}'),
stratum from calib300_meta (slow / normal).  Names from the window loader.
  python3 -I lists/build_calib300.py W1_LIST_DIR   -> lists/calib300_rp13.json, lists/calib300_rp9.json"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import screen as S  # noqa: E402
import run15 as R  # noqa: E402

src = Path(sys.argv[1])
meta = json.loads((src / "calib300_meta.json").read_text())
strat = {(s, p): k for k in ("slow", "normal") for s, p in meta[k]}
R.init()
S.set_list(str(HERE / "conf.json"))
mk = S.loader()
for wk in ("rp13", "rp9"):
    f = src / f"calib300_{wk}.json"
    pos = json.loads(f.read_text())
    wins = [{"i": p, "set": wk, "pos": p, "name": mk(wk, p).name, "stratum": strat[(wk, p)], "seed": p % 5} for p in pos]
    out = {"source": f"W1 claude/r14-w1 96424d36 realdash14/lists/calib300_{wk}.json (sha1 {hashlib.sha1(f.read_bytes()).hexdigest()[:8]}) + calib300_meta.json "
                     f"(sha1 {hashlib.sha1((src / 'calib300_meta.json').read_bytes()).hexdigest()[:8]}); burned {wk} data, development use only; "
                     "i = pos, ML instance = pos % 5 as W1's play14", "windows": wins}
    (HERE / f"calib300_{wk}.json").write_text(json.dumps(out, indent=0) + "\n")
    print(wk, len(wins), sum(w["stratum"] == "slow" for w in wins))
