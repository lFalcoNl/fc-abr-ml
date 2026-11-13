"""Wiring test of conf_r20.py on a SYNTHETIC draw20 (made-up traces, names marked synthetic; nothing from any real data; no real or R18/R19/R20 row is touched).
  python3 -I pipeline/r14/w3/r20/test_conf_r20.py [--e2e] [--keep]
Unit part (numpy only): identity table single source + validation; pensieve hook refusals (pending slot, absent adapter, adapter sha mismatch, a valid
adapter loads); part `all` refuses while pensieve is pending unless R20_SIM_ALLOW_PENDING=1; `lists` on the synthetic draw (sha / n checks, copies);
the registered size check (n read from draw20.json, N_EXPECTED = sim_slow + sim_normal of DRAW20_PARAMS.json; V3.2: 12,000 = 8,000 + 4,000, browser 3,250 + 2,000); count_ids counts distinct ids only.
--e2e (needs torch + the simulator stack + FCABR_PATH, R15_MAIN): `rows none_j0 K/2 ml` (slots ml, r20, r15) and `rows none_j0 0/1 comps` on the
synthetic 10-window draw through the test env overrides (R20_DRAW_DIR, R20_LIST, R20_N, R20_OUT); checks every key's shard files appear with 10 distinct
windows and `count`.  BLIND: only the 'i' field of rows is used.  Temporary files under cand15/lists/_synth20t* and cand15/runs/m/_test_conf_r20 are
removed at the end (unless --keep)."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
ROOT = W3.parents[2]
sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "w4"))
import draw14  # noqa: E402

LIST, OUT, NW = "_synth20t", "_test_conf_r20", 10
C = W3 / "cand15"


def make_synth_draw20(out: Path, n: int = NW) -> str:
    """draw20-format files (draw20.json, draw20_windows.npz, draw20_windows.sha256) of n made-up traces: half slow, half normal."""
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(2020)
    base = np.where(np.arange(n) % 2 == 0, 600.0, 5000.0)
    cap = np.maximum(50.0, base[:, None] * (1 + 0.2 * rng.standard_normal((n, 240))))
    rtt = 40.0 + 20.0 * rng.random((n, 240))
    names = np.array([f"synthetic/rec{i // 2}#{i % 2}" for i in range(n)])
    sets, pos = np.array(["r20_synthetic"] * n), np.arange(n, dtype=np.int64)
    np.savez_compressed(out / "draw20_windows.npz", set=sets, pos=pos, names=names, cap=cap, rtt=rtt)
    sha = hashlib.sha256((out / "draw20_windows.npz").read_bytes()).hexdigest()
    (out / "draw20_windows.sha256").write_text(f"{sha}  draw20_windows.npz\n")
    wins = [{"i": i, "set": str(sets[i]), "pos": int(pos[i]), "name": str(names[i]), "stratum": "slow" if draw14.is_slow(cap[i]) else "normal",
             "seed": i % 5, "month": "synthetic", "browser": i % 2 == 0} for i in range(n)]
    (out / "draw20.json").write_text(json.dumps({"source": "synthetic wiring-test fixture", "n": n, "npz_sha256": sha, "windows": wins}))
    return sha


def run(args, env, check=True):
    r = subprocess.run([sys.executable, "-I", str(HERE / "conf_r20.py"), *args], cwd=W3, env=env, capture_output=True, text=True)
    if check:
        assert r.returncode == 0, (args, r.stdout[-1500:], r.stderr[-1500:])
    return r


def unit(tmp: Path, env: dict):
    sys.path.insert(0, str(HERE))
    import conf_r20 as CF
    t = json.loads(CF.IDENTITY.read_text())["slots"]
    assert CF.SLOTS == {"ml": "r19n", "r20": "r20b_5", "r15": CF.R15_CONFIG}, CF.SLOTS
    assert CF.TREES["ml"].startswith("4c6f982e") and CF.TREES["r20"].startswith("2b414315") and CF.TREES["r15"].startswith("b92fedba")
    assert CF.TREES["r20"] == json.loads((ROOT / "pipeline" / "r20" / "IDENTITY_R20P.json").read_text())["slots"]["r20b"]["tree_sha256"]
    assert t["pensieve"]["status"] in ("pending", "frozen")
    pend = tmp / "pending.json"                                     # a scratch table with the slot pending (the kit's own table is frozen since the merge)
    pend.write_text(json.dumps({"slots": dict(t, pensieve={"name": "pensieve", "status": "pending", "adapter": "pipeline/r20/pensieve/sim_adapter.py"})}))
    bad = tmp / "bad.json"
    bad.write_text(json.dumps({"slots": {k: v for k, v in t.items() if k != "pensieve"}}))
    try:
        CF.identity(bad)
        accepted = True
    except AssertionError:
        accepted = False
    assert not accepted, "identity without pensieve slot accepted"
    # pensieve hook
    try:
        CF.pensieve_adapter(pend)
        raise AssertionError("pending pensieve accepted")
    except CF.PensievePending as e:
        assert "PENDING" in str(e)
    ad = tmp / "sim_adapter.py"
    ad.write_text("ROW_KEY = 'pensieve'\ndef tree_sha256():\n    return 'f' * 64\ndef shard_cmd(*, w3, list_name, k, n, out_dir):\n    return ['true']\n")
    frozen = dict(t, pensieve={"name": "pensieve", "status": "frozen", "frozen_verified": True, "adapter": str(ad), "key": "pensieve", "tree_sha256": "f" * 64,
                               "adapter_sha256": hashlib.sha256(ad.read_bytes()).hexdigest()})
    fp = tmp / "frozen.json"
    fp.write_text(json.dumps({"slots": frozen}))
    assert CF.pensieve_adapter(fp).ROW_KEY == "pensieve"
    fp.write_text(json.dumps({"slots": dict(frozen, pensieve=dict(frozen["pensieve"], adapter_sha256="0" * 64))}))
    try:
        CF.pensieve_adapter(fp)
        raise AssertionError("adapter sha mismatch accepted")
    except SystemExit as e:
        assert "sha256 differs" in str(e)
    fp.write_text(json.dumps({"slots": dict(frozen, pensieve=dict(frozen["pensieve"], adapter=str(tmp / "absent.py")))}))
    try:
        CF.pensieve_adapter(fp)
        raise AssertionError("absent adapter accepted")
    except CF.PensievePending as e:
        assert "absent" in str(e)
    # the kit's own table: pensieve frozen since the merge of claude/r20-pensieve -> the adapter validates and "all" includes it
    # (the pending refusals are covered above with scratch tables)
    if CF.identity()["pensieve"].get("status") == "frozen":
        ad = CF.pensieve_adapter()
        assert ad.ROW_KEY == "pensieve" and CF.resolve_parts("all")[:3] == (True, True, True)
    else:
        for part in ("pensieve", "all"):
            r = run(["rows", "none_j0", "0/8", part], env, check=False)
            assert r.returncode != 0 and "PENSIEVE PENDING" in r.stderr and "REFUSED" in r.stderr, (part, r.stderr[-400:])
    assert CF.resolve_parts("ml")[:3] == (True, False, False) and CF.resolve_parts("comps")[:3] == (False, True, False)
    r = run(["rows", "final_j0", "0/8", "comps"], env, check=False)
    assert r.returncode != 0
    # lists
    r = run(["lists"], env)
    assert r.stdout.startswith("lists ok _synth20t 10"), r.stdout
    assert (C / "lists" / f"{LIST}.json").read_bytes() == (tmp / "draw" / "draw20.json").read_bytes()
    r = run(["lists"], dict(env, R20_N="12"), check=False)
    assert r.returncode != 0 and "expected 12" in r.stderr
    envd = {k: v for k, v in env.items() if k != "R20_N"}          # default N_EXPECTED (registered size) refuses the 10-window draw
    r = run(["lists"], envd, check=False)
    assert r.returncode != 0 and f"expected {CF.N_REG}" in r.stderr
    # registered size from DRAW20_PARAMS.json (V3.2: 12,000 = 8,000 + 4,000, browser 3,250 + 2,000) (json-only fake with a tiny npz; lists reads only the npz bytes)
    big = tmp / "big"
    big.mkdir()
    np.savez_compressed(big / "draw20_windows.npz", x=np.zeros(1))
    bsha = hashlib.sha256((big / "draw20_windows.npz").read_bytes()).hexdigest()
    (big / "draw20_windows.sha256").write_text(f"{bsha}  draw20_windows.npz\n")

    def big_draw(n_browser_normal):
        P = CF.PARAMS20
        ns = P["sim_slow"]
        w = [{"i": i, "set": "r20_synthetic", "pos": i, "name": f"synthetic/{i}", "stratum": "slow" if i < ns else "normal", "seed": i % 5,
              "month": "synthetic", "browser": i < P["browser_slow"] or ns <= i < ns + n_browser_normal} for i in range(CF.N_REG)]
        (big / "draw20.json").write_text(json.dumps({"source": "synthetic", "n": CF.N_REG, "npz_sha256": bsha, "windows": w}))
    envb = dict(envd, R20_DRAW_DIR=str(big), R20_LIST=LIST + "_big")
    big_draw(CF.PARAMS20["browser_normal"])
    r = run(["lists"], envb)
    assert r.stdout.startswith(f"lists ok _synth20t_big {CF.N_REG}"), r.stdout
    big_draw(CF.PARAMS20["browser_normal"] - 1)
    r = run(["lists"], envb, check=False)
    assert r.returncode != 0 and "browser subset" in r.stderr
    # count_ids: distinct ids over shard files; never reads m
    cd = tmp / "cnt"
    cd.mkdir()
    (cd / "k.s0of2.jsonl").write_text("".join(json.dumps({"i": i, "m": None}) + "\n" for i in (0, 2, 4)))
    (cd / "k.s1of2.jsonl").write_text("".join(json.dumps({"i": i, "m": None}) + "\n" for i in (1, 3, 4)))
    assert CF.count_ids("k", cd) == 5
    print("UNIT_OK")


def e2e(env: dict):
    assert env.get("FCABR_PATH") and env.get("R15_MAIN"), "e2e needs FCABR_PATH and R15_MAIN"
    sys.path.insert(0, str(HERE))
    import conf_r20 as CF0
    for k in (0, 1):
        r = run(["rows", "none_j0", f"{k}/2", "ml"], env)
        print(r.stdout.strip().splitlines()[-1])
    r = run(["rows", "none_j0", "0/1", "comps"], env)
    print(r.stdout.strip().splitlines()[-1])
    pens = CF0.identity()["pensieve"].get("status") == "frozen"
    if pens:
        r = run(["rows", "none_j0", "0/1", "pensieve"], env)
        print(r.stdout.strip().splitlines()[-1])
    sys.path.insert(0, str(HERE))
    import conf_r20 as CF
    outd = C / "runs" / "m" / OUT
    for key in CF.SLOTS.values():
        assert (outd / f"{key}.s0of2.jsonl").is_file() and (outd / f"{key}.s1of2.jsonl").is_file(), key
        assert CF.count_ids(key, outd) == NW, (key, CF.count_ids(key, outd))
    for key in CF.COMPS.values():
        assert (outd / f"{key}.s0of1.jsonl").is_file(), key
        assert CF.count_ids(key, outd) == NW, (key, CF.count_ids(key, outd))
    if pens:
        assert (outd / "pensieve.s0of1.jsonl").is_file() and CF.count_ids("pensieve", outd) == NW, CF.count_ids("pensieve", outd)
        assert (outd / "pensieve_norepl.s0of1.jsonl").is_file() and CF.count_ids("pensieve_norepl", outd) == NW, CF.count_ids("pensieve_norepl", outd)
    r = run(["count"], env)
    print(r.stdout.strip())
    print("E2E_OK", {k: CF.count_ids(k, outd) for k in [*CF.SLOTS.values(), *CF.COMPS.values(), *(["pensieve", "pensieve_norepl"] if pens else [])]})


def main():
    tmp = Path(tempfile.mkdtemp(prefix="r20synth"))
    sha = make_synth_draw20(tmp / "draw")
    env = dict(os.environ, R20_DRAW_DIR=str(tmp / "draw"), R20_LIST=LIST, R20_N=str(NW), R20_OUT=OUT)
    env.pop("R20_SIM_ALLOW_PENDING", None)
    os.environ.update({k: env[k] for k in ("R20_DRAW_DIR", "R20_LIST", "R20_N", "R20_OUT")})
    print("synthetic draw20", NW, "windows, npz", sha[:16])
    try:
        unit(tmp, env)
        if "--e2e" in sys.argv:
            e2e(env)
    finally:
        if "--keep" not in sys.argv:
            for f in (C / "lists" / f"{LIST}.json", C / "lists" / f"{LIST}_windows.sha256", C / "lists" / f"{LIST}_big.json", C / "lists" / f"{LIST}_big_windows.sha256"):
                f.unlink(missing_ok=True)
            shutil.rmtree(C / "runs" / "m" / OUT, ignore_errors=True)
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
