"""Wiring test of conf_r19.py and score_r19_sim.py on SYNTHETIC random rows (stand-in output dir; no real or R18/R19 row is touched).
  python3 -I pipeline/r14/w3/r19/test_score_r19_sim.py      (needs pipeline/r14/w3/gate14/score_gate14.py from the W3 tree and origin/main for analysis14)
Checks: sealed without --unblocked / with no DECISIONS 'R19 verdict unblocked' header; the identity table is the single source of the slots; a strong R19n passes the simulator bar
(z >= 4 on the 10 primaries + the 12 NI cells); an NI failure (startup 0.6 s worse) fails it with the primaries still passing; a primary failure fails it; R15 (descriptive slot) rows
never change the binding result; the paired R19n - R15 table covers every metric; compare_rows / identity_slots / lists / count of the runner."""
import hashlib
import json
import shutil
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conf_r19 as CF  # noqa: E402
import score_r19_sim as S  # noqa: E402
import score_gate14 as SG  # noqa: E402

N = 60
B = 1000


def refuses(argv):
    r = subprocess.run([sys.executable, "-I", str(HERE / "score_r19_sim.py"), *argv], capture_output=True, text=True, env={**os.environ, "R19_TEST": "1"})   # guard fix 3: the self-test never writes or pushes a marker
    assert r.returncode != 0
    return (r.stderr.strip().splitlines() or [""])[-1]


def make_rows(A, kind, seed, startup_extra=0.0, reb_eff=1.0, strength=1.0):
    """kind: 'ml' | 'comp' | 'r15'.  Primaries: ml strong, comp base, r15 in between; the NI metrics share a per-window base."""
    keys = [*A.PRIMARY, *A.SECONDARY, *A.YIN_SENSITIVITY, "ssim_db_switch_part", "ssim_db_abs_change"]
    rng = np.random.default_rng(seed)
    shared = np.random.default_rng(777)
    out = {}
    for i in range(N):
        base = {k: float(shared.gamma(2.0, 0.5)) for k in keys}
        base["vmaf_p5"] = 60 + float(shared.normal(0, 3)); base["startup_time_s"] = 1.0 + float(shared.gamma(2.0, 0.3)); base["stall_count"] = float(shared.poisson(0.6))
        rec = (i // 2) % 7
        eff = {"ml": strength, "comp": 0.0, "r15": 0.5 * strength}[kind]
        m = {k: base[k] + float(rng.normal(0, 0.01)) for k in keys}
        m["yin_qoe_bitrate"] = 1000 + 600 * eff + rec * 20 + float(rng.normal(0, 20))
        m["rebuffer_ratio"] = max(0.0, 0.03 - 0.03 * (reb_eff if kind == "ml" else 0.5 * reb_eff if kind == "r15" else 0.0) + rec * 0.001 + float(rng.normal(0, 0.001)))
        m["vmaf_mean"] = 80 + 10 * eff + rec * 0.5 + float(rng.normal(0, 0.5))
        if kind == "ml":
            m["startup_time_s"] += startup_extra
        out[i] = {"i": i, "name": f"puffer/rec{i // 2}=#{i % 2}", "stratum": "slow" if i % 2 else "normal", "m": m}
    return out


def run_score(A, ml, r15, base):
    comps = {a: make_rows(A, "comp", 10 + j) for j, a in enumerate(CF.COMPS)}
    rows = {"r19n": ml, "r15": r15}
    cfg = dict(CF.SLOTS)
    CF.load = lambda prof, key: comps[next(a for a, k in CF.COMPS.items() if k == key)] if key in CF.COMPS.values() else rows[next(s for s, c in cfg.items() if c == key)]
    return S.score(b=B, n=N, base=base, standin=True)


def main():
    os.environ["R19_TEST"] = "1"
    print("no flag:", refuses([])[:90])
    print("flag, no DECISIONS line:", refuses(["--unblocked"])[:90])
    # identity table = single source
    assert CF.SLOTS == {"r19n": "r19n", "r15": CF.R15_CONFIG}, CF.SLOTS
    tmp = Path(tempfile.mkdtemp(prefix="t19s_"))
    bad = json.loads(CF.IDENTITY.read_text()); bad["slots"]["ml_r15"]["config"] = "r19n"
    (tmp / "bad.json").write_text(json.dumps(bad))
    try:
        CF.identity_slots(tmp / "bad.json")
        raise SystemExit("identity_slots accepted a table whose ml_r15 is not frozen R15")
    except AssertionError:
        pass
    # compare_rows
    r = {i: {"m": {"a": i}, "st": [i], "alt": None} for i in range(25)}
    r2 = json.loads(json.dumps(r)); r2 = {int(k): v for k, v in r2.items()}; r2[3]["m"]["a"] = -1
    assert CF.compare_rows(r, r2) == (20, 1) and CF.compare_rows(r, r) == (20, 0) and CF.compare_rows({0: r[0]}, r) == (1, 0)
    # lists / count in a scratch tree
    d = tmp / "draw"; d.mkdir(); (d / "draw19_windows.npz").write_bytes(b"npz"); (d / "draw19.json").write_text("{}")
    (d / "draw19_windows.sha256").write_text(hashlib.sha256(b"npz").hexdigest() + "  draw19_windows.npz\n")
    (tmp / "cand15" / "lists").mkdir(parents=True)
    old = (CF.HERE, CF.C, CF.NPZ)
    CF.HERE, CF.C, CF.NPZ = tmp, tmp / "cand15", d / "draw19_windows.npz"
    CF.lists()
    assert (tmp / "cand15" / "lists" / "draw19.json").is_file() and (tmp / "cand15" / "lists" / "draw19_windows.sha256").is_file()
    (d / "draw19_windows.npz").write_bytes(b"tampered")
    try:
        CF.lists()
        raise SystemExit("lists accepted a tampered npz")
    except AssertionError:
        pass
    CF.HERE, CF.C, CF.NPZ = old
    A, _ = SG.load_analysis("origin/main", Path(tempfile.mkdtemp()))
    base = S.G / "results_standin"
    try:
        # clean pass; R15 slot descriptive
        res = run_score(A, make_rows(A, "ml", 1), make_rows(A, "r15", 2), base)
        a = res["arms"]["r19n"]
        assert set(res["arms"]) == {"r19n", "r15"} and a["sim_bar_pass"] is True and res["sim_bar_pass"] is True, a["bar"]
        assert a["bar"]["primaries"]["zbar"] == 4.0 and a["bar"]["ni_pass"] and len(a["ni"]["cells"]) == 12 and len(a["z"]) == 10 and a["role"].startswith("TESTED")
        assert res["arms"]["r15"]["role"].startswith("DESCRIPTIVE") and res["seed"] == 19050 and len(res["r19_bar_sha256"]) == 64
        assert set(res["paired"]) == {"pooled", "slow", "normal"} and res["paired"]["pooled"]["n"] == N and {"vmaf_mean", "startup_time_s", "stall_count", "vmaf_p5"} <= set(res["paired"]["pooled"]["metrics"])
        assert res["paired"]["slow"]["n"] == N // 2 and a["ni_stall_vs_bola_power"]
        S.markdown(res)
        # M4: a missing NI metric in the ML rows must refuse, never pass with an all-zero bootstrap
        broken = make_rows(A, "ml", 1)
        for r in broken.values():
            r["m"].pop("vmaf_p5", None)
            (r["m"].get("primary") or {}).pop("vmaf_p5", None)
        try:
            run_score(A, broken, make_rows(A, "r15", 2), base)
            raise SystemExit("M4: a missing vmaf_p5 in every ML window did not refuse")
        except S.BAR.NIIncomplete as e:
            print("M4: missing NI metric refused:", str(e)[:80])
        print("clean: min z", round(a["min_z"], 2), "| NI", a["bar"]["ni_pass"], "| r15 slot (descriptive) bar", res["arms"]["r15"]["sim_bar_pass"])
        # NI failure
        res = run_score(A, make_rows(A, "ml", 1, startup_extra=0.6), make_rows(A, "r15", 2), base)
        a = res["arms"]["r19n"]
        assert a["bar"]["primaries_pass"] is True and a["bar"]["ni_pass"] is False and res["sim_bar_pass"] is False and len(a["bar"]["ni_cells_failed"]) == 4, a["bar"]
        # primary failure
        res = run_score(A, make_rows(A, "ml", 1, reb_eff=0.0), make_rows(A, "r15", 2), base)
        a = res["arms"]["r19n"]
        assert a["bar"]["primaries_pass"] is False and res["sim_bar_pass"] is False and a["bar"]["primaries"]["cells_below_bar"]
        # a bad R15 slot never changes the binding result
        res = run_score(A, make_rows(A, "ml", 1), make_rows(A, "r15", 2, startup_extra=0.0, strength=0.0, reb_eff=0.0), base)
        assert res["sim_bar_pass"] is True and res["arms"]["r19n"]["sim_bar_pass"] is True
        print("TEST_SCORE_R19_OK")
    finally:
        for s in ("r19n", "r15"):
            shutil.rmtree(S.G / "results_standin" / f"R19_CONF_none_{s}", ignore_errors=True)
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
