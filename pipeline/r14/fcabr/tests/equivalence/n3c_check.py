"""R15 N3/N3c: fcabr (fast_switch_action + switch cost) against W3's srch_fs + srch_swk in the same sim15 world.

Fixed set: the SEL windows with ML seed i mod 5 (W3's imod rule). Both stacks run; every decision (rung, values,
combined values after the levers, replaced segments), the session and the screen row are compared (stacks.compare).
FCABR_W3_FS_FIX=1 runs W3 with the bookkeeping fix proposed to W3 (stacks.W3_FS_FIX).

    FCABR_CONFIG=... FCABR_VARIANT=... FCABR_VARIANTS_FILE=variants15_n3c.json \\
        python3 -I tests/equivalence/n3c_check.py --shard K/N [--limit M]
    python3 -I tests/equivalence/n3c_check.py --summary          (results/<config>/N3C_CHECK.json)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stacks  # noqa: E402

RESULTS = HERE / "results" / stacks.CONFIG
TAG = "fix" if stacks.W3_FS_FIX else "asis"


def summary() -> int:
    out = {}
    for tag in ("fix", "asis"):
        rows = {}
        for f in sorted(RESULTS.glob(f"n3c_{tag}_*_of_*.jsonl")):
            for line in f.read_text().splitlines():
                r = json.loads(line)
                rows[r["i"]] = r
        if not rows:
            continue
        out[tag] = {
            "sessions": len(rows),
            "identical": sum(r["identical"] for r in rows.values()),
            "same_session_and_row": sum(r["session"] and r["row"] for r in rows.values()),
            "not_identical": sorted(i for i, r in rows.items() if not r["identical"]),
            "decisions_compared": sum(r["n_decisions"] for r in rows.values()),
        }
    out["variant"], out["config"], out["list"] = stacks.VARIANT, stacks.CONFIG, stacks.LIST
    (RESULTS / "N3C_CHECK.json").write_text(json.dumps(out, indent=1) + "\n")
    print(
        json.dumps(
            {
                k: {kk: vv for kk, vv in v.items() if kk != "not_identical"} if isinstance(v, dict) else v
                for k, v in out.items()
            }
        )
    )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--summary", action="store_true")
    a = ap.parse_args()
    if a.summary:
        return summary()
    k, n = (int(x) for x in a.shard.split("/"))
    RESULTS.mkdir(parents=True, exist_ok=True)
    out = RESULTS / f"n3c_{TAG}_{k}_of_{n}.jsonl"
    done = {json.loads(x)["i"] for x in out.read_text().splitlines()} if out.exists() else set()
    ws = [w for j, w in enumerate(stacks.setup()["windows"]) if j % n == k][: a.limit]
    with out.open("a") as fh:
        for w in ws:
            if w["i"] in done:
                continue
            fh.write(json.dumps(stacks.compare(w, w["i"] % 5)) + "\n")
            fh.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
