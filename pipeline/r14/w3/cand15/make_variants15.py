"""Writes variants15.json: the 18-variant grid, each new lever alone on an anchor grid point, each alone on sw15, and pairwise combinations.
  python3 -I make_variants15.py [--anchor c1_g8_q0.36]     (re-run with the best grid point once the grid is scored)"""
import argparse
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402


def key_of(lv):
    n = C.norm_levers(lv)
    k = f"c{n['repl_scale']:g}_g{'none' if n['repl_guard'] is None else int(n['repl_guard'])}_q{n['qc_s']:g}"
    if n["bola_floor"] is not None:
        k += f"_bf{int(n['bola_floor'])}"
    if n["step_up"] is not None:
        k += f"_su{int(n['step_up'])}d{n['dwell_s']:g}{n['step_scope'][0]}"
    if n["chance_eps"] is not None:
        k += f"_ce{n['chance_eps']:g}"
    return k


ap = argparse.ArgumentParser()
ap.add_argument("--anchor", default="c1_g8_q0.36")
a = ap.parse_args()
grid = [dict(repl_scale=c, repl_guard=g, qc_s=q) for c, g, q in itertools.product((0.0, 0.5, 1.0), (None, 8, 12), (0.0, 0.36))]
anchor = next(g for g in grid if key_of(g) == a.anchor)
new = {"bf8": {"bola_floor": 8}, "bf12": {"bola_floor": 12},
       **{f"su1d{d}{s[0]}": {"step_up": 1, "dwell_s": d, "step_scope": s} for d in (0, 4, 8) for s in ("slow", "always")},
       **{f"ce{e}": {"chance_eps": e} for e in (0.02, 0.05, 0.1)}}
vs = list(grid)
vs += [{**anchor, **v} for v in new.values()]                                   # each new lever alone on the anchor
vs += [v for k, v in new.items() if k in ("bf8", "su1d4s", "ce0.05")]           # alone on sw15
pairs = [("bf8", "su1d4s"), ("bf12", "su1d4s"), ("bf8", "ce0.05"), ("bf12", "ce0.05"), ("su1d4s", "ce0.05"), ("su1d4a", "ce0.05")]
vs += [{**anchor, **new[x], **new[y]} for x, y in pairs]                         # pairwise on the anchor
seen, out = set(), []
for v in vs:
    n = C.norm_levers(v)
    k = key_of(n)
    if k not in seen:
        seen.add(k)
        out.append({"name": k, "levers": n})
doc = {"anchor": a.anchor, "n": len(out), "variants": out}
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(out), "variants, anchor", a.anchor)
