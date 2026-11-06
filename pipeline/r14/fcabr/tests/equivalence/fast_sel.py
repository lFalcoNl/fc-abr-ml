"""Fast SEL equivalence: fcabr against the rows W3 already committed for the variant (only fcabr runs).

W3's screen rows (cand15/runs/<list>/<variant>.sd<seed>.s<K>of<N>.jsonl) hold ``st``, the full simulation trace of
the session: every request (per segment index: rung and arrival time of each copy, rounded to 1e-6 s), the playhead
breakpoints and the request counters. fcabr's ``st`` for the same (window, seed) in the same sim15 world must equal
it. Stored metrics (``m``/``alt``) are not compared because W3 rescored them later; they are a function of the
session. The full two-stack check (run_sel.py) also compares every planner value.

    python3 -I tests/equivalence/fast_sel.py --rows DIR --shard K/N
    python3 -I tests/equivalence/fast_sel.py --rows DIR --summary          (results/<config>/FAST_SUMMARY.json)
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stacks  # noqa: E402

RESULTS = HERE / "results" / stacks.CONFIG
PREFIX = "fast" if stacks.LIST == "sel" else f"fast_{stacks.LIST}"  # other lists: fast_<list>_K_of_N


def committed_rows(d: str, imod: bool = False) -> dict[tuple[int, int], dict]:
    """(window, seed) -> row; ``imod`` rows (one per window, no seed field) use instance = window i mod 5."""
    rows = {}
    for f in glob.glob(str(Path(d) / f"{stacks.VARIANT}.s*.jsonl")):
        for line in Path(f).read_text().splitlines():
            r = json.loads(line)
            seed = r["seed"] if "seed" in r else (r["i"] % 5 if imod else None)
            if seed is None:
                raise ValueError(f"{f}: row without a seed (use --imod for imod rows)")
            rows[(r["i"], seed)] = r
    return rows


def summary(d: str, imod: bool) -> int:
    got = {}
    for f in sorted(RESULTS.glob(f"{PREFIX}_[0-9]*_of_*.jsonl")):
        for line in f.read_text().splitlines():
            r = json.loads(line)
            got[(r["i"], r["seed"])] = r
    bad = sorted(k for k, r in got.items() if not r["identical"])
    out = {
        "variant": stacks.VARIANT,
        "rows_dir": d,
        "sessions": len(got),
        "committed_sessions": len(committed_rows(d, imod)),
        "identical": len(got) - len(bad),
        "sessions_with_abandon": sum(1 for r in got.values() if r["abandons"]),
        "not_identical": [list(k) for k in bad],
        "st_sha256": hashlib.sha256("".join(f"{k}:{got[k]['st_sha256']}\n" for k in sorted(got)).encode()).hexdigest(),
    }
    (RESULTS / f"{PREFIX.upper()}_SUMMARY.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "not_identical"}), "not identical:", bad[:10])
    return 0 if not bad and len(got) == out["committed_sessions"] else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", required=True, help="W3 rows directory of the variant")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--imod", action="store_true", help="W3 imod rows: one session per window, instance = i mod 5")
    a = ap.parse_args()
    if a.summary:
        return summary(a.rows, a.imod)
    k, n = (int(x) for x in a.shard.split("/"))
    rows = committed_rows(a.rows, a.imod)
    ctx = stacks.setup()
    windows = {w["i"]: w for w in ctx["windows"]}
    RESULTS.mkdir(parents=True, exist_ok=True)
    out = RESULTS / f"{PREFIX}_{k}_of_{n}.jsonl"
    done = {(r["i"], r["seed"]) for r in map(json.loads, out.read_text().splitlines())} if out.exists() else set()
    with out.open("a") as fh:
        for i, s in sorted(rows):
            if i % n != k or (i, s) in done:
                continue
            w = windows[i]
            new = stacks.run_fcabr(ctx["load"](w["set"], w["pos"]), s)["row"]["st"]
            ok = new == rows[(i, s)]["st"]
            fh.write(
                json.dumps(
                    {"i": i, "seed": s, "identical": ok, "abandons": new["abandons"], "st_sha256": stacks.digest(new)}
                )
                + "\n"
            )
            fh.flush()
            if not ok:
                print("NOT IDENTICAL", i, s, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
