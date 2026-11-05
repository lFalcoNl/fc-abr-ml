"""Runner sanity check (audit-1 scale-out): replay srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm on 3 SEL windows with the window's own seed and require the
per-index copies and playhead to equal the committed rows (runs/sel_v2) bit for bit.  Needs R15_SELNPZ.   python3 -I runner_check.py"""
import glob
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import screen as S  # noqa: E402
import run15 as R  # noqa: E402

A = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm"
S.set_list("sel")
R.init()
mk = S.loader()
S.VARIANTS.update({v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]})
rows = {json.loads(l)["i"]: json.loads(l) for f in glob.glob(str(HERE / f"runs/sel_v2/{A}.s*of3.jsonl")) for l in open(f)}
ok = 0
W = (0, 61, 300)
for w in [w for w in json.loads(S.LIST.read_text())["windows"] if w["i"] in W]:
    _, _, st = S.play_one_v2(mk(w["set"], w["pos"]), A, w["seed"])
    ok += st["copies"] == rows[w["i"]]["st"]["copies"] and st["playhead"] == rows[w["i"]]["st"]["playhead"]
print(f"RUNNER CHECK {'OK' if ok == len(W) else 'FAIL'} {ok}/{len(W)}")
sys.exit(0 if ok == len(W) else 1)
