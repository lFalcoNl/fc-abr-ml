"""Equivalence on SEL: every window x every ML seed (0-4), experimental stack vs fcabr; resumable, sharded.

python3 -I tests/equivalence/run_sel.py --shard K/N [--seeds 0,1,2,3,4] [--limit M]   (rows -> results/sel_K_of_N.jsonl)
python3 -I tests/equivalence/run_sel.py --summary                                      (results/SEL_SUMMARY.json)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stacks  # noqa: E402

# srch_abm rows in results/, every other configuration in results/<config>/
RESULTS = HERE / "results" if stacks.CONFIG == "srch_abm" else HERE / "results" / stacks.CONFIG


def summary() -> int:
    rows = {}
    for f in sorted(RESULTS.glob("sel_*_of_*.jsonl")):
        for line in f.read_text().splitlines():
            r = json.loads(line)
            rows[(r["i"], r["seed"])] = r
    bad = sorted(k for k, r in rows.items() if not r["identical"])
    out = {
        "sessions": len(rows),
        "windows": len({i for i, _ in rows}),
        "seeds": sorted({s for _, s in rows}),
        "identical": len(rows) - len(bad),
        "decisions_compared": sum(r["n_decisions"] for r in rows.values()),
        "sessions_with_abandon": sum(1 for r in rows.values() if r["abandons"]),
        "not_identical": [list(k) for k in bad],
        "rows_sha256": __import__("hashlib")
        .sha256("".join(f"{i},{s},{rows[(i, s)]['row_sha256']}\n" for i, s in sorted(rows)).encode())
        .hexdigest(),
    }
    (RESULTS / "SEL_SUMMARY.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "not_identical"}), "not identical:", bad[:10])
    return 0 if not bad else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--seeds", default="0,1,2,3,4")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--summary", action="store_true")
    a = ap.parse_args()
    if a.summary:
        return summary()
    k, n = (int(x) for x in a.shard.split("/"))
    seeds = [int(s) for s in a.seeds.split(",")]
    RESULTS.mkdir(parents=True, exist_ok=True)
    out = RESULTS / f"sel_{k}_of_{n}.jsonl"
    done = set()
    if out.exists():
        done = {(r["i"], r["seed"]) for r in map(json.loads, out.read_text().splitlines())}
    windows = [w for w in stacks.setup()["windows"] if w["i"] % n == k][: a.limit]
    with out.open("a") as fh:
        for w in windows:
            for s in seeds:
                if (w["i"], s) in done:
                    continue
                r = stacks.compare(w, s)
                fh.write(json.dumps(r) + "\n")
                fh.flush()
                if not r["identical"]:
                    print("NOT IDENTICAL", r, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
