"""Inline scoring (A10) check: fcabr sessions scored by fcabr.pipeline.scoring.Scorer.finalize must equal W3's
committed, three-pass-scored rows (rescore_main -> rescore_v4 -> add_split) of the same variant, field for field.

    FCABR_LIST=d300 FCABR_CONFIG=... FCABR_VARIANT=... (f100 / K76 env) \
        python3 -I tests/equivalence/score_check.py ROWS_DIR K/N        -> results/<config>/score_check_K_of_N.jsonl
    python3 -I tests/equivalence/score_check.py ROWS_DIR --summary     -> results/<config>/SCORE_CHECK.json
"""

from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stacks  # noqa: E402

FIELDS = ("m", "alt", "st", "metrics", "m_mode")


def committed(rows_dir: str) -> dict[int, dict]:
    out = {}
    for f in glob.glob(str(Path(rows_dir) / f"{stacks.VARIANT}.s*.jsonl")):
        for line in Path(f).read_text().splitlines():
            r = json.loads(line)
            out[r["i"]] = r
    return out


def main() -> int:
    rows_dir, arg = sys.argv[1], sys.argv[2]
    res = HERE / "results" / stacks.CONFIG
    res.mkdir(parents=True, exist_ok=True)
    if arg == "--summary":
        got = [json.loads(x) for f in sorted(res.glob("score_check_*.jsonl")) for x in f.read_text().splitlines()]
        out = {
            "rows_dir": rows_dir,
            "list": stacks.LIST,
            "variant": stacks.VARIANT,
            "rows": len(got),
            "committed": len(committed(rows_dir)),
            "identical": sum(g["identical"] for g in got),
            "not_identical": [g["i"] for g in got if not g["identical"]],
        }
        (res / "SCORE_CHECK.json").write_text(json.dumps(out, indent=1) + "\n")
        print(out)
        return 0 if out["identical"] == out["rows"] == out["committed"] else 1
    k, n = map(int, arg.split("/"))
    ctx = stacks.setup()
    from fcabr.pipeline.scoring import InlineScorer

    scorer = InlineScorer(stacks.W3)
    want = committed(rows_dir)
    with (res / f"score_check_{k}_of_{n}.jsonl").open("w") as fh:
        for w in ctx["windows"]:
            if w["i"] % n != k or w["i"] not in want:
                continue
            raw = stacks.run_fcabr(ctx["load"](w["set"], w["pos"]), w["i"] % 5)["row"]
            row = scorer.finalize({"i": w["i"], "name": w["name"], "stratum": w["stratum"], **raw})
            bad = [f for f in FIELDS if json.loads(json.dumps(row[f])) != want[w["i"]][f]]
            fh.write(json.dumps({"i": w["i"], "identical": not bad, "fields": bad}) + "\n")
            fh.flush()
            if bad:
                print("NOT IDENTICAL", w["i"], bad, flush=True)
    scorer.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
