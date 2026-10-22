#!/usr/bin/env python3
"""Check that RC-ABR 9 reproduces an RC-ABR 8 candidate exactly on real windows, with the real models.

    cd abr_v2 && python ../pipeline/rcabr9_check.py cand_bcal.json bcal [--splits dev6,devcheck]

Converts the RC-ABR 8 spec (p8_specs/<spec>) to RC-ABR 9 (``ml9_spec``), plays it on every window of the RC-ABR 8
run p8_runs/iter8/<run>/<split>_0_1500.jsonl (all 5 seeds; resumable, into p8_runs/iter8/<run>_rc9/) and compares
every metric of every window and seed. Prints the number of differences (0: identical) and writes them to
p8_runs/iter8/<run>_rc9/check.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import ml8  # noqa: E402
import specs8  # noqa: E402

RC8_ONLY_DEFAULTS = {"planner": "dp", "persistence": 0.0}   # RC-ABR 8 settings that RC-ABR 9 fixes at these values


def ml9_spec(spec: dict) -> dict:
    """An RC-ABR 8 spec of the final candidate's family as an RC-ABR 9 spec (refuses settings RC-ABR 9 lacks)."""
    from abr.policy.rcabr9 import RCABR9Config
    fields = set(RCABR9Config.__dataclass_fields__)
    out = {"kind": "ml9"}
    for k, v in spec.items():
        if k == "kind" or (k in RC8_ONLY_DEFAULTS and v == RC8_ONLY_DEFAULTS[k]):
            continue
        if k not in fields | {"net_path", "ttp_net", "stall_net", "seeds"}:
            raise SystemExit(f"RC-ABR 9 has no setting {k!r}")
        out[k] = v
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("run")
    ap.add_argument("--splits", default="dev6,devcheck")
    a = ap.parse_args()
    specs = specs8.ml(ml9_spec(json.loads((specs8.SPECS / a.spec).read_text())))
    out_dir = ml8.RUNS / "iter8" / f"{a.run}_rc9"
    diffs, n = [], 0
    for split in a.splits.split(","):
        ref = ml8.play(split, list(range(1500)), {}, ml8.RUNS / "iter8" / a.run / f"{split}_0_1500.jsonl")
        new = ml8.play(split, list(range(1500)), specs, out_dir / f"{split}_0_1500.jsonl")
        for i, (r, c) in enumerate(zip(ref, new, strict=True)):
            for lab in specs:
                n += 1
                if r["m"][lab] != c["m"][lab]:
                    diffs.append({"split": split, "i": i, "label": lab,
                                  "metrics": {m: [r["m"][lab][m], c["m"][lab][m]] for m in r["m"][lab]
                                              if r["m"][lab][m] != c["m"][lab][m]}})
    report = {"spec": a.spec, "runs_compared": n, "differences": diffs}
    (out_dir / "check.json").write_text(json.dumps(report, indent=1))
    print(f"[rcabr9_check {a.run}] {n} window-seed runs compared, {len(diffs)} differ")


if __name__ == "__main__":
    main()
