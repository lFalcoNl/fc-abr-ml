#!/usr/bin/env python3
"""R20 smoke condition "lever activity matches the simulator" (plan 5.2): per-window lever activity of an R20 overlay in the trace simulator
(sim15, R19 binding evaluator none_j0 = empty fidelity profile; the same session code as the R20 dev runs: fcabr.pipeline.screen.Stack.session),
on given R19 window ids. Nothing is written into the simulator tree: the window list is a temporary file named lat_all.json (the simulator tree's
committed lists/lat_all_windows.sha256 pins the draw19 npz that R15_SELNPZ points at).

Per window: number of decisions (k >= 1), decisions with the bufw rule in force (a is not None), decisions with a > 0, and the rung sequence; and
`row_match`: whether the session's state block equals the committed simulator row of the same config (--rows), i.e. this replay is the dev run.
    . /home/user/r20_work/cand20/env.sh && $PY pipeline/r20/pilot/sim_activity.py --ids pipeline/r20/pilot/R20P_DRAW.json --config r20b_5 \
        --rows /home/user/r20_work/cand20/runs/r20b_5_A/r20b_5.jsonl --out pipeline/r20/pilot/sim_activity_r20b_5.json
(--ids: a json list of window ids, or R20P_DRAW.json, whose pilot_ids + smoke_ids are used.)
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True)
    ap.add_argument("--config", default="r20b_5")
    ap.add_argument("--tree", default=os.environ.get("TREE", "/home/user/r20_work/cand20/tree"))
    ap.add_argument("--rows", default="", help="committed simulator rows of --config (jsonl) to check that the replay equals the dev run")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tree = Path(a.tree)
    w3 = tree / "pipeline" / "r14" / "w3"
    sys.path.insert(0, str(tree / "pipeline" / "r14" / "fcabr"))
    sys.path.insert(0, str(w3 / "cand15"))
    import run15 as R  # noqa: E402
    import dataclasses
    prof = json.loads((w3 / "r19" / "none_profile.json").read_text())
    R.SCREEN_OPTS_V2 = dataclasses.replace(R.SCREEN_OPTS_V2, **prof.get("common", {}), **prof.get("arms", {}).get("ml", {}))
    from fcabr.pipeline.screen import Stack, raw_row
    from fcabr.variants import named
    idsrc = json.loads(Path(a.ids).read_text())
    ids = sorted(idsrc["pilot_ids"] + idsrc["smoke_ids"]) if isinstance(idsrc, dict) else sorted(int(x) for x in idsrc)
    s, n = (int(x) for x in a.shard.split("/"))
    ids = [i for j, i in enumerate(ids) if j % n == s]
    draw = json.loads((tree / "pipeline" / "r19" / "draw" / "draw19.json").read_text())["windows"]
    wins = [draw[i] for i in ids]
    assert all(int(w["i"]) == i for w, i in zip(wins, ids))
    committed = {}
    if a.rows:
        for line in open(a.rows):
            r = json.loads(line)
            if int(r["i"]) in set(ids):
                committed[int(r["i"])] = r
    with tempfile.TemporaryDirectory() as td:
        lst = Path(td) / "lat_all.json"
        lst.write_text(json.dumps({"windows": wins}))
        stack = Stack(w3, str(lst))
        out = {}
        orig_build = named.build_named
        for w in wins:
            log: list = []

            def build(seed, name, _log=log):
                c = orig_build(seed, name)
                if name != a.config:                       # the overlay's own `under` (r19n) is built through the same function
                    return c
                inner = c.decide

                def decide(obs, _c=c, _inner=inner):
                    if hasattr(_c.risk, "a_last"):
                        _c.risk.a_last = None
                    r = _inner(obs)
                    _log.append([int(obs.k), round(float(obs.buffer_s), 4), bool(obs.playing), int(r), getattr(_c.risk, "a_last", "absent")])
                    return r
                c.decide = decide
                return c
            named.build_named = build
            try:
                sess, _ = stack.session(a.config, w)
            finally:
                named.build_named = orig_build
            row = raw_row(sess, w, a.config)
            rec = {"n_dec": len(log), "n_force": sum(x[4] not in (None, "absent") for x in log),
                   "n_apos": sum(isinstance(x[4], float) and x[4] > 0 for x in log), "dec": log, "stratum": w["stratum"]}
            if int(w["i"]) in committed:
                rec["row_match"] = committed[int(w["i"])]["st"] == json.loads(json.dumps(row["st"]))
            out[str(w["i"])] = rec
    tot = {k: sum(v[k] for v in out.values()) for k in ("n_dec", "n_force", "n_apos")}
    Path(a.out).write_text(json.dumps({"config": a.config, "tree_sha256": named.tree_sha256(a.config), "ids": ids, "totals": tot,
                                       "row_match": {"checked": sum("row_match" in v for v in out.values()), "equal": sum(bool(v.get("row_match")) for v in out.values())},
                                       "windows": out}))
    print("sim_activity", a.config, len(out), tot, flush=True)


if __name__ == "__main__":
    main()
