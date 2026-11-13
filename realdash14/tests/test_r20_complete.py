#!/usr/bin/env python3
"""r20_complete.py --global rules on a fake branch source (no git): R19 K1 single source (the first final row in r20, r20R, r20H order; a later
clean re-play never replaces an earlier ARM failure), re-play candidates = MISSING / HARNESS (attempts < 3) only, HARNESS_PERSIST and ARM final,
slice membership from r20_slices (a slice with no pushed rows is still listed), torn last line skipped.
    python3 -I realdash14/tests/test_r20_complete.py"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import r20_complete as C  # noqa: E402
import r20_slices as SL  # noqa: E402

ARMS = ["ml", "r15", "fugu"]


def row(i, **cls):
    a = {}
    for s in ARMS:
        c = cls.get(s, "ok")
        if c == "missing":
            continue
        a[s] = {} if c == "ok" else ({"error": "x", "harness_error": True, "attempts": 1} if c == "harness" else
                                     {"error": "x", "harness_error": True, "attempts": 3} if c == "persist" else {"error": "did not finish in 1100.0 s"})
    return {"i": i, "rep": 0, "order": ARMS, "arms": a}


def main():
    tmp = Path(tempfile.mkdtemp(prefix="t20c_"))
    ids = list(range(10))
    tier = {"windows": [{"i": i, "browser": True} for i in ids]}
    (tmp / "draw20.json").write_text(json.dumps(tier))
    rng = np.random.default_rng(1)
    np.savez(tmp / "tier.npz", ids=np.array(ids), cap=rng.uniform(200, 9000, size=(10, 240)))
    W = 3
    slice_of = {i: K for K, s in enumerate(SL.split(SL.expected(ids, tmp / "tier.npz", len(ARMS), 100.0), W)) for i in s}
    rows: dict[str, list] = {}

    def put(pre, i, **cls):
        rows.setdefault(f"claude/{pre}-{slice_of[i]}", []).append(row(i, **cls))
    put("r20", 0, fugu="arm")                     # ARM on the first play ...
    put("r20H", 0)                                # ... a later clean re-play must NOT replace it
    put("r20", 1, fugu="harness")                 # HARNESS (attempts < 3): re-play
    put("r20", 2, fugu="persist")                 # HARNESS_PERSIST: final
    put("r20", 3, r15="missing")                  # MISSING arm: re-play
    put("r20", 4, fugu="harness")
    put("r20R", 4)                                # re-play source r20R
    for i in (5, 6, 7):
        put("r20", i)
    # 8, 9 never played
    C.branch_rows = lambda b, fetch: rows.get(b, [])
    out = tmp / "replay"

    class A:
        arms = ",".join(ARMS); tier_json = str(tmp / "draw20.json"); W = 3; fetch = False; replay_out = str(out); windows_npz = str(tmp / "tier")
    src = {}
    real_whole_src = C.whole
    rc = C.whole(A)
    # recompute the per-window source with the same rule, to assert it
    for K in range(W):
        for pre in ("r20", "r20R", "r20H"):
            for r in rows.get(f"claude/{pre}-{K}", []):
                st = C.row_state(r, ARMS)
                if r["i"] not in src and st in C.FINAL:
                    src[r["i"]] = (pre, st)
    assert src[0] == ("r20", "arm_error") and src[4] == ("r20R", "complete") and src[2] == ("r20", "harness_persist"), src
    lists = {int(p.stem): json.loads(p.read_text()) for p in out.glob("*.json")}
    todo = sorted(x for v in lists.values() for x in v)
    assert rc == 1 and todo == [1, 3, 8, 9], todo
    assert all(slice_of[i] == K for K, v in lists.items() for i in v)
    assert C.row_state(row(0, fugu="arm"), ARMS) == "arm_error" and C.row_state(row(2, fugu="persist"), ARMS) == "harness_persist"
    f = tmp / "rows.jsonl"
    f.write_text(json.dumps(row(5)) + "\n" + '{"i": 6, "rep": 0, "arms": {"ml"')       # torn last line
    assert [r["i"] for r in C.read_rows(open(f))] == [5]
    print("TEST_R20_COMPLETE_OK re-play candidates", todo, "(window 0 keeps its first-play ARM failure; window 4 sourced from r20R)")


if __name__ == "__main__":
    main()
