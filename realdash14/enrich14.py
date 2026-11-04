#!/usr/bin/env python3
"""Resolve the drawn list ids to week windows (coordinator step, once; the output is committed and hashed, workers never classify).

    cd abr_v2 && PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14 python ../realdash14/enrich14.py --week rp13 --n 3000 --seed SEED --out idmap14.json

W4's draw14 writes list ids 0..N-1 = positions in the ENRICHED sample (50 % slow / 50 % normal, seeded analysis order) and N..N+499 = the replicate block.
This script classifies the week's windows in hash order (window index = hash position), takes draw14.enrich_select(slow_flags, N, SEED,
replicate_each) and writes {"map": {"<id>": <window index in the week>}}; play14 --id-map loads windows by that index and labels rows by id.
Refuses unless the selection status is ok and has exactly N windows (the fallback n_eff = 2S is a stop, the coordinator decides).
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "pipeline" / "r14" / "w4"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--replicate-each", type=int, default=250)
    ap.add_argument("--n-week", type=int, default=0, help="number of windows of the week (default: all, 6000 for rp13)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    import draw14 as D
    import play14 as P
    n_week = a.n_week or (3000 if a.week == "rp9" else 6000)
    wins = P.load_windows(a.week, list(range(n_week)))
    flags = [D.is_slow([x.bandwidth_kbps for x in w.samples]) for w in wins]
    sel = D.enrich_select(flags, a.n, a.seed, replicate_each=a.replicate_each)
    if sel["status"] != "ok" or sel["fallback"] or sel["n"] != a.n:
        raise SystemExit(f"enrich_select: {json.dumps({k: sel.get(k) for k in ('status', 'fallback', 'n', 'n_slow', 'n_normal')})}: not usable for N={a.n}")
    m = {str(w["i"]): w["hash_pos"] for w in sel["windows"]}
    rep = sel.get("replicate", {"windows": []})
    for w in rep["windows"]:
        m[str(w["i"])] = w["hash_pos"]
    assert len(set(m.values())) == len(m), "a window is used twice"
    out = {"week": a.week, "N": a.n, "seed": a.seed, "replicate_each": a.replicate_each, "n_slow": sel["n_slow"], "n_normal": sel["n_normal"],
           "natural_slow_share": sel["natural_slow_share"], "replicate_short": rep.get("short"), "n_replicate": len(rep["windows"]), "rule": sel["rule"], "map": m}
    out["map_sha256"] = hashlib.sha256(json.dumps(m, sort_keys=True).encode()).hexdigest()
    Path(a.out).write_text(json.dumps(out) + "\n")
    print(f"{len(m)} ids -> {a.out} (slow {sel['n_slow']}, normal {sel['n_normal']}, replicate {len(rep['windows'])}, map sha256 {out['map_sha256'][:16]})")


if __name__ == "__main__":
    main()
