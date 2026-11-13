"""Wiring test of score_r20_sim.py on SYNTHETIC rows (made-up m dicts in the conf_r20 / run_screen2 row format; a synthetic draw20.json; no real row
is read).  python3 -I pipeline/r14/w3/r20/test_score_r20_sim.py   (or pytest)
Checks: sealed without --unblocked / without the DECISIONS unblock line / over an earlier output; the 7 arms and their row keys come from
IDENTITY_R20_SIM.json + the comparator map (released_robustmpc -> robustmpc, released_fugu -> fugu); pensieve_norepl goes to descriptive/ only;
missing, unscored, duplicated-with-different-m, wrong-name and outside-draw rows refuse; the blind --check reads counts only; the output passes
r20_verdict.check_report and, at the registered simulator sizes, `r20_verdict.py --mode verify --run simulator`."""
import gzip
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(HERE), str(ROOT / "realdash14")]
import score_r20_sim as S  # noqa: E402
import r20_verdict as V  # noqa: E402

LINE = lambda: "## 2026-12-01 R20 simulator verdict unblocked (test)"  # noqa: E731
KEYS, EXTRA = S.row_keys()


def make_draw(d: Path, ns: int, nn: int):
    d.mkdir(parents=True, exist_ok=True)
    ws = [{"i": i, "set": "x", "pos": i, "name": f"synthetic/rec{i // 3}#{i % 3}", "stratum": "slow" if i < ns else "normal", "seed": i % 5,
           "month": f"2025-0{1 + i % 8}", "browser": i % 2 == 0} for i in range(ns + nn)]
    npz = "cd" * 32
    (d / "draw20_windows.sha256").write_text(f"{npz}  draw20_windows.npz\n")
    (d / "draw20.json").write_text(json.dumps({"source": "synthetic", "n": len(ws), "n_browser": sum(w["browser"] for w in ws), "npz_sha256": npz, "windows": ws}))
    (d / "DRAW20.json").write_text(json.dumps({"natural_slow_share": 0.05}))
    return {w["i"]: w for w in ws}


def m_of(i, key):
    b = (i * 13 + len(key)) % 17
    m = {k: float(b % 4) for k in V.SCORE_KEYS}
    m["primary"] = {"yin_qoe_bitrate": 900.0 + b, "rebuffer_ratio": 0.001 * b, "vmaf_mean": 75.0 + b / 4}
    m.update(m["primary"])
    return m


def write_rows(rd: Path, draw, mutate=None, nshards=2):
    """mutate(key, i, row) -> row | None (drop) | list of rows (duplicates)."""
    rd.mkdir(parents=True, exist_ok=True)
    for key in [*KEYS.values(), *EXTRA]:
        fh = [open(rd / f"{key}.s{k}of{nshards}.jsonl", "w") for k in range(nshards)]
        for i, w in draw.items():
            r = {"i": i, "name": w["name"], "stratum": w["stratum"], "key": key, "v": 0, "m": m_of(i, key), "alt": {}, "st": {}, "metrics": "test", "m_mode": "onscreen_primary"}
            r = mutate(key, i, r) if mutate else r
            for x in ([] if r is None else r if isinstance(r, list) else [r]):
                fh[i % nshards].write(json.dumps(x) + "\n")
        for f in fh:
            f.close()


def run(tmp: Path, ns=6, nn=6, mutate=None, extra=()):
    draw = make_draw(tmp / "draw", ns, nn)
    write_rows(tmp / "rows", draw, mutate)
    out = tmp / "rep"
    prov = S.main(["--unblocked", "--out", str(out), "--rows-dir", str(tmp / "rows"), "--draw-dir", str(tmp / "draw"), *extra], line_fn=LINE)
    return out, prov


def refuses(fn):
    try:
        fn()
    except SystemExit as e:
        return str(e)
    raise AssertionError("did not refuse")


def test_keys_from_identity_and_comparator_map():
    assert list(KEYS) == list(V.ARMS) and KEYS["ml"] == "r19n" and KEYS["robustmpc"] == "released_robustmpc" and KEYS["fugu"] == "released_fugu"
    assert KEYS["pensieve"] == "pensieve" and list(EXTRA) == ["pensieve_norepl"] and "pensieve_norepl" not in KEYS.values()


def test_sealed():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        assert "SEALED" in refuses(lambda: S.main(["--out", str(t / "o")], line_fn=LINE))
        assert "SEALED" in refuses(lambda: S.main(["--unblocked", "--out", str(t / "o")], line_fn=lambda: None))
        out, prov = run(t)
        assert prov["verdict_input"] == "OK"
        assert "earlier output" in refuses(lambda: S.main(["--unblocked", "--out", str(out), "--rows-dir", str(t / "rows"), "--draw-dir", str(t / "draw")], line_fn=LINE))


def test_clean_output_and_descriptive_pensieve_norepl():
    with tempfile.TemporaryDirectory() as t:
        out, prov = run(Path(t))
        assert prov["verdict_input"] == "OK", prov["refusal_reasons"]
        assert prov["arms"] == list(V.ARMS) and prov["identity_table"]["ml"]["tree_sha256"] == V.R19N_TREE and prov["natural_slow_share"] == 0.05
        assert prov["unblocked_line"].endswith("(test)") and set(prov["draw_files_sha256"]) >= {"draw20.json", "DRAW20.json", "draw20_windows.npz"}
        w = json.loads((out / "windows.json").read_text())
        sc = [json.loads(x) for x in gzip.open(out / "scores.jsonl.gz", "rt")]
        assert len(w) == 12 and all(set(x["arms"]) == set(V.ARMS) for x in w) and all(set(x["arms"]) == set(V.ARMS) for x in sc)
        assert sc[3]["arms"]["robustmpc"] == m_of(3, "released_robustmpc") and sc[3]["arms"]["ml"] == m_of(3, "r19n")
        assert "pensieve_norepl" not in json.dumps(w) + json.dumps(sc)
        d = [json.loads(x) for x in gzip.open(out / "descriptive" / "pensieve_norepl.scores.jsonl.gz", "rt")]
        assert len(d) == 12 and d[0]["m"] == m_of(0, "pensieve_norepl") and prov["descriptive_keys"] == ["pensieve_norepl"]
        p, wins, scores = V.load_report(out)
        assert V.check_report(p, wins, scores, "simulator", {"slow": 6, "normal": 6}, *_launch_and_draw(p, Path(t) / "draw")) == []


def test_refusals():
    cases = {"missing": (lambda k, i, r: None if (k, i) == ("released_fugu", 4) else r, "fugu"),
             "unscored": (lambda k, i, r: {**r, "m": {"unscored": True, "stall_count": 1.0}} if (k, i) == ("r19n", 2) else r, "UNSCORED"),
             "nan": (lambda k, i, r: {**r, "m": {**r["m"], "primary": {**r["m"]["primary"], "vmaf_mean": float("nan")}}} if (k, i) == ("pensieve", 1) else r, "pensieve"),
             "dup": (lambda k, i, r: [r, {**r, "m": {**r["m"], "vmaf_mean": 1.0}}] if (k, i) == ("dashjs_bola", 5) else r, "duplicate_differs"),
             "name": (lambda k, i, r: {**r, "name": "other#0"} if (k, i) == (KEYS["r15"], 0) else r, "name_or_stratum_differs"),
             "outside": (lambda k, i, r: [r, {**r, "i": 999}] if (k, i) == ("dashjs_throughput", 0) else r, "outside_draw")}
    for label, (mut, needle) in cases.items():
        with tempfile.TemporaryDirectory() as t:
            out, prov = run(Path(t), mutate=mut)
            assert prov["verdict_input"] == "REFUSED" and any(needle in r for r in prov["refusal_reasons"]), (label, prov["refusal_reasons"])
    with tempfile.TemporaryDirectory() as t:                       # an identical duplicate (a resumed shard) is fine; pensieve_norepl gaps never refuse
        out, prov = run(Path(t), mutate=lambda k, i, r: [r, r] if i == 3 else (None if k == "pensieve_norepl" and i == 2 else r))
        assert prov["verdict_input"] == "OK", prov["refusal_reasons"]


def test_blind_check():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        draw = make_draw(t / "draw", 4, 4)
        write_rows(t / "rows", draw, lambda k, i, r: None if (k, i) == ("released_fugu", 1) else r)
        counts, ok = S.check(t / "rows", t / "draw")
        assert not ok and counts["fugu"]["missing"] == 1 and counts["ml"]["windows"] == 8 and counts["pensieve_norepl"]["windows"] == 8
        assert S.main(["--check", "--rows-dir", str(t / "rows"), "--draw-dir", str(t / "draw")]) == 1


def test_registered_sizes_pass_the_verdict_verify():
    ns, nn = V.N_STRATUM["simulator"]["slow"], V.N_STRATUM["simulator"]["normal"]
    with tempfile.TemporaryDirectory() as t:
        out, prov = run(Path(t), ns, nn)
        assert prov["verdict_input"] == "OK"
        p, wins, scores = V.load_report(out)
        assert V.check_report(p, wins, scores, "simulator", V.N_STRATUM["simulator"], *_launch_and_draw(p, Path(t) / "draw")) == []
        r = subprocess.run([sys.executable, str(ROOT / "realdash14" / "r20_verdict.py"), "--report", str(out), "--run", "simulator", "--mode", "verify",
                            "--out", str(Path(t) / "v"), *_verdict_cli_args(p, Path(t) / "draw", t)], capture_output=True, text=True, cwd=ROOT)
        print(r.stdout[-600:])
        if "REFUSED: sealed_guard.py" in r.stdout or "REFUSED: r20_sealed_check.py" in r.stdout:
            print("verdict CLI guards refuse in this checkout; check_report passed")
            return
        assert r.returncode == 0 and "VERIFY PASS" in r.stdout



def _launch_and_draw(prov, draw_dir):
    """The verdict's mandatory launch-line shas and draw20.json (freeze review 1, verdict defect 4)."""
    import json as _j
    sh = prov["draw_files_sha256"]
    return {"draw20.json": sh["draw20.json"], "draw20_windows.npz": sh["draw20_windows.npz"]}, _j.loads((Path(draw_dir) / "draw20.json").read_text())


def _verdict_cli_args(prov, draw_dir, tmp):
    import json as _j
    launch, _ = _launch_and_draw(prov, draw_dir)
    lf = Path(tmp) / "launch_shas.json"
    lf.write_text(_j.dumps(launch))
    return ["--launch-shas", str(lf), "--draw-json", str(Path(draw_dir) / "draw20.json")]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
    print("SCORE_R20_SIM_TEST_OK")
