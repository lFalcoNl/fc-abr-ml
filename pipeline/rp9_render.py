#!/usr/bin/env python3
"""Render an RP9 look as Markdown tables from its committed record (sealed_rp9/look{k}.json); reads no rows.

    python3 pipeline/rp9_render.py 3
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent / "p9_runs" / "sealed_rp9"
NAMES = {"ttp_mpc": "TTP-MPC", "ttp_mpc6": "TTP-MPC6", "mpc": "MPC", "robustmpc": "RobustMPC", "bola": "BOLA",
         "pensieve_puffer": "Pensieve-Puffer"}


def line(name: str, r: dict) -> str:
    return (f"| {name} | look {r['look']}, {r['n_windows']} windows, level {r['nominal_alpha']} | **{r['decision']}** | "
            f"{r['passed']} of {r['of']} | {', '.join(r['wrong_side']) or 'none'} |")


def main() -> None:
    k = int(sys.argv[1])
    d = json.loads((OUT / f"look{k}.json").read_text())
    print("| Scoring | Look | Decision | Tests passed | Wrong side |\n|---|---|---|---|---|")
    print(line("Registered (seed 9950)", d["real"]))
    if "real_second_seed" in d:
        print(line("Second seed (9951, reported)", d["real_second_seed"]))
    if "sim_not_registered" in d:
        print(line("Simulator, same windows (not registered)", d["sim_not_registered"]))
    print("\n| Comparator | Test | Difference (positive = ML better) | 95% CI | p | Pass |\n|---|---|---|---|---|---|")
    for c, v in d["real"]["comparators"].items():
        for t, x in v["tests"].items():
            ci = x.get("ci") or [float("nan")] * 2
            mark = "yes" if x["pass"] else ("**no, wrong side**" if x.get("wrong_side") else "**no**")
            print(f"| {NAMES.get(c, c)} | {t} ({x['test']}) | {x['diff']:+.4f} | [{ci[0]:+.4f}, {ci[1]:+.4f}] | "
                  f"{x['p']:.4f} | {mark} |")


if __name__ == "__main__":
    main()
