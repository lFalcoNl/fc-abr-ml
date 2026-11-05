"""N3 smoke (no decision): 8 D300 windows, pick vs pick+srch_fs (f100, K76): off-path identity of the pick (vs the stored pick rows is not available on D300,
so: pick twice -> identical; pick+fs counts fs-off decisions and replacement requests).   python3 -I n3_smoke.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run15 as R  # noqa: E402
import screen as S  # noqa: E402

S.LIST = HERE / "lists/d300.json"
wins = [w for w in json.loads(S.LIST.read_text())["windows"] if w["stratum"] == "slow"][:8]
pick = json.loads((HERE / "variants15_k76.json").read_text())["variants"][0]["levers"]
R.init()
mk = S.loader()
fsoff = 0
for w in wins:
    tr = mk(w["set"], w["pos"])
    a = R.ml_session(tr, w["i"] % 5, pick)
    b = R.ml_session(tr, w["i"] % 5, {**pick, "srch_fs": 1})
    c = R.cand15(w["i"] % 5, {**pick, "srch_fs": 1})
    st = lambda x: {k: x.sim15[k] for k in ("redo_requests", "episodes", "fast_switch_checks") if k in x.sim15}   # noqa: E731
    print(w["i"], "pick", st(a), round(sum(a.rebuffer_s), 2), "| N3", st(b), round(sum(b.rebuffer_s), 2), flush=True)
