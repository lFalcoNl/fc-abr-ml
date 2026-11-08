"""R19 simulator development check driver (DECISIONS 2026-11-08 R19 startup fix + development loop policy).

Reusable per iteration: the ML arm is a fcabr variant name (r19a, r19b, ...); comparator rows are the R18 rows
(branches r18-sim-s0..s3), reused after a bit-identical reproduction check (`repro`).

  python3 -I r19_sim.py windows                      the 20 reproduction windows (printed, list file written)
  python3 -I r19_sim.py repro [ARM ...]              re-run the 20 windows of the comparators / r15 into a scratch dir and compare with the R18 rows
  python3 -I r19_sim.py ml VARIANT [K/N]             the ML arm on the 4000 R18 windows -> cand15/runs/m/conf_r19_<VARIANT>/ (N shards in parallel, default 4)
  python3 -I r19_sim.py score VARIANT                SIMCHECK_<VARIANT>.md/.json (gate, 80-cell cross-check, paired R19-R15, PASS criterion)

Env: R19_R18ROWS (dir holding the R18 conf_r18_none_j0 rows; default /home/user/r18rows/...), R15_MAIN (default /home/user/fc-abr),
FCABR_PATH (default this checkout's pipeline/r14/fcabr). The 4000-window list is the R18 draw (cand15/lists/draw18.json, sha-checked).
"""
import glob
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
W3 = ROOT / "pipeline" / "r14" / "w3"
C = W3 / "cand15"
M = W3 / "progF" / "lc" / "models" / "r150"
NPZ = W3 / "r18" / "draw" / "draw18_windows.npz"
R15 = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
R18ROWS = Path(os.environ.get("R19_R18ROWS", "/home/user/r18rows/pipeline/r14/w3/cand15/runs/m/conf_r18_none_j0"))
COMPS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
COMP_JOBS = {  # arm -> (script, variants file, extra args); thr+rmpc share one invocation as in conf_r18
    "dashjs_throughput": ("run_screen2.py", "comparators_thr_rmpc.json", []),
    "released_robustmpc": ("run_screen2.py", "comparators_thr_rmpc.json", []),
    "dashjs_bola": ("run_screen2.py", "comparators_bola.json", ["--bola-fix"]),
    "released_fugu": (str(W3 / "r16" / "run_fugu_c.py"), str(W3 / "r16" / "comparators_fugu.json"), []),
}
NOISE = ("secs", "run_key", "cache")      # row fields that are not results


def env():
    e = dict(os.environ, R15_SELNPZ=str(NPZ), FCABR_PATH=os.environ.get("FCABR_PATH", str(ROOT / "pipeline" / "r14" / "fcabr")),
             R15_MAIN=os.environ.get("R15_MAIN", "/home/user/fc-abr"))
    e.pop("PYTHONPATH", None)
    return e


def load_rows(d, key):
    rs = {}
    for f in sorted(glob.glob(str(Path(d) / f"{key}.s*of*.jsonl"))):
        for line in open(f):
            r = json.loads(line)
            rs[r["i"]] = r
    return rs


def sel20():
    """20 windows: 12 evenly spread over i, plus 8 where the R18 dashjs_throughput arm abandoned segment 0 (delivered first rung 0 although every arm asks for 2) -
    the windows where fix A matters. Deterministic from the R18 rows."""
    thr = load_rows(R18ROWS, "dashjs_throughput")
    ab = sorted(i for i, r in thr.items() if r["st"]["first_rung"] == 0)
    spread = list(range(7, 4000, 333))[:12]
    pick = sorted(set(spread) | set(ab[:: max(1, len(ab) // 8)][:8]))
    return pick[:20] if len(pick) >= 20 else pick + [i for i in range(1, 4000) if i not in pick][: 20 - len(pick)], ab


def write_list(name, idx):
    d = json.loads((C / "lists" / "draw18.json").read_text())
    d["windows"] = [w for w in d["windows"] if w["i"] in set(idx)]
    assert len(d["windows"]) == len(idx), (len(d["windows"]), len(idx))
    (C / "lists" / f"{name}.json").write_text(json.dumps(d))
    (C / "lists" / f"{name}_windows.sha256").write_text((C / "lists" / "draw18_windows.sha256").read_text())


def check_draw():
    want = (C / "lists" / "draw18_windows.sha256").read_text().split()[0]
    assert hashlib.sha256(NPZ.read_bytes()).hexdigest() == want, "draw18 npz sha mismatch"


def ml_cmd(cfg, lst, k, n, out):
    return [sys.executable, "-I", str(W3 / "r16" / "run_fcabr_fid.py"), "--fidelity", str(W3 / "r18" / "none_profile.json"), "screen", "--w3", str(ROOT),
            "--list", lst, "--config", cfg, "--shard", f"{k}/{n}", "--out", str(out)]


def comp_cmd(arm, lst, k, n, out):
    s, v, x = COMP_JOBS[arm]
    common = ["--list", f"lists/{lst}.json", "--out", str(out), "--plan-k", "76", "--fc-dir", str(M), "--rq-map", str(M / "rq_map.json")]
    return [sys.executable, "-I", s, "--variants", v, "--shard", f"{k}/{n}", *common, *x]


def run(cmds_by_shard, tag):
    ps = [subprocess.Popen(["nice", "bash", "-c", " && ".join(f"cd {cwd} && " + " ".join(map(str, c)) for cwd, c in cmds)], env=env(),
                           stdout=open(f"/tmp/r19_{tag}_{k}.log", "w"), stderr=subprocess.STDOUT) for k, cmds in enumerate(cmds_by_shard)]
    bad = [k for k, p in enumerate(ps) if p.wait() != 0]
    assert not bad, f"shards {bad} failed (see /tmp/r19_{tag}_*.log)"


def same(a, b):
    return {k: v for k, v in a.items() if k not in NOISE} == {k: v for k, v in b.items() if k not in NOISE}


def repro(arms):
    check_draw()
    idx, ab = sel20()
    write_list("chk20", idx)
    out = Path(f"/tmp/r19_repro")
    res = {"windows": idx, "dashjs_seg0_abandon_windows_in_R18": len(ab), "arms": {}}
    for arm in arms:
        d = out / arm
        if d.exists():
            for f in d.glob("*"):
                f.unlink()
        d.mkdir(parents=True, exist_ok=True)
        if arm == "r15":
            run([[(W3, ml_cmd(R15, "chk20", 0, 1, d))]], f"repro_{arm}")
            key = R15
        else:
            run([[(C, comp_cmd(arm, "chk20", 0, 1, d))]], f"repro_{arm}")
            key = arm
        new, old = load_rows(d, key), load_rows(R18ROWS, key)
        diff = [i for i in idx if i not in new or not same(new[i], old[i])]
        res["arms"][arm] = {"n": len(new), "differ": diff}
        print("REPRO", arm, len(new), "rows", len(diff), "differ", diff, flush=True)
    (HERE / "REPRO20.json").write_text(json.dumps(res, indent=1))
    assert all(not v["differ"] for v in res["arms"].values()), "REPRODUCTION FAILED: stop and report"


def ml(variant, shard=None):
    check_draw()
    n = int(shard.split("/")[1]) if shard else 4
    ks = [int(shard.split("/")[0])] if shard else range(n)
    out = C / "runs" / "m" / f"conf_r19_{variant}"
    out.mkdir(parents=True, exist_ok=True)
    run([[(W3, ml_cmd(variant, "draw18", k, n, out))] for k in ks], f"ml_{variant}")
    print("ROWS_DONE", variant, shard or "all")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "windows":
        idx, ab = sel20()
        write_list("chk20", idx)
        print(idx, len(ab))
    elif a[0] == "repro":
        repro(a[1:] or ["r15", *COMPS])
    elif a[0] == "ml":
        ml(a[1], a[2] if len(a) > 2 else None)
    else:
        sys.exit("see docstring")
