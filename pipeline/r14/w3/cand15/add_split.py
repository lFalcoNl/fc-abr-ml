"""RETIRED for new screens (PIPELINE_SPEED A10, coordinator 20:17Z): run_screen2.py scores rows inline (fcabr InlineScorer, identical: 300/300 on the D300 pick
cell, results/A7A10_CHECK.md).  Kept only for legacy run_screen.py rows (runners already in flight).
Add ssim_db_switch_part / ssim_db_rungmix_part (score_main.ssim_split on the V4 primary copy, stage0.v4_rungs) to V4-scored rows in place (idempotent).
Checks switch + rungmix == ssim_db_abs_change per row.   python3 -I add_split.py runs/<dir> [GLOB=*.jsonl]"""
import glob
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage0 as S0  # noqa: E402

d = HERE / sys.argv[1]
for f in sorted(glob.glob(str(d / (sys.argv[2] if len(sys.argv) > 2 else "*.jsonl")))):
    rows = [json.loads(line) for line in open(f)]
    ch = 0
    for r in rows:
        if r.get("metrics") != S0.SM.V4_TAG or "ssim_db_switch_part" in r["m"]:
            continue
        rg = S0.v4_rungs(r)
        sp = S0.SM.ssim_split(rg, list(range(len(rg))))
        assert abs(sp["ssim_db_switch_part"] + sp["ssim_db_rungmix_part"] - r["m"]["ssim_db_abs_change"]) < 1e-9, (f, r["i"])
        r["m"].update(sp)
        ch += 1
    if ch:
        tmp = f + ".tmp"
        with open(tmp, "w") as fh:
            fh.writelines(json.dumps(r) + "\n" for r in rows)
        os.replace(tmp, f)
    print(Path(f).name, "added", ch, "of", len(rows), flush=True)
