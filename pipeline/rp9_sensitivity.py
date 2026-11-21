#!/usr/bin/env python3
"""RP9 look k's 48 tests without the windows Amendment 5 moved (descriptive, not registered; AMENDMENT_RP9_5.md).

    cd abr_v2 && python3 ../pipeline/rp9_sensitivity.py 3     # writes sealed_rp9/look3_without_moved.json

Run only after look k is committed: it reads the rows that look scored. Same tests, seed (9950) and level as look k,
on the scored windows minus the moved ones; with nothing moved it reproduces look k.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
import gate_rp9 as g  # noqa: E402


def main() -> None:
    k = int(sys.argv[1])
    for lock in g.LOCKS:                                       # the look's lock checks; the week is not needed
        if g.subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))
    import claim_rp9
    rows = g.read_rows(g.OUT / f"rows_look{k}.jsonl")
    sw = g.OUT / "rows_switchover.jsonl"
    before = {int(re.match(r'\{"i": (\d+)', x).group(1)) for x in sw.read_text().splitlines() if x.strip()}
    moved = g.moved_windows(g.plan(), before) or {}
    keep = [r for r in rows if r["i"] not in moved]
    alpha = claim_rp9.NOMINAL[k - 1]
    t = claim_rp9.tests([{"name": r["name"], "m": r["real"]} for r in keep], g.SEEDS[0], alpha)
    passed = sum(v["pass"] for c in t.values() for v in c["tests"].values())
    of = len(claim_rp9.COMPARATORS) * len(claim_rp9.TESTS)
    res = {"look": k, "nominal_alpha": alpha, "n_windows_used": len(keep), "moved_left_out": len(rows) - len(keep),
           "passed": passed, "of": of, "decision": "all pass" if passed == of else "not all pass",
           "wrong_side": [f"{c}:{m}" for c, cc in t.items() for m, v in cc["tests"].items() if v["wrong_side"]],
           "comparators": t}
    dest = g.OUT / f"look{k}_without_moved.json"
    dest.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({"look": k, "windows": len(keep), "left_out": len(rows) - len(keep), "decision": res["decision"],
                      "passed": res["passed"], "of": res["of"]}))


if __name__ == "__main__":
    main()
