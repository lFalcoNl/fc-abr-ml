"""R20 simulator CONF RUNNER (PRE-FREEZE, NOT REGISTERED, NOT RUN).  BLIND: rows are produced and committed; no score or metric value is computed, read or
printed here.  Port of r19/conf_r19.py (which stays untouched).

Windows: the R20 draw simulator set, pipeline/r20/draw/draw20.json + draw20_windows.npz + draw20_windows.sha256 (draw19.json format: {source, n, npz_sha256,
windows:[{i,set,pos,name,stratum,seed,month,browser}]}, seed = i % 5).  n is read from draw20.json (never hardcoded); it must equal N_EXPECTED = sim_slow + sim_normal of DRAW20_PARAMS.json
(prereg V3.2: 8,000 slow + 4,000 normal; browser subset 3,250 slow + 2,000 normal; read from DRAW20_PARAMS.json, checked by `lists`).  `lists` copies draw20.json + the sha into
cand15/lists (sha re-checked three ways: npz bytes == .sha256 == draw20.json npz_sha256); runner-mode loader R15_SELNPZ = the npz.  ONE run per window.
Binding evaluator = profile none_j0 = plain sim15, empty fidelity profile (r20/none_profile.json, byte copy of r19/none_profile.json), as conf_r19.

Arms (slot -> rows file key), single source pipeline/r20/IDENTITY_R20_SIM.json:
  ml       -> r19n      R19n (tree 4c6f982e...)              } fcabr runner (r16/run_fcabr_fid.py, empty profile = `python3 -m fcabr.pipeline screen`);
  r15      -> R15 cfg   frozen R15 N3c-B3 (tree b92fedba...) } tree of each slot re-checked with fcabr named.tree_sha256; r15 is a FULL arm.
  (7-arm kit since pilot 3: the candidate slot r20 = R20b was dropped, DECISIONS 2026-11-13; a development table may still carry it, then it runs as
  a third ML slot.)
  comparators (cand15 run_screen2, exactly as conf_r19): dashjs_throughput + released_robustmpc (comparators_thr_rmpc.json), dashjs_bola
              (comparators_bola.json --bola-fix), released_fugu (r16/run_fugu_c.py, mode c; needs pipeline/r14/x1/simtcp_clock.py + simtcp_r1.py,
              byte copies of claude/r14-x1 fedb8648 blobs bff160eb / 09fc9984, absent from the R19 kit and added to the R20 kit with this runner).
  pensieve -> HOOK.  While the identity slot is "pending" (or the adapter is absent) the runner refuses to produce pensieve rows.  When delivered (branch
              claude/r20-pensieve) the slot must read {status: "frozen", frozen_verified: true, adapter: "pipeline/r20/pensieve/sim_adapter.py",
              adapter_sha256, key, tree_sha256} and the adapter module must define
                ROW_KEY: str                                   (rows file key; must equal the slot's key)
                tree_sha256() -> str                           (must equal the slot's tree_sha256)
                shard_cmd(*, w3, list_name, k, n, out_dir) -> list[str]
              The command runs with cwd = W3 and env R15_SELNPZ = the draw npz and writes run_screen2-format rows (i, name, stratum, key, v, m, alt, st) to
              out_dir/<ROW_KEY>.s<k>of<n>.jsonl, resumable.  The adapter file's sha256 is checked against adapter_sha256 before it is imported.

  python3 -I r20/conf_r20.py lists                                copy draw20.json + sha into cand15/lists (sha checked, n and strata checked)
  python3 -I r20/conf_r20.py preflight                            (0) slot trees == fcabr named.tree_sha256; (1) plain frozen R15 via fcabr on 8 SEL windows
                                                                  == committed SEL rows; (2) R19n and R15 on the first PREFLIGHT_N = 20 windows of the R18 draw
                                                                  == committed dev rows, bit-identical.  No r20b check: no committed r20b dev rows exist in the
                                                                  tree (searched cand15/runs/m, pipeline/r20 and origin/claude/r20-prereg pipeline/r20/dev:
                                                                  only configs and reports; the R20 dev rows live outside the repository), so it is skipped.
  python3 -I r20/conf_r20.py rows none_j0 [K/N] [ml|comps|pensieve|all]
                                                                  rows -> cand15/runs/m/conf_r20_none_j0/<key>.s<K>of<N>.jsonl (default N = 8 shards).
                                                                  ml = slots ml, r15 (+ r20 if a table has it); comps = 4 comparators; pensieve = the hook; all = everything
                                                                  (refuses while pensieve is pending unless R20_SIM_ALLOW_PENDING=1, for tests only).
  python3 -I r20/conf_r20.py count                                distinct window counts per key only (BLIND: only the "i" field of a row is used)
Env for a real run: FCABR_PATH (the freeze's pipeline/r14/fcabr), R15_MAIN (dev data root).
Test-only env: R20_DRAW_DIR (dir holding draw20.json/npz/sha), R20_LIST (list name in cand15/lists, default draw20), R20_NPZ, R20_N (N_EXPECTED),
R20_OUT (output dir name under cand15/runs/m, default conf_r20_none_j0), R20_SIM_ALLOW_PENDING."""
import glob
import hashlib
import importlib.util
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
ROOT20 = ROOT / "pipeline" / "r20"
DRAW_DIR = Path(os.environ.get("R20_DRAW_DIR", str(ROOT20 / "draw")))
NPZ = Path(os.environ.get("R20_NPZ", str(DRAW_DIR / "draw20_windows.npz")))
PARAMS20 = json.loads((ROOT / "pipeline" / "r20" / "draw" / "DRAW20_PARAMS.json").read_text())       # the registered sizes (prereg V3.2: 8,000 + 4,000; browser 3,250 + 2,000)
N_REG = PARAMS20["sim_slow"] + PARAMS20["sim_normal"]
N_EXPECTED = int(os.environ.get("R20_N", str(N_REG)))     # count check; the draw's own n is read from draw20.json
NSHARDS = 8
LIST = os.environ.get("R20_LIST", "draw20")
PROF = "none_j0"
OUT = os.environ.get("R20_OUT", f"conf_r20_{PROF}")
R15_CONFIG = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
IDENTITY = ROOT20 / "IDENTITY_R20_SIM.json"
ML_SLOTS7 = ("ml", "r15")                                   # 7-arm kit since pilot 3 (R20b dropped, DECISIONS 2026-11-13); a table may add the candidate slot r20
PARTS = ("ml", "comps", "pensieve", "all")


def identity(path=None) -> dict:
    """The identity table's slots, validated: exactly ml, r15, pensieve (+ r20 in a development table); the ML slots frozen_verified with a config and
    a tree; r15 = frozen R15."""
    t = json.loads(Path(path or IDENTITY).read_text())["slots"]
    ml = ml_slots(t)
    assert set(t) == {*ml, "pensieve"}, sorted(t)
    for s in ml:
        assert t[s]["frozen_verified"] is True and t[s]["config"] and len(t[s]["tree_sha256"]) == 64, s
    assert t["r15"]["config"] == R15_CONFIG and t["ml"]["config"] != R15_CONFIG
    if "r20" in t:
        assert t["r20"]["config"] not in (R15_CONFIG, t["ml"]["config"])
    return t


def ml_slots(t) -> tuple:
    return ("ml", "r20", "r15") if "r20" in t else ML_SLOTS7


def identity_slots(path=None) -> dict:
    """{slot: fcabr config} for the ML slots (config = rows file key)."""
    t = identity(path)
    return {s: t[s]["config"] for s in ml_slots(t)}


SLOTS = identity_slots()
TREES = {s: identity()[s]["tree_sha256"] for s in SLOTS}
ML_SLOTS = tuple(SLOTS)
COMPS = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "released_robustmpc",
         "released_fugu": "released_fugu"}
COMP_JOBS = [("run_screen2.py", "comparators_thr_rmpc.json", []), ("run_screen2.py", "comparators_bola.json", ["--bola-fix"]),
             (str(W3 / "r16" / "run_fugu_c.py"), str(W3 / "r16" / "comparators_fugu.json"), [])]
DEV_ROWS = {"r15": Path(os.environ.get("R20_DEV_ROWS_R15", str(C / "runs" / "m" / "conf_r18_none_j0"))),     # committed dev rows on the R18 draw
            "ml": Path(os.environ.get("R20_DEV_ROWS_R19N", str(C / "runs" / "m" / "conf_r19_r19n")))}
R18_NPZ = W3 / "r18" / "draw" / "draw18_windows.npz"
PREFLIGHT_N = 20
SEL_NPZ_SHA16 = "adbffa00cd9f9e8a"


class PensievePending(SystemExit):
    pass


def pensieve_adapter(path=None):
    """The validated pensieve adapter module, or raise PensievePending with the reason (slot pending / adapter absent / sha or tree mismatch)."""
    p = identity(path)["pensieve"]
    if p.get("status") != "frozen" or p.get("frozen_verified") is not True:
        raise PensievePending(f"PENSIEVE PENDING: identity slot pensieve has status {p.get('status')!r} (needs 'frozen' + frozen_verified); "
                              "deliver pipeline/r20/pensieve/sim_adapter.py (claude/r20-pensieve) and pin it in IDENTITY_R20_SIM.json, or run part ml / comps")
    f = ROOT / p["adapter"]
    if not f.is_file():
        raise PensievePending(f"PENSIEVE PENDING: adapter {p['adapter']} is absent")
    if hashlib.sha256(f.read_bytes()).hexdigest() != p["adapter_sha256"]:
        raise SystemExit(f"PENSIEVE REFUSED: {p['adapter']} sha256 differs from the identity table")
    spec = importlib.util.spec_from_file_location("r20_pensieve_sim_adapter", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if mod.ROW_KEY != p["key"] or mod.tree_sha256() != p["tree_sha256"]:
        raise SystemExit("PENSIEVE REFUSED: adapter ROW_KEY / tree_sha256 differ from the identity table")
    return mod


def lists():
    sha_file = (DRAW_DIR / "draw20_windows.sha256").read_text().split()[0]
    d = json.loads((DRAW_DIR / "draw20.json").read_text())
    assert hashlib.sha256(NPZ.read_bytes()).hexdigest() == sha_file == d["npz_sha256"], "draw20 npz sha mismatch"
    w = d["windows"]
    n = d["n"]
    assert n == len(w) == N_EXPECTED, f"draw20 n = {n} / {len(w)}, expected {N_EXPECTED}"
    assert [x["i"] for x in w] == list(range(n)) and all(x["seed"] == x["i"] % 5 for x in w), "window ids / seeds"
    assert all(set(x) >= {"i", "set", "pos", "name", "stratum", "seed", "month", "browser"} for x in w), "window keys"
    if N_EXPECTED == N_REG:
        cnt = {(st, b): sum(x["stratum"] == st and bool(x["browser"]) == b for x in w) for st in ("slow", "normal") for b in (True, False)}
        assert cnt[("slow", True)] + cnt[("slow", False)] == PARAMS20["sim_slow"] and cnt[("normal", True)] + cnt[("normal", False)] == PARAMS20["sim_normal"], "strata"
        assert cnt[("slow", True)] == PARAMS20["browser_slow"] and cnt[("normal", True)] == PARAMS20["browser_normal"], "browser subset"
    shutil.copy(DRAW_DIR / "draw20.json", C / "lists" / f"{LIST}.json")
    shutil.copy(DRAW_DIR / "draw20_windows.sha256", C / "lists" / f"{LIST}_windows.sha256")
    print("lists ok", LIST, n, sha_file[:16])


def draw_n() -> int:
    """n of the copied list cand15/lists/<LIST>.json (= draw20.json), or None before `lists`."""
    f = C / "lists" / f"{LIST}.json"
    return json.loads(f.read_text())["n"] if f.is_file() else None


def check_lists():
    """cand15/lists/<LIST>.json and its sha must be the byte copies made by `lists` (re-checked before rows)."""
    for a, b in ((DRAW_DIR / "draw20.json", C / "lists" / f"{LIST}.json"), (DRAW_DIR / "draw20_windows.sha256", C / "lists" / f"{LIST}_windows.sha256")):
        assert b.is_file() and a.read_bytes() == b.read_bytes(), f"{b} missing or not a copy of {a}: run `lists` first"


def fcabr_env(npz):
    fc = os.environ.get("FCABR_PATH")
    assert fc and (Path(fc) / "fcabr").is_dir(), "FCABR_PATH must point at the freeze's pipeline/r14/fcabr"
    return dict(os.environ, R15_SELNPZ=str(npz), FCABR_PATH=fc)


def verify_trees():
    """Every ML slot's tree_sha256 == fcabr named.tree_sha256(config) of the fcabr at FCABR_PATH."""
    fc = fcabr_env(NPZ)["FCABR_PATH"]
    code = "import sys, json; sys.path.insert(0, sys.argv[1]); from fcabr.variants import named; print(json.dumps([named.tree_sha256(c) for c in sys.argv[2:]]))"
    p = subprocess.run([sys.executable, "-I", "-c", code, fc, *SLOTS.values()], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr[-800:]
    got = dict(zip(SLOTS, json.loads(p.stdout.strip().splitlines()[-1])))
    bad = [s for s in SLOTS if got[s] != TREES[s]]
    assert not bad, f"TREE MISMATCH: slots {bad} differ from IDENTITY_R20_SIM.json"
    print("TREES_OK", {s: TREES[s][:8] for s in SLOTS})


def ml_cmd(cfg, k, n, out, list_name=None):
    return [sys.executable, "-I", str(W3 / "r16" / "run_fcabr_fid.py"), "--fidelity", str(HERE / "none_profile.json"), "screen", "--w3", str(ROOT),
            "--list", list_name or LIST, "--config", cfg, "--shard", f"{k}/{n}", "--out", str(out)]


def resolve_parts(part):
    """part -> (run_ml, run_comps, run_pensieve); refuses pensieve / all while the pensieve slot is pending (all: unless R20_SIM_ALLOW_PENDING=1)."""
    assert part in PARTS, f"part must be one of {PARTS}"
    want_p = part in ("pensieve", "all")
    adapter = None
    if want_p:
        try:
            adapter = pensieve_adapter()
        except PensievePending as e:
            if part == "all" and os.environ.get("R20_SIM_ALLOW_PENDING") == "1":
                print("WARNING (test only): R20_SIM_ALLOW_PENDING=1, pensieve skipped:", e, flush=True)
                want_p = False
            else:
                raise SystemExit(f"{e}\nREFUSED: rows part {part!r} needs the pensieve arm; use part ml or comps while it is pending")
    return part in ("ml", "all"), part in ("comps", "all"), want_p, adapter


def rows(prof, shard=None, part="all"):
    assert prof == PROF, f"R20 simulator rows use the binding evaluator {PROF} only"
    do_ml, do_comps, do_p, adapter = resolve_parts(part)
    check_lists()
    npz = str(NPZ)
    env = dict(os.environ, R15_SELNPZ=npz)
    n = int(shard.split("/")[1]) if shard else NSHARDS
    ks = [int(shard.split("/")[0])] if shard else range(n)
    assert all(0 <= k < n for k in ks), shard
    outd = C / "runs" / "m" / OUT
    common = ["--list", f"lists/{LIST}.json", "--out", OUT, "--plan-k", "76", "--fc-dir", str(M), "--rq-map", str(M / "rq_map.json")]
    if do_ml or do_p:
        env = fcabr_env(npz)                 # asserts FCABR_PATH
    if do_ml:
        verify_trees()
    outd.mkdir(parents=True, exist_ok=True)
    ps = []
    for k in ks:                             # each shard runs its jobs in sequence; shards in parallel
        sh = []
        if do_ml:
            sh += [f"cd {W3}"] + [" ".join(map(str, ml_cmd(cfg, k, n, outd))) for cfg in SLOTS.values()]
        if do_comps:
            sh += [f"cd {C}"] + [" ".join(map(str, [sys.executable, "-I", s, "--variants", v, "--shard", f"{k}/{n}", *common, *x])) for s, v, x in COMP_JOBS]
        if do_p:
            sh += [f"cd {W3}", " ".join(map(str, adapter.shard_cmd(w3=W3, list_name=LIST, k=k, n=n, out_dir=outd)))]
        log = f"/tmp/conf_r20_{prof}_{part}_{k}of{n}.log"
        ps.append((log, subprocess.Popen(["nice", "bash", "-c", " && ".join(sh)], env=env, stdout=open(log, "w"), stderr=subprocess.STDOUT)))
    failed = [log for log, p in ps if p.wait() != 0]
    assert not failed, f"shard(s) failed, see {failed}"
    print("ROWS_DONE", prof, shard or "all", part)


def row_keys():
    """{arm label: rows file key}: the three ML slots, the four comparators, and pensieve if its slot is frozen."""
    keys = {**SLOTS, **COMPS}
    p = identity()["pensieve"]
    if p.get("status") == "frozen":
        keys["pensieve"] = p["key"]
        for k in p.get("extra_keys", []):                  # descriptive sensitivity arms of the adapter (pensieve_norepl)
            keys[k] = k
    return keys


def count_ids(key, outd=None) -> int:
    """Distinct window ids of a key over every shard file.  BLIND: only the 'i' field is used; no metric value is read."""
    ids = set()
    for f in sorted(glob.glob(str(Path(outd or C / "runs" / "m" / OUT) / f"{key}.s*of*.jsonl"))):
        for line in open(f):
            if line.strip():
                ids.add(int(json.loads(line)["i"]))
    return len(ids)


def count():
    outd = C / "runs" / "m" / OUT
    if outd.is_dir():
        print(OUT, {a: count_ids(k, outd) for a, k in row_keys().items()}, "expected", draw_n(), "N_EXPECTED", N_EXPECTED)
    else:
        print(OUT, "no rows")


def compare_rows(new: dict, ref: dict, n: int = PREFLIGHT_N) -> tuple[int, int]:
    """(rows compared, rows that differ) over the windows i < n present in both dicts; a row = (m, st, alt).  Equality only; no value is printed."""
    ids = [i for i in range(n) if i in new and i in ref]
    return len(ids), sum((new[i]["m"], new[i]["st"], new[i]["alt"]) != (ref[i]["m"], ref[i]["st"], ref[i]["alt"]) for i in ids)


def read_rows(directory: Path, key: str) -> dict:
    rs = {}
    for f in sorted(glob.glob(str(Path(directory) / f"{key}.s*of*.jsonl"))):
        for line in open(f):
            r = json.loads(line)
            rs[r["i"]] = r
    return rs


def preflight():
    """Plain frozen R15 through fcabr (empty profile) on SEL windows i<8 must equal the committed R15 SEL rows (as conf_r19)."""
    sel = Path(os.environ.get("R20_SEL_NPZ", str(C / "lists" / "sel_windows.npz")))
    assert hashlib.sha256(sel.read_bytes()).hexdigest()[:16] == SEL_NPZ_SHA16, "SEL npz sha mismatch"
    lst = C / "lists"
    d = json.loads((lst / "sel.json").read_text())
    d["windows"] = [w for w in d["windows"] if w["i"] < 8]
    (lst / "_pf8r20.json").write_text(json.dumps(d))
    shutil.copy(lst / "sel_windows.sha256", lst / "_pf8r20_windows.sha256")
    out = Path(os.environ.get("R20_PF_OUT", "/tmp/claude-pf-r20")) / "rows"
    shutil.rmtree(out.parent, ignore_errors=True)
    try:
        p = subprocess.run(ml_cmd(R15_CONFIG, 0, 1, out, "_pf8r20"), cwd=W3, env=fcabr_env(sel), capture_output=True, text=True)
        assert p.returncode == 0, p.stderr[-800:]
        ref = {}
        for g in glob.glob(str(C / "runs/m/sel_s2d_r150k76/*tbk0.000126.s*of4.jsonl")):
            for line in open(g):
                q = json.loads(line)
                ref[q["i"]] = q
        n, bad = compare_rows(read_rows(out, R15_CONFIG), ref, 8)
        print("PREFLIGHT", n, "rows", bad, "differ")
        assert n == 8, "PREFLIGHT ABORT: rows"
        assert bad == 0, "PREFLIGHT ABORT: fcabr R15 rows != committed SEL rows"
    finally:
        for f in ("_pf8r20.json", "_pf8r20_windows.sha256"):
            (lst / f).unlink(missing_ok=True)
    print("PREFLIGHT_OK")


def preflight_dev():
    """R19n (slot ml) and frozen R15 (slot r15) re-run through the fcabr runner on the first PREFLIGHT_N windows of the R18 draw must equal the committed
    dev rows (DEV_ROWS), bit-identical.  Slot r20 (r20b_5): skipped, no committed r20b dev rows exist in the tree (see the module docstring)."""
    lst = C / "lists"
    d = json.loads((lst / "draw18.json").read_text())
    d["windows"] = [w for w in d["windows"] if w["i"] < PREFLIGHT_N]
    (lst / "_pf20r20.json").write_text(json.dumps(d))
    shutil.copy(lst / "draw18_windows.sha256", lst / "_pf20r20_windows.sha256")
    base = Path(os.environ.get("R20_PF_OUT", "/tmp/claude-pf-r20")) / "pf20"
    shutil.rmtree(base, ignore_errors=True)
    try:
        for slot in ("ml", "r15"):
            cfg, out = SLOTS[slot], base / slot
            p = subprocess.run(ml_cmd(cfg, 0, 1, out, "_pf20r20"), cwd=W3, env=fcabr_env(R18_NPZ), capture_output=True, text=True)
            assert p.returncode == 0, p.stderr[-800:]
            n, bad = compare_rows(read_rows(out, cfg), read_rows(DEV_ROWS[slot], cfg))
            print("PREFLIGHT_DEV", slot, n, "rows", bad, "differ")
            assert n == PREFLIGHT_N, f"PREFLIGHT_DEV ABORT: {slot}: {n} rows compared"
            assert bad == 0, f"PREFLIGHT_DEV ABORT: {slot}: rows differ from the committed dev rows"
        if "r20" in SLOTS:
            print("PREFLIGHT_DEV r20 skipped: no committed r20b dev rows in the tree")
    finally:
        for f in ("_pf20r20.json", "_pf20r20_windows.sha256"):
            (lst / f).unlink(missing_ok=True)
    print("PREFLIGHT_DEV_OK")


def main(a):
    if a[0] == "rows":
        assert len(a) >= 2, "rows none_j0 [K/N] [ml|comps|pensieve|all]"
        shard = next((x for x in a[2:] if "/" in x), None)
        part = next((x for x in a[2:] if x in PARTS), "all")
        assert all(x == shard or x == part for x in a[2:]), f"unknown argument in {a[2:]}"
        return rows(a[1], shard, part)
    {"lists": lists, "preflight": lambda: (verify_trees(), preflight(), preflight_dev()), "count": count}[a[0]]()


if __name__ == "__main__":
    main(sys.argv[1:])
