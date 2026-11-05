"""RETIRED for new screens (PIPELINE_SPEED A10, coordinator 20:17Z): run_screen2.py scores rows inline (fcabr InlineScorer, identical: 300/300 on the D300 pick
cell, results/A7A10_CHECK.md).  Kept only for legacy run_screen.py rows (runners already in flight).
Rewrite the v2 rows' metric sets with main's current metrics (sim15/score_main.py).  The simulator wrote them with sim14's old pins (Yin q = delivered bytes);
the rows hold the copy/arrival/playhead logs, so no simulation is repeated.  Row layout is unchanged (m = onscreen_tw, alt = deltas), plus "metrics": "main@53b0c107"; the
old-pin primary set is kept as "m_pin52751f7e".   python3 -I rescore_main.py runs/sel_v2 [K/N]   (in place, per file; resumable: rows already tagged are kept)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sim15"))
import score_main as SM  # noqa: E402

d = Path(sys.argv[1]) if sys.argv[1].startswith("/") else HERE / sys.argv[1]
k, n = map(int, (sys.argv[2] if len(sys.argv) > 2 else "0/1").split("/"))
files = sorted(d.glob("*.jsonl"))
for fi, f in enumerate(files):
    if fi % n != k:
        continue
    out, ch, nn = [], 0, 0
    for l in f.read_text().splitlines():
        if not l.strip():
            continue
        r = json.loads(l)
        if not str(r.get("metrics", "")).startswith("main@" + SM.MAIN_COMMIT):        # main-tagged (incl. the V4 rescore "+v4...") rows are kept
            old = r["m"]
            m, alt = SM.rescore_row(r)
            for fld in ("stall_duration_s", "startup_time_s", "stall_count", "rebuffer_ratio", "worst_stall_s"):
                assert abs(m[fld] - old[fld]) < 2e-4, (f.name, r["i"], fld, m[fld], old[fld])      # rebuilt log reproduces the simulator's stall metrics (stored playhead is rounded to 1 us)
            # (tolerances: arrival times and playhead are stored rounded to 1 us) cross-check against the simulator-time scoring (independent code path: sim14's pinned metrics + the same W1 slices): these fields do not depend on the item-6 changes
            if not old.get("unscored"):
              assert abs(m["vmaf_mean"] - old["vmaf_mean"]) < 1e-4 and abs(m["yin_qoe_bitrate_delivered"] - old["yin_qoe_bitrate"]) < 5e-2 and m["switch_count"] == old["switch_count"] \
                and abs(m["delivered_bitrate_kbps"] - old["delivered_bitrate_kbps"]) < 1e-5 and abs(m["yin_qoe_vmaf"] - old["yin_qoe_vmaf"]) < 5e-2, (f.name, r["i"])
            r.update(m=m, alt=alt, **({} if old.get("unscored") else {"m_pin52751f7e": old}), metrics="main@" + SM.MAIN_COMMIT)
            ch += 1
        out.append(json.dumps(r))
        nn += 1
    tmp = f.with_suffix(".tmp")
    tmp.write_text("\n".join(out) + "\n")
    tmp.replace(f)
    print(f.name, nn, "rows,", ch, "rescored", flush=True)
print("RESCORE DONE", k, n)
