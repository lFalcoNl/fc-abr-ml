#!/usr/bin/env python3
"""R14 browser pilots on RP9's week (development data only: burned since R11-start).

    cd abr_v2 && python ../realplayer14/pilot14.py --windows pool --tag p14_pool [--lanes 8]
    cd abr_v2 && python ../realplayer14/pilot14.py --windows ablation --tag p14_ablation [--lanes 8]

``--windows`` picks the rp9 positions, ``--slots`` the policies every window plays (default: the preset's own):

  pool       rp9 positions 0, 5, 10, ... (``step5``: 600 windows, chosen by position alone, never by an outcome) with the
             ``pool`` slots: the ML (seed i mod 5) and every comparator of ``control.COMPARATORS`` (R13's six, TTP-MPC and the
             three stall-conservative specs). This measures the R14 pool in the R14 harness (F-rp13risk-4).
  ablation   the 160 windows of ``realplayer11/runs/r10b_extra.indices.json`` plus every 37th window from 18 (81 windows;
             3 coincide, 238 distinct) with the ``ablation`` slots (those 160 were picked by the ML's outcome: use for the
             decomposition only, never as a pool estimate). Six slots per window, the seed of window i being i mod 5:
               ml = full ML | a1 = ML planner under rule A1 | ttpt = TTP-MPC + the ML's trigger | ttpa = TTP-MPC under A1 |
               rmpct = RobustMPC + the ML's trigger | rmpc = RobustMPC under A1.
             Contrasts (AUDIT_R14 6.3): ml - a1, ml - ttpt, ttpt - ttpa, rmpct - rmpc.
  stepN / PATH   every Nth rp9 position / a JSON list of positions.

Rows: ``realplayer14/runs/<tag>.jsonl`` (resumable), with ``<tag>.indices.json`` (the list: window j of the rows is rp9
position indices[j]) and ``<tag>.meta.json`` (preset, slots, lanes). Never run on the coordinator or on main.

SEALED_OK: ``puffer6.load`` refuses a split that is not one of its OPEN ones unless ``puffer6.SEALED_OK`` is set; "rp9" is
not in OPEN (it was a registered look) although its week has been development data since R11-start. ``load_rp9`` therefore
sets the flag for the one call that loads the split "rp9" and clears it again; any other split name is refused here.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    """$FCABR_REPO, else the nearest ancestor of this file that holds pipeline/lock_r13.py (never a hard-coded checkout)."""
    env = os.environ.get("FCABR_REPO")
    if env:
        return Path(env)
    for d in HERE.parents:
        if (d / "pipeline" / "lock_r13.py").exists():
            return d
    raise SystemExit("cannot find the repository: set FCABR_REPO")


ROOT = find_root()
for p in (str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline"), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

PRESETS = {"pool": ("step5", "pool"), "ablation": ("ablation", "ablation")}      # preset -> (indices spec, slots)


def indices(spec: str) -> list[int]:
    if spec in PRESETS:
        spec = PRESETS[spec][0]
    if spec == "ablation":
        a = json.loads((ROOT / "realplayer11" / "runs" / "r10b_extra.indices.json").read_text())
        return sorted(set(a) | set(range(18, 3000, 37)))
    if spec.startswith("step"):
        return list(range(0, 3000, int(spec[4:])))
    return [int(x) for x in json.loads(Path(spec).read_text())]


def slots_ablation(idx: list[int], cand: str = "r11c") -> dict[str, Any]:
    return {"ml": lambda j: f"{cand}:ml_s{idx[j] % 5}",
            "a1": lambda j: f"a1:{cand}:ml_s{idx[j] % 5}",
            "ttpt": lambda j: f"trig:ttp_mpc:s{idx[j] % 5}",
            "ttpa": "a1:ttp_mpc",
            "rmpct": lambda j: f"trig:robustmpc:s{idx[j] % 5}",
            "rmpc": "robustmpc"}


def slots_pool(idx: list[int], cand: str = "r11c") -> dict[str, Any]:
    """The ML (seed idx[j] mod 5) and every comparator of the R14 roster, each under its own default rule."""
    import control
    return {"ml": lambda j: f"{cand}:ml_s{idx[j] % 5}", **{c: c for c in control.COMPARATORS}}


def slots_for(idx: list[int], cand: str = "r11c", kind: str = "ablation") -> dict[str, Any]:
    if kind == "ablation":
        return slots_ablation(idx, cand)
    if kind == "pool":
        return slots_pool(idx, cand)
    raise SystemExit(f"--slots must be pool or ablation, not {kind!r}")


def load_rp9(idx: list[int]) -> list[Any]:
    """rp9 windows at ``idx``; the only caller of ``puffer6.SEALED_OK = True`` (see the module docstring)."""
    import gate_rp9 as g
    import puffer6
    split = "rp9"
    assert split == "rp9"
    puffer6.FIRST_DAY[split], puffer6.KEEP6[split] = g.first_day(), g.WINDOWS      # burned since R11-start
    puffer6.SEALED_OK = True
    try:
        return puffer6.load(split, idx)
    finally:
        puffer6.SEALED_OK = False


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--windows", required=True, help="pool | ablation | stepN | a JSON file of rp9 positions")
    ap.add_argument("--slots", choices=["pool", "ablation"], default=None, help="default: the preset's, else pool")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--lanes", type=int, default=8)
    ap.add_argument("--ml", default="r11c")
    a = ap.parse_args(argv)
    idx = indices(a.windows)
    kind = a.slots or PRESETS.get(a.windows, (None, "pool"))[1]
    slots = slots_for(idx, a.ml, kind)
    wins = load_rp9(idx)
    from play import play
    out = HERE / "runs"
    out.mkdir(exist_ok=True)
    (out / f"{a.tag}.indices.json").write_text(json.dumps(idx))
    (out / f"{a.tag}.meta.json").write_text(json.dumps({"windows": a.windows, "slots": kind, "lanes": a.lanes, "ml": a.ml,
                                                         "n_windows": len(idx), "split": "rp9"}))
    t0 = time.time()
    try:
        rows = play(wins, slots, a.lanes, out / f"{a.tag}.jsonl", order_seed=14)
    except RuntimeError as e:
        print(f"lane failure: {e}", flush=True)
        os._exit(3)
    print(f"{len(rows)} windows, {time.time() - t0:.0f} s this run", flush=True)


if __name__ == "__main__":
    main()
