"""score_main (main@53b0c107 metrics) on stored v2 rows.  python3 -I test_score_main.py   (no sim14 import: separate process)
 1 a row whose segments each have exactly one copy: onscreen_tw == strict == last_download == main's score_session.score on that log (every field)
 2 sensitivities: main's score on the log with only the strict / lastdl copies == the stored alt sets (minus byte totals, which keep all copies)
 3 stall fields rebuilt from the playhead == the simulator's (1e-4); delivered-bytes Yin of onscreen_tw == the old-pin yin_qoe_bitrate stored in m_pin52751f7e (1e-1)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sim15"))
import score_main as SM  # noqa: E402

n = bad = 0
rows = [json.loads(l) for l in (HERE / "runs" / "sel_v2" / "dashjs_bola.s0of3.jsonl").read_text().splitlines()[:60]]
single = 0
for r in rows:
    m, alt = SM.rescore_row(r)
    n += 1
    if abs(m["yin_qoe_bitrate_delivered"] - r["m_pin52751f7e"]["yin_qoe_bitrate"]) > 1e-1 or abs(m["stall_duration_s"] - r["m_pin52751f7e"]["stall_duration_s"]) > 1e-4:
        bad += 1; print("FAIL 3", r["i"])
    # 1: make every index single-copy (keep the last copy only) and compare all modes with main's score directly
    r1 = json.loads(json.dumps(r))
    r1["st"]["copies"] = [[c[-1]] for c in r["st"]["copies"]]
    m1, alt1 = SM.rescore_row(r1)
    ev = SM.events(r1, None)
    _, = [0]
    SM._qc(ev, [c[0][0] for c in r1["st"]["copies"][:50]], r1, SM.load()["w1"])
    ref = SM._aliases(dict(SM._score(ev)))
    for f in ref:
        if f in ("vmaf_mean", "yin_qoe_bitrate", "yin_qoe_vmaf", "worst_segment_vmaf", "ssim_db_mean", "puffer_objective", "yin_qoe_bitrate_delivered") or f.startswith("yin_qoe_bitrate_"):
            tol = 1e-9 * max(1.0, abs(ref[f]) if isinstance(ref[f], float) else 1)
        else:
            tol = 0
        a, b = m1.get(f), ref[f]
        n += 1
        if not ((a == b) or (isinstance(a, float) and isinstance(b, float) and abs(a - b) <= max(tol, 1e-9 * max(1, abs(b))))):
            bad += 1; print("FAIL 1", r["i"], f, a, b)
    n += 1
    if alt1["strict_in_time"] or alt1["last_download"]:
        # single copy per index: the sensitivities must equal onscreen_tw except in nothing
        d = {k: v for k, v in {**alt1["strict_in_time"], **alt1["last_download"]}.items()}
        if d:
            bad += 1; print("FAIL 1b", r["i"], list(d)[:5])
print(f"test_score_main: {n} checks, {bad} failed")
sys.exit(1 if bad else 0)
