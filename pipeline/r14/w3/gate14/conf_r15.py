"""R15 CONF look (single simulator look; pipeline/r15/AUDIT_RELEASES_R9_R14.md section 6; owner decision 2026-11-06T02:11Z: R15 = N3c-B3).  PREPARED, NOT RUN:
nothing here may run before the coordinator's go and the LEDGER freeze line (CONF windows are protected: no CONF row has been produced or read so far).
  python3 -I conf_r15.py rows      -> cand15/runs/m/conf_r15_r150k76: N3c-B3 (cand15/variants15_n3cb3.json) @ R15-0 + Thr / RobustMPC (run_screen2 comparator
                                      arms) + BOLA (--bola-fix, the gate's port), lists/conf.json, imod, K76, 4 shards.  Released Fugu mode c comes from X1
                                      (clock-fixed TCP, as runs/sel_v2_x1ck76): its V4+split rows must be copied to <rows dir>/released_fugu.s*of4.jsonl first.
  python3 -I conf_r15.py score REF -> gate14/results/R15_CONF/<arm>.jsonl.gz (600 windows, no unscored row, split present) + score_gate14 --cand R15_CONF
                                      --expect-n 600 --analysis-commit REF (REF = the commit pinned in the freeze line; analysis14 sha checked vs HASHES14).
Comparator procedure checked on 20 SEL windows (run_screen2 vs the committed SEL comparator rows): Thr and RobustMPC 20/20 identical without --bola-fix,
BOLA 20/20 with --bola-fix (m, st, alt, metrics)."""
import glob
import gzip
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
C = HERE.parent / "cand15"
M = HERE.parent / "progF" / "lc" / "models" / "r150"
OUT = "conf_r15_r150k76"
N3CB3 = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126"
ARMS = {"ml": N3CB3, "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "released_robustmpc",
        "released_fugu": "released_fugu"}


def run(variants, extra=()):
    common = ["--list", "lists/conf.json", "--out", OUT, "--plan-k", "76", "--fc-dir", str(M), "--rq-map", str(M / "rq_map.json")]
    ps = [subprocess.Popen([sys.executable, "-I", "run_screen2.py", "--variants", variants, "--shard", f"{k}/4", *common, *extra], cwd=C) for k in range(4)]
    assert all(p.wait() == 0 for p in ps)


def rows():
    run("variants15_n3cb3.json")
    run("comparators_thr_rmpc.json")
    run("comparators_bola.json", ["--bola-fix"])
    print("ML + Thr + RobustMPC + BOLA rows done; released_fugu (mode c) rows must come from X1")


def fugu(commit):
    """X1's blind mode-c rows (branch r14-x1-conf-fuguc at COMMIT, runs/conf_v2_x1ck76/released_fugu.s{k}of4.jsonl, raw v2 rows with st) -> finalized in
    place of the rows directory with the same inline scorer as every other arm (fcabr InlineScorer = rescore_main -> rescore_v4 -> add_split, checked
    identical); nothing is printed or read beyond the row count."""
    import os
    sys.path.insert(0, os.environ.get("FCABR_PATH", "/home/user/fc-abr-w6/pipeline/r14/fcabr"))
    from fcabr.pipeline.scoring import InlineScorer
    root = HERE.parents[3]
    subprocess.run(["git", "-C", str(root), "fetch", "-q", "origin", "r14-x1-conf-fuguc"], check=True)
    sc = InlineScorer(HERE.parent)
    n = 0
    for k in range(4):
        raw = subprocess.run(["git", "-C", str(root), "show", f"{commit}:pipeline/r14/w3/cand15/runs/conf_v2_x1ck76/released_fugu.s{k}of4.jsonl"], check=True,
                             capture_output=True, text=True).stdout.splitlines()
        out = C / "runs" / "m" / OUT / f"released_fugu.s{k}of4.jsonl"
        with out.open("w") as fh:
            for line in raw:
                r = sc.finalize(json.loads(line))
                r["source"] = f"X1 mode c, r14-x1-conf-fuguc {commit}"
                fh.write(json.dumps(r) + "\n")
                n += 1
    sc.close()
    print("released_fugu rows finalized:", n)


def score(ref):
    d = HERE / "results" / "R15_CONF"
    d.mkdir(parents=True, exist_ok=True)
    for arm, key in ARMS.items():
        rs = {}
        for f in sorted(glob.glob(str(C / "runs" / "m" / OUT / f"{key}.s*of4.jsonl"))):
            for line in open(f):
                r = json.loads(line)
                rs[r["i"]] = r
        assert len(rs) == 600, (arm, len(rs))
        assert all(not r["m"].get("unscored") and "ssim_db_switch_part" in r["m"] for r in rs.values()), arm
        with gzip.open(d / f"{arm}.jsonl.gz", "wt") as g:
            for i in sorted(rs):
                r = rs[i]
                r["slow"] = r["stratum"] == "slow"
                g.write(json.dumps(r) + "\n")
    subprocess.run([sys.executable, "-I", str(HERE / "score_gate14.py"), "--cand", "R15_CONF", "--expect-n", "600", "--b", "10000",
                    "--analysis-commit", ref, "--title", "R15 CONF single look (600 windows)"], cwd=HERE, check=True)


if __name__ == "__main__":
    {"rows": lambda: rows(), "fugu": lambda: fugu(sys.argv[2]), "score": lambda: score(sys.argv[2])}[sys.argv[1]]()
