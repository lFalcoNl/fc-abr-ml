"""R19 §6 simulator CONF RUNNER (pipeline/r19/R19_PREREG.md v2 §6; PRE-FREEZE, NOT REGISTERED, NOT RUN).  BLIND: rows are produced and committed, no score is
computed or printed here (scoring = score_r19_sim.py, sealed).  Port of r18/conf_r18.py.

Windows: the R19 draw (6000 windows, r19/draw19.py seed 19): cand15/lists/draw19.json + draw19_windows.sha256 (copied from r19/draw by `lists`, sha
re-checked), runner-mode loader R15_SELNPZ = r19/draw/draw19_windows.npz (override R19_NPZ).  Seeds = imod (i % 5), ONE run per window.
Binding evaluator = profile none_j0 = plain sim15, empty fidelity profile (r19/none_profile.json, a copy of r18/none_profile.json), exactly conf_r15's procedure.

ML arms (both through the fcabr runner, r16/run_fcabr_fid.py with the empty profile = `python3 -m fcabr.pipeline screen`, fast-sel), configs from
pipeline/r19/IDENTITY_R19_SIM.json (the single source):
  slot r19n = `ml`     = R19n (tree 4c6f982e...), the tested arm;
  slot r15  = `ml_r15` = frozen R15 N3c-B3 (tree b92fedba...), DESCRIPTIVE (no test, no imputation, not in the binding gate call).
  FCABR_PATH must point at the fcabr package of the freeze (.../pipeline/r14/fcabr).
Comparators (cand15 run_screen2 as conf_r15): Thr + RobustMPC = comparators_thr_rmpc.json; BOLA = comparators_bola.json --bola-fix; Fugu = released Fugu
  mode c via r16/run_fugu_c.py (comparators_fugu.json).  One set of comparator rows is shared by both ML arms; the R18 comparator rows are NOT reused.

  python3 -I r19/conf_r19.py lists                          copy r19/draw/draw19.json + sha into cand15/lists (sha checked)
  python3 -I r19/conf_r19.py preflight                      (1) plain frozen R15 via fcabr, 8 SEL windows (cand15/lists/sel_windows.npz, committed) == committed SEL rows; (2) R15 and R19n on the first PREFLIGHT_N = 20 windows of the R18
                                                            draw == the committed dev rows (R19_DEV_ROWS), bit-identical, else abort
  python3 -I r19/conf_r19.py rows none_j0 [K/N] [ml|comps|all]   rows -> cand15/runs/m/conf_r19_none_j0/<key>.s<K>of<N>.jsonl ; ml = both ML slots, comps = 4 comparators
  python3 -I r19/conf_r19.py count                          row counts only (G13: no value is read)
Env for a real run: FCABR_PATH, R15_MAIN (dev data root); R19_LIST (default draw19) / R19_NPZ for the synthetic wiring test only."""
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
ROOT = W3.parents[2]
C = W3 / "cand15"
M = W3 / "progF" / "lc" / "models" / "r150"
PR = W3 / "r16" / "profiles"
NPZ = HERE / "draw" / "draw19_windows.npz"
N = 6000
LIST = os.environ.get("R19_LIST", "draw19")
ROOT19 = ROOT / "pipeline" / "r19"
R15_CONFIG = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
IDENTITY = ROOT19 / "IDENTITY_R19_SIM.json"


def identity_slots(path=None) -> dict:
    """{'r19n': config of slot ml, 'r15': config of slot ml_r15}, from the identity table; refuses anything else (single source of the arm identities)."""
    t = json.loads(Path(path or IDENTITY).read_text())["slots"]
    assert set(t) == {"ml", "ml_r15"}, sorted(t)
    assert t["ml_r15"]["config"] == R15_CONFIG and t["ml"]["config"] != R15_CONFIG and t["ml"]["frozen_verified"] and t["ml_r15"]["frozen_verified"]
    return {"r19n": t["ml"]["config"], "r15": t["ml_r15"]["config"]}


SLOTS = identity_slots()                                          # slot -> fcabr config (= the rows' file key); r19n = binding, r15 = descriptive
DEV_ROWS = {"r15": Path(os.environ.get("R19_DEV_ROWS_R15", str(C / "runs" / "m" / "conf_r18_none_j0"))),          # committed dev rows on the R18 draw: <config>.s*of*.jsonl
            "r19n": Path(os.environ.get("R19_DEV_ROWS_R19N", str(C / "runs" / "m" / "conf_r19_r19n")))}
R18_NPZ = W3 / "r18" / "draw" / "draw18_windows.npz"
PREFLIGHT_N = 20
COMPS = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "released_robustmpc",
         "released_fugu": "released_fugu"}
COMP_JOBS = [("run_screen2.py", "comparators_thr_rmpc.json", []), ("run_screen2.py", "comparators_bola.json", ["--bola-fix"]),
             (str(W3 / "r16" / "run_fugu_c.py"), str(W3 / "r16" / "comparators_fugu.json"), [])]
SEL_NPZ_SHA16 = "adbffa00cd9f9e8a"


def out_dir(prof):
    return f"conf_r19_{prof}"


def lists():
    want = (HERE / "draw" / "draw19_windows.sha256").read_text().split()[0]
    assert hashlib.sha256(NPZ.read_bytes()).hexdigest() == want
    shutil.copy(HERE / "draw" / "draw19.json", C / "lists" / "draw19.json")
    shutil.copy(HERE / "draw" / "draw19_windows.sha256", C / "lists" / "draw19_windows.sha256")
    print("lists ok", want[:16])


def fcabr_env(npz):
    fc = os.environ.get("FCABR_PATH")
    assert fc and (Path(fc) / "fcabr").is_dir(), "FCABR_PATH must point at the freeze's pipeline/r14/fcabr"
    return dict(os.environ, R15_SELNPZ=str(npz), FCABR_PATH=fc)


def profile_path(prof):
    return HERE / "none_profile.json" if prof == "none_j0" else PR / f"{prof}.json"


def ml_cmd(prof, cfg, k, n, out):
    return [sys.executable, "-I", str(W3 / "r16" / "run_fcabr_fid.py"), "--fidelity", str(profile_path(prof)), "screen", "--w3", str(ROOT),
            "--list", LIST, "--config", cfg, "--shard", f"{k}/{n}", "--out", str(out)]


def rows(prof, shard=None, part="all"):
    npz = os.environ.get("R19_NPZ", str(NPZ))
    env = dict(os.environ, R15_SELNPZ=npz)
    n = int(shard.split("/")[1]) if shard else 4
    ks = [int(shard.split("/")[0])] if shard else range(n)
    out = out_dir(prof)
    fid = [] if prof == "none_j0" else ["--fidelity", str(PR / f"{prof}.json")]
    common = ["--list", f"lists/{LIST}.json", "--out", out, "--plan-k", "76", "--fc-dir", str(M), "--rq-map", str(M / "rq_map.json"), *fid]
    ps = []
    if part in ("ml", "all"):
        fcabr_env(npz)                 # asserts FCABR_PATH
    for k in ks:                       # each shard runs its jobs in sequence; shards in parallel
        sh = []
        if part in ("ml", "all"):
            (C / "runs" / "m" / out).mkdir(parents=True, exist_ok=True)
            sh += [f"cd {W3}"] + [" ".join(map(str, ml_cmd(prof, cfg, k, n, C / "runs" / "m" / out))) for cfg in SLOTS.values()]
        if part in ("comps", "all"):
            sh += [f"cd {C}"] + [" ".join(map(str, [sys.executable, "-I", s, "--variants", v, "--shard", f"{k}/{n}", *common, *x])) for s, v, x in COMP_JOBS]
        ps.append(subprocess.Popen(["nice", "bash", "-c", " && ".join(sh)], env=env, stdout=open(f"/tmp/conf_r19_{prof}_{part}_{k}of{n}.log", "w"),
                                   stderr=subprocess.STDOUT))
    assert all(p.wait() == 0 for p in ps), "a shard failed (see /tmp/conf_r19_*.log)"
    print("ROWS_DONE", prof, shard or "all", part)


def load(prof, key):
    """All rows of a key over every shard file (i -> row); the same i in two shard files must be identical."""
    rs = {}
    for f in sorted(glob.glob(str(C / "runs" / "m" / out_dir(prof) / f"{key}.s*of*.jsonl"))):
        for line in open(f):
            r = json.loads(line)
            if r["i"] in rs:
                assert json.dumps(rs[r["i"]]["m"], sort_keys=True) == json.dumps(r["m"], sort_keys=True), f"window {r['i']} duplicated with different rows"
            rs[r["i"]] = r
    return rs


def count():
    for prof in ("none_j0", "final_j0", "final_j2"):
        if (C / "runs" / "m" / out_dir(prof)).is_dir():
            print(prof, {**{s: len(load(prof, c)) for s, c in SLOTS.items()}, **{a: len(load(prof, k)) for a, k in COMPS.items()}})


def preflight():
    """Plain frozen R15 through fcabr (empty profile) on SEL windows i<8 must equal the committed R15 SEL rows (runner16f.sh preflight)."""
    sel = Path(os.environ.get("R19_SEL_NPZ", str(C / "lists" / "sel_windows.npz")))      # committed in the kit (M7), sha16 pinned below
    assert hashlib.sha256(sel.read_bytes()).hexdigest()[:16] == SEL_NPZ_SHA16, "SEL npz sha mismatch"
    lst = C / "lists"
    d = json.loads((lst / "sel.json").read_text())
    d["windows"] = [w for w in d["windows"] if w["i"] < 8]
    (lst / "_pf8.json").write_text(json.dumps(d))
    shutil.copy(lst / "sel_windows.sha256", lst / "_pf8_windows.sha256")
    out = Path(os.environ.get("R19_PF_OUT", "/tmp/claude-pf8-r19")) / "rows"
    shutil.rmtree(out.parent, ignore_errors=True)
    try:
        cmd = ml_cmd("none_j0", R15_CONFIG, 0, 1, out)
        cmd[cmd.index("--list") + 1] = "_pf8"
        p = subprocess.run(cmd, cwd=W3, env=fcabr_env(sel), capture_output=True, text=True)
        assert p.returncode == 0, p.stderr[-800:]
        ref = {}
        for g in glob.glob(str(C / "runs/m/sel_s2d_r150k76/*tbk0.000126.s*of4.jsonl")):
            for line in open(g):
                q = json.loads(line)
                ref[q["i"]] = q
        n = bad = 0
        for f in glob.glob(str(out / "*.jsonl")):
            for line in open(f):
                r = json.loads(line)
                q = ref[r["i"]]
                n += 1
                bad += (r["m"], r["st"], r["alt"]) != (q["m"], q["st"], q["alt"])
        print("PREFLIGHT", n, "rows", bad, "differ")
        assert n == 8, "PREFLIGHT ABORT: rows"
        assert bad == 0, "PREFLIGHT ABORT: fcabr R15 rows != committed SEL rows"
    finally:
        for f in ("_pf8.json", "_pf8_windows.sha256"):
            (lst / f).unlink(missing_ok=True)
    print("PREFLIGHT_OK")


def compare_rows(new: dict, ref: dict, n: int = PREFLIGHT_N) -> tuple[int, int]:
    """(rows compared, rows that differ) over the windows i < n present in both dicts; a row = (m, st, alt).  Bit-identity means 0 differ and n compared."""
    ids = [i for i in range(n) if i in new and i in ref]
    return len(ids), sum((new[i]["m"], new[i]["st"], new[i]["alt"]) != (ref[i]["m"], ref[i]["st"], ref[i]["alt"]) for i in ids)


def read_rows(directory: Path, key: str) -> dict:
    rs = {}
    for f in sorted(glob.glob(str(Path(directory) / f"{key}.s*of*.jsonl"))):
        for line in open(f):
            r = json.loads(line)
            rs[r["i"]] = r
    return rs


def preflight_dev():
    """R19n and frozen R15 re-run through the fcabr runner on the first PREFLIGHT_N windows of the R18 draw must equal the committed dev rows (DEV_ROWS), bit-identical."""
    lst = C / "lists"
    d = json.loads((lst / "draw18.json").read_text())
    d["windows"] = [w for w in d["windows"] if w["i"] < PREFLIGHT_N]
    (lst / "_pf20.json").write_text(json.dumps(d))
    shutil.copy(lst / "draw18_windows.sha256", lst / "_pf20_windows.sha256")
    base = Path(os.environ.get("R19_PF_OUT", "/tmp/claude-pf8-r19")) / "pf20"
    shutil.rmtree(base, ignore_errors=True)
    try:
        for slot, cfg in SLOTS.items():
            out = base / slot
            cmd = ml_cmd("none_j0", cfg, 0, 1, out)
            cmd[cmd.index("--list") + 1] = "_pf20"
            p = subprocess.run(cmd, cwd=W3, env=fcabr_env(R18_NPZ), capture_output=True, text=True)
            assert p.returncode == 0, p.stderr[-800:]
            n, bad = compare_rows(read_rows(out, cfg), read_rows(DEV_ROWS[slot], cfg))
            print("PREFLIGHT_DEV", slot, n, "rows", bad, "differ")
            assert n == PREFLIGHT_N, f"PREFLIGHT_DEV ABORT: {slot}: {n} rows compared"
            assert bad == 0, f"PREFLIGHT_DEV ABORT: {slot}: rows differ from the committed dev rows"
    finally:
        for f in ("_pf20.json", "_pf20_windows.sha256"):
            (lst / f).unlink(missing_ok=True)
    print("PREFLIGHT_DEV_OK")


if __name__ == "__main__":
    a = sys.argv[1:]
    {"lists": lambda: lists(), "preflight": lambda: (preflight(), preflight_dev()), "count": lambda: count(),
     "rows": lambda: rows(a[1], a[2] if len(a) > 2 and "/" in a[2] else None, a[-1] if a[-1] in ("ml", "comps", "all") and len(a) > 2 else "all")}[a[0]]()
