"""R18 §5 simulator CONF (pipeline/r18/R18_PREREG.md §5, §2, §6): frozen R15 (N3c-B3) + Thr, BOLA, RobustMPC, Fugu (mode c) on the R18 draw
(4000 windows, r18/draw18.py seed 18), the R15 CONF procedure (gate14/conf_r15.py) parameterised:
  ML = run_screen2 cand15/variants15_n3cb3.json @ R15-0 (progF/lc/models/r150, rq_map), K 76, imod; Thr + RobustMPC = run_screen2
  comparators_thr_rmpc.json; BOLA = comparators_bola.json --bola-fix (the gate's port); Fugu = released Fugu in X1's mode c via
  r16/run_fugu_c.py (the same clock-fixed TCP mode as conf_r15's X1 rows, same CLI/inline scorer as every arm).
Windows: cand15/lists/draw18.json + draw18_windows.sha256 (copied from r18/draw), runner-mode loader R15_SELNPZ = r18/draw/draw18_windows.npz.
Profiles: BINDING = none_j0 = plain sim15, conf_r15.py literally (run_screen2 without a fidelity profile, one run, imod) — coordinator
21:17Z.  final_j0/final_j2 (r16/profiles, members 0+2 averaged per window, merge_seeds.mean_dict) are DESCRIPTIVE only.
ML implementation: W3's cand15 run_screen2 N3c-B3 (variants15_n3cb3.json), the code of the R15 CONF look; its decisions equal frozen fcabr
b92fedba (fcabr fast_sel, config srch_abm_..._tbk0.000126_batch): R15 CONF 600/600 and N3c-B3 held-out 4800/4800 identical (LEDGER 04:02:26Z,
gate14/results/fast_sel_audit/); fcabr preflight 8/8 SEL rows identical to sel_s2d (every R16 fcabr runner).
  python3 -I r18/conf_r18.py lists                 -> copy r18/draw/draw18.json + sha into cand15/lists (sha re-checked)
  python3 -I r18/conf_r18.py rows PROFILE [K/N]    -> cand15/runs/m/conf_r18_<PROFILE>/<arm>.s<k>of<N>.jsonl (all 5 arms; shards K of N, default all 4)
  python3 -I r18/conf_r18.py count                 -> row counts per arm/profile only (G13: no value is read)
  python3 -I r18/conf_r18.py score --unblocked      -> SEALED until the coordinator writes "R18 verdict unblocked"; gate14/results/R18_CONF_<prof>/
                                                      + score_gate14 --expect-n 4000 --b 10000 --analysis-commit origin/main (analysis14 sha asserted
                                                      19fbb188...); R18 sim bar: gate_holds AND z >= 4 on all 10 primaries under none (binding)."""
import glob
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
C = W3 / "cand15"
G = W3 / "gate14"
M = W3 / "progF" / "lc" / "models" / "r150"
PR = W3 / "r16" / "profiles"
NPZ = HERE / "draw" / "draw18_windows.npz"
N = 4000
A14 = "19fbb1887094aec97f8317747ae72c9750a47d469c4044195d8ee4e5d10dd240"
N3CB3 = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126"
ARMS = {"ml": N3CB3, "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "released_robustmpc",
        "released_fugu": "released_fugu"}
JOBS = [("run_screen2.py", "variants15_n3cb3.json", []), ("run_screen2.py", "comparators_thr_rmpc.json", []),
        ("run_screen2.py", "comparators_bola.json", ["--bola-fix"]), (str(W3 / "r16" / "run_fugu_c.py"), str(W3 / "r16" / "comparators_fugu.json"), [])]


def lists():
    want = (HERE / "draw" / "draw18_windows.sha256").read_text().split()[0]
    assert hashlib.sha256(NPZ.read_bytes()).hexdigest() == want
    shutil.copy(HERE / "draw" / "draw18.json", C / "lists" / "draw18.json")
    shutil.copy(HERE / "draw" / "draw18_windows.sha256", C / "lists" / "draw18_windows.sha256")
    print("lists ok", want[:16])


def rows(prof, shard=None):
    env = dict(os.environ, R15_SELNPZ=os.environ.get("R18_NPZ", str(NPZ)))
    out = f"conf_r18_{prof}"
    fid = [] if prof == "none_j0" else ["--fidelity", str(PR / f"{prof}.json")]
    n = int(shard.split("/")[1]) if shard else 4
    ks = [int(shard.split("/")[0])] if shard else range(n)
    common = ["--list", "lists/draw18.json", "--out", out, "--plan-k", "76", "--fc-dir", str(M), "--rq-map", str(M / "rq_map.json"), *fid]
    ps = []
    for k in ks:                                               # each shard runs the 4 jobs in sequence; shards in parallel
        cmd = " && ".join(" ".join([sys.executable, "-I", s, "--variants", v, "--shard", f"{k}/{n}", *common, *x]) for s, v, x in JOBS)
        ps.append(subprocess.Popen(["nice", "bash", "-c", cmd], cwd=C, env=env, stdout=open(f"/tmp/conf_r18_{prof}_{k}.log", "w"),
                                   stderr=subprocess.STDOUT))
    assert all(p.wait() == 0 for p in ps), "a shard failed (see /tmp/conf_r18_*.log)"
    print("ROWS_DONE", prof, shard or "all")


def load(prof, key):
    rs = {}
    for f in sorted(glob.glob(str(C / "runs" / "m" / f"conf_r18_{prof}" / f"{key}.s*of*.jsonl"))):
        for line in open(f):
            r = json.loads(line)
            rs[r["i"]] = r
    return rs


def count():
    for prof in ("final_j0", "final_j2", "none_j0"):
        print(prof, {a: len(load(prof, k)) for a, k in ARMS.items()})


def score(ev):
    if "--unblocked" not in sys.argv:
        raise SystemExit("conf_r18 score: SEALED (§6/G13): needs --unblocked after the coordinator's 'R18 verdict unblocked'")
    sys.path.insert(0, str(C))
    import merge_seeds as MS
    out = {}
    for prof, members in (("final", ("final_j0", "final_j2")), ("none", ("none_j0",))):
        d = G / "results" / f"R18_CONF_{prof}"
        d.mkdir(parents=True, exist_ok=True)
        for arm, key in ARMS.items():
            sets = [load(m, key) for m in members]
            assert all(len(s) == N for s in sets), (prof, arm, [len(s) for s in sets])
            assert all(not r["m"].get("unscored") and "ssim_db_switch_part" in r["m"] for s in sets for r in s.values()), arm
            with gzip.open(d / f"{arm}.jsonl.gz", "wt") as g:
                for i in sorted(sets[0]):
                    r = dict(sets[0][i])
                    if len(sets) > 1:
                        r["m"], r["st"] = MS.mean_dict([s[i]["m"] for s in sets]), MS.mean_dict([s[i]["st"] for s in sets])
                    r["slow"] = r["stratum"] == "slow"
                    g.write(json.dumps(r) + "\n")
        subprocess.run([sys.executable, "-I", str(G / "score_gate14.py"), "--cand", f"R18_CONF_{prof}", "--expect-n", str(N), "--b", "10000",
                        "--analysis-commit", "origin/main", "--title", f"R18 simulator CONF ({prof}, 4000 windows)"], cwd=G, check=True)
        g = json.loads((d / "gate.json").read_text())
        assert g["analysis14_sha256"] == A14
        z = g["primary_z"]
        assert len(z) == 10
        out[prof] = {"z": z, "gate_holds": bool(g["analysis"]["gate"]["gate_holds"]), "secondary_ok": bool(g["analysis"]["gate"]["secondary_ok"]),
                     "min_z": min(z.values()), "sim_bar_pass": bool(g["analysis"]["gate"]["gate_holds"]) and min(z.values()) >= 4.0}
    verdict = {"evaluator": ev, "sim_conf_pass": out[ev]["sim_bar_pass"], "other_profile_descriptive": [p for p in out if p != ev]}
    (HERE / "CONF18_SIM.json").write_text(json.dumps({"results": out, "verdict": verdict, "analysis14_sha256": A14}, indent=1) + "\n")
    print(json.dumps(verdict))


if __name__ == "__main__":
    a = sys.argv[1:]
    {"lists": lambda: lists(), "rows": lambda: rows(a[1], a[2] if len(a) > 2 else None), "count": lambda: count(),
     "score": lambda: score("none")}[a[0]]()
