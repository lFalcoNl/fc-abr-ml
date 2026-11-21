#!/usr/bin/env python3
"""RP9 descriptive checks (not registered; promised in Amendments 1, 3, 4 and 5), from a look's committed rows.

    python3 pipeline/rp9_describe.py 3      # reads sealed_rp9/rows_look3.jsonl (written by the look); writes look3_descriptive.json

Run only after look k is committed: it reads the rows that look scored, never unscored rows.
- Amendment 1: the media/host split, windows 0..999 (original media, one host) against later windows.
- Amendments 3-5: by machine (the machine that played each window under the plan in p9_runs/rp9_shards.json), each
  policy's mean Part B metrics, real-minus-simulated QoE, browser hiccups and cpu_busy, and ML-minus-comparator QoE.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
import gate_rp9 as g  # noqa: E402

METRICS = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "startup_s", "bitrate_mbps")
POLICIES = ("ttp_mpc", "robustmpc", "pensieve_puffer", "mpc", "bola", "ttp_mpc6", "ml")
DIFFS = ("qoe_lin", "stall_count", "stalled", "rebuffer_s")


def summary(rows: list[dict]) -> dict:
    out: dict = {"n": len(rows)}
    if not rows:
        return out
    for pol in POLICIES:
        m = {k: round(sum(r["real"][pol][k] for r in rows) / len(rows), 4) for k in METRICS}
        m["real_minus_sim_qoe"] = round(sum(r["real"][pol]["qoe_lin"] - r["sim"][pol]["qoe_lin"] for r in rows) / len(rows), 4)
        m["hiccups"] = round(sum(r["hiccups"].get(pol, 0) for r in rows) / len(rows), 4)
        m["cpu_busy"] = round(sum(r["cpu_busy"].get(pol, 0) for r in rows) / len(rows), 4)
        out[pol] = m
    out["ml_minus"] = {pol: {k: round(out["ml"][k] - out[pol][k], 4) for k in DIFFS} for pol in POLICIES[:-1]}
    return out


def machine_of(i: int, plan: dict, before: set[int], moved: dict[int, int] | None) -> str:
    if i in before:
        return "orig" if i < 1000 else "m0-single"
    return f"m{g.owner(i, plan['machines'], plan.get('machines_below_2000'), moved)}"


def main() -> None:
    k = int(sys.argv[1])
    rows = g.read_rows(g.OUT / f"rows_look{k}.jsonl")
    plan = g.plan()
    sw = g.OUT / "rows_switchover.jsonl"
    before = {int(re.match(r'\{"i": (\d+)', x).group(1)) for x in sw.read_text().splitlines() if x.strip()}
    moved = g.moved_windows(plan, before)
    parts = {"windows_0_999": [r for r in rows if r["i"] < 1000],
             "windows_1000_1999": [r for r in rows if 1000 <= r["i"] < 2000]}
    if any(r["i"] >= 2000 for r in rows):
        parts["windows_2000_2999"] = [r for r in rows if r["i"] >= 2000]
    by: dict[str, list[dict]] = {}
    for r in rows:
        by.setdefault(machine_of(r["i"], plan, before, moved), []).append(r)
    order = ["orig", "m0-single"] + [f"m{m}" for m in range(plan["machines"])]
    out = {"amendment1": {name: summary(rs) for name, rs in parts.items()},
           "by_machine": {name: summary(by[name]) for name in order if name in by}}
    if moved and any(r["i"] in moved for r in rows):
        out["amendment5_moved_windows_scored"] = sum(1 for r in rows if r["i"] in moved)
    dest = g.OUT / f"look{k}_descriptive.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")
    print(f"wrote {dest.relative_to(PIPE.parent)}")


if __name__ == "__main__":
    main()
