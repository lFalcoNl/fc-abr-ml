"""R18 §5 simulator CONF RUNNER (pipeline/r18/R18_PREREG.md §5; PRE-FREEZE, NOT REGISTERED, NOT RUN).  BLIND: rows are produced and committed, no score is
computed or printed here (scoring = score_r18_sim.py, sealed).

Windows: the R18 draw (4000 windows, r18/draw18.py seed 18): cand15/lists/draw18.json + draw18_windows.sha256 (copied from r18/draw by `lists`, sha
re-checked), runner-mode loader R15_SELNPZ = r18/draw/draw18_windows.npz (override R18_NPZ).  Seeds = imod (i % 5), ONE run per window.
Binding evaluator = profile none_j0 = plain sim15, empty fidelity profile (r18/none_profile.json), exactly conf_r15's procedure.

ML arms (BOTH through the same code path = the fcabr runner, r16/run_fcabr_fid.py with the empty profile = `python3 -m fcabr.pipeline screen`, fast-sel):
  slot r15  = frozen R15 N3c-B3  config R15_CONFIG  (tree b92fedba...)
  slot r18c = R18c               config env R18C_CONFIG (default: = R15_CONFIG, the frozen R18 arm; only slot r15 runs).
              If R18c == R15 (same config) only slot r15 is run and the paired table is empty.
  FCABR_PATH must point at the fcabr package of the freeze (…/pipeline/r14/fcabr); the ML decisions of R15 through it equal the cand15 port
  (LEDGER 2026-11-06T04:02:26Z, audit 7a585c0b §5.1; `preflight` re-checks 8/8 SEL rows).
Comparators (cand15 run_screen2 as conf_r15): Thr + RobustMPC = comparators_thr_rmpc.json; BOLA = comparators_bola.json --bola-fix; Fugu = released Fugu
  mode c via r16/run_fugu_c.py (comparators_fugu.json).  One set of comparator rows serves both ML arms.

  python3 -I r18/conf_r18.py lists                          copy r18/draw/draw18.json + sha into cand15/lists (sha checked)
  python3 -I r18/conf_r18.py preflight                      plain frozen R15 via fcabr, empty profile, 8 SEL windows (i<8) == committed SEL rows (m, st, alt), else abort
  python3 -I r18/conf_r18.py rows none_j0 [K/N] [ml|comps|all]   rows -> cand15/runs/m/conf_r18_none_j0/<key>.s<K>of<N>.jsonl ; shards K of N (default: all of N=4
                                                              in parallel); spread containers by giving each its own K/N.  ml = both ML slots, comps = 4 comparators
  python3 -I r18/conf_r18.py count                          row counts only (G13: no value is read)
Other profiles (final_j0/final_j2, descriptive, may be omitted) run the same way with the r16/profiles file.
Env for a real run: FCABR_PATH, R15_MAIN (dev data root), R18C_CONFIG (optional); R18_LIST (default draw18) / R18_NPZ for the synthetic wiring test only."""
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
NPZ = HERE / "draw" / "draw18_windows.npz"
N = 4000
LIST = os.environ.get("R18_LIST", "draw18")
R15_CONFIG = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
R18C_CONFIG = os.environ.get("R18C_CONFIG", R15_CONFIG)          # R18 arm = frozen R15 (screen CHOICE): default = R15, so only slot r15 runs
SLOTS = {"r15": R15_CONFIG, **({"r18c": R18C_CONFIG} if R18C_CONFIG != R15_CONFIG else {})}      # slot -> fcabr config (= the rows' file key)
COMPS = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "released_robustmpc",
         "released_fugu": "released_fugu"}
COMP_JOBS = [("run_screen2.py", "comparators_thr_rmpc.json", []), ("run_screen2.py", "comparators_bola.json", ["--bola-fix"]),
             (str(W3 / "r16" / "run_fugu_c.py"), str(W3 / "r16" / "comparators_fugu.json"), [])]
SEL_NPZ_SHA16 = "adbffa00cd9f9e8a"


def out_dir(prof):
    return f"conf_r18_{prof}"


def lists():
    want = (HERE / "draw" / "draw18_windows.sha256").read_text().split()[0]
    assert hashlib.sha256(NPZ.read_bytes()).hexdigest() == want
    shutil.copy(HERE / "draw" / "draw18.json", C / "lists" / "draw18.json")
    shutil.copy(HERE / "draw" / "draw18_windows.sha256", C / "lists" / "draw18_windows.sha256")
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
    npz = os.environ.get("R18_NPZ", str(NPZ))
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
        ps.append(subprocess.Popen(["nice", "bash", "-c", " && ".join(sh)], env=env, stdout=open(f"/tmp/conf_r18_{prof}_{part}_{k}of{n}.log", "w"),
                                   stderr=subprocess.STDOUT))
    assert all(p.wait() == 0 for p in ps), "a shard failed (see /tmp/conf_r18_*.log)"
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
    sel = Path(os.environ.get("R18_SEL_NPZ", "/home/user/sel_windows.npz"))
    assert hashlib.sha256(sel.read_bytes()).hexdigest()[:16] == SEL_NPZ_SHA16, "SEL npz sha mismatch"
    lst = C / "lists"
    d = json.loads((lst / "sel.json").read_text())
    d["windows"] = [w for w in d["windows"] if w["i"] < 8]
    (lst / "_pf8.json").write_text(json.dumps(d))
    shutil.copy(lst / "sel_windows.sha256", lst / "_pf8_windows.sha256")
    out = Path(os.environ.get("R18_PF_OUT", "/tmp/claude-pf8")) / "rows"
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


if __name__ == "__main__":
    a = sys.argv[1:]
    {"lists": lambda: lists(), "preflight": lambda: preflight(), "count": lambda: count(),
     "rows": lambda: rows(a[1], a[2] if len(a) > 2 and "/" in a[2] else None, a[-1] if a[-1] in ("ml", "comps", "all") and len(a) > 2 else "all")}[a[0]]()
