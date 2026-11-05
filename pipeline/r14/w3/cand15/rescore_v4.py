"""RETIRED for new screens (PIPELINE_SPEED A10, coordinator 20:17Z): run_screen2.py scores rows inline (fcabr InlineScorer, identical: 300/300 on the D300 pick
cell, results/A7A10_CHECK.md).  Kept only for legacy run_screen.py rows (runners already in flight).
Audit-1 V4: rescore v2 rows (already tagged main@53b0c107) with the V4 primary on-screen rule (sim15/score_main.rescore_row_v4, W1 d0d4b21e, LEAD_S 0.33).
m = onscreen_primary, alt = {onscreen_tw, last_download, strict_in_time: differing fields}, "m_mode": "onscreen_primary", "metrics": V4_TAG; the previous m is kept in
alt["onscreen_tw"] (differences) so nothing is lost.  Checks per row: stall/startup fields equal the previous m.  In place, resumable (V4-tagged rows kept).
  python3 -I rescore_v4.py runs/<dir> [K/N] [KEY,KEY...]   (keys: only files whose name starts with one of them)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sim15"))
import score_main as SM  # noqa: E402

d = Path(sys.argv[1]) if sys.argv[1].startswith("/") else HERE / sys.argv[1]
k, n = map(int, (sys.argv[2] if len(sys.argv) > 2 else "0/1").split("/"))
keys = sys.argv[3].split(",") if len(sys.argv) > 3 else None
files = [f for f in sorted(d.glob("*.jsonl")) if keys is None or any(f.name.startswith(x + ".") for x in keys)]
for fi, f in enumerate(files):
    if fi % n != k:
        continue
    out, ch = [], 0
    for l in f.read_text().splitlines():
        if not l.strip():
            continue
        r = json.loads(l)
        if r.get("metrics") == SM.V4_TAG:
            out.append(json.dumps(r))
            continue
        assert r.get("metrics") == "main@" + SM.MAIN_COMMIT, (f.name, r["i"], r.get("metrics"), "run rescore_main.py first")
        m, alt = SM.rescore_row_v4(r)
        for fld in ("stall_duration_s", "startup_time_s", "stall_count", "rebuffer_ratio"):
            assert abs(m[fld] - r["m"][fld]) < 1e-9, (f.name, r["i"], fld)
        r.update(m=m, alt=alt, m_mode="onscreen_primary", metrics=SM.V4_TAG)
        out.append(json.dumps(r))
        ch += 1
    tmp = f.with_suffix(".tmp")
    tmp.write_text("\n".join(out) + "\n")
    tmp.replace(f)
    print(f.name, len(out), "rows,", ch, "rescored v4", flush=True)
print("RESCORE V4 DONE", k, n)
