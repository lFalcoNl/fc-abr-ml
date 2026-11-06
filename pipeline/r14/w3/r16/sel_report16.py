"""R16 SEL re-rank, DESCRIPTIVE only (coordinator DECISIONS ff363cb6: the fitted sim is not trusted for stall ranking; report the other 9 tests and VMAF
cost, under the fitted 'final' profile AND plain sim15 'none'; R16-V: label ML margins on the RMPC/Fugu rebuffer and Yin tests under 'final' as likely
overstated, the final profile over-stalls the comparators on normal windows).
Per cell and profile: rows averaged per window over members (final: members 0 and 2, ML and each comparator; none: the single plain run), then
gate14/score_gate14.py (main analysis14, B 10000) -> 10 primary z, secondary_ok.  Also the registered C1 kill check (prereg 11:18:34Z): pooled vmaf_mean
vs c01 > 0.1 lower, or any of the other 9 primaries (all but Thr rebuffer) not Holm-rejected under the evaluator ('final').
  python3 -I r16/sel_report16.py [--b 10000]      -> r16/SEL_REPORT16.md, r16/SEL_REPORT16.json"""
import gzip
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
ROOT = W3.parents[2]
G = W3 / "gate14"
M = W3 / "cand15" / "runs" / "m"
sys.path.insert(0, str(W3 / "cand15"))
import merge_seeds as MS  # noqa: E402

COMPS = ("dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu")
NONE_COMP = {"dashjs_throughput": "runs/sel_v2k76imod/dashjs_throughput.s*", "dashjs_bola": "runs/sel_v2k76imod/dashjs_bola.s*",
             "released_robustmpc": "runs/sel_v2k76imod/released_robustmpc.s*", "released_fugu": "runs/sel_v2_x1ck76/released_fugu.s*"}
LOCAL_NONE = {"c01_R15_n3cb3": "sel_s2d_r150k76/*tbk0.000126.s*of4.jsonl", "c02_n8_k9.7": "sel_s2c_r150k76/*_swr.s*of4.jsonl",
              "c04_n3cb_k5.59_rdk0.000529": "sel_s2b_r150k76/*.s*of4.jsonl", "c06_n3c_k5.59": "sel_s2_r150k76/*.s*of4.jsonl"}
CELLS = ["c01_R15_n3cb3", "c02_n8_k9.7", "c03_n8_k4.85", "c04_n3cb_k5.59_rdk0.000529", "c05_n3cb_k5.59_rdk0.00106", "c06_n3c_k5.59", "c07_base_j2",
         "c08_R14pick_f100", "c09_R15_bm0.3", "c10_R15_bm0.6", "c11_bro0.0188", "c12_bro0.0188_lrs0.96"]


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout


BRANCHES = [b.strip().removeprefix("origin/") for b in git("branch", "-r").split() if "r16-w3-sel-" in b]


def from_branch(cell, sub):
    """rows of runs/m/r16sel_<cell>_<sub>/ from whichever runner branch holds that directory."""
    rel = f"pipeline/r14/w3/cand15/runs/m/r16sel_{cell}_{sub}"
    for b in BRANCHES:
        if not b.startswith(f"r16-w3-sel-{cell}-"):
            continue
        fs = [f for f in git("ls-tree", "-r", "--name-only", f"origin/{b}", rel).split() if f.endswith(".jsonl")]
        if fs:
            rows = {}
            for f in fs:
                for line in git("show", f"origin/{b}:{f}").splitlines():
                    r = json.loads(line)
                    rows[r["i"]] = r
            return rows
    raise FileNotFoundError(rel)


def local(pat):
    rows = {}
    for f in sorted((W3 / "cand15").glob(pat)):
        if f.name.endswith(".json"):
            continue
        for line in open(f):
            r = json.loads(line)
            rows[r["i"]] = r
    return rows


def mean_rows(sets):
    out = {}
    for i in sets[0]:
        r0 = sets[0][i]
        out[i] = {"i": i, "name": r0["name"], "stratum": r0["stratum"], "key": r0.get("key"), "v": 2, "m": MS.mean_dict([s[i]["m"] for s in sets]),
                  "st": MS.mean_dict([s[i]["st"] for s in sets])} if len(sets) > 1 else r0
    return out


def ml_rows(cell, prof):
    if prof == "final":
        sub = ("final_j0", "final_j2") if cell.startswith(("c11", "c12", "c15", "c16")) else ("j0", "j2")
        return mean_rows([from_branch(cell, s) for s in sub])
    if cell in LOCAL_NONE:
        return local("runs/m/" + LOCAL_NONE[cell])
    return from_branch(cell, "none_j0")


def comp_rows(prof):
    if prof == "final":
        return {a: mean_rows([local(f"runs/m/r16sel_comps_j{m}/{a}.s*") for m in (0, 2)]) for a in COMPS}
    return {a: local(p) for a, p in NONE_COMP.items()}


def write(name, ml, comps):
    d = G / "results_standin" / name
    d.mkdir(parents=True, exist_ok=True)
    for a, rows in [("ml", ml)] + list(comps.items()):
        assert len(rows) == 1200, (name, a, len(rows))
        with gzip.open(d / f"{a}.jsonl.gz", "wt") as g:
            for i in sorted(rows):
                r = dict(rows[i])
                r["slow"] = r["stratum"] == "slow"
                g.write(json.dumps(r) + "\n")


def pooled(ml, ref, key):
    ids = sorted(ml)
    s = np.array([ml[i]["stratum"] == "slow" for i in ids])
    x = np.array([ml[i]["m"][key] - ref[i]["m"][key] for i in ids], float)
    return float(0.5 * x[s].mean() + 0.5 * x[~s].mean())


def main():
    B = sys.argv[sys.argv.index("--b") + 1] if "--b" in sys.argv else "10000"
    res, procs = {}, []
    base = {}
    for prof in ("final", "none"):
        comps = comp_rows(prof)
        for cell in CELLS:
            ml = ml_rows(cell, prof)
            if cell == "c01_R15_n3cb3":
                base[prof] = ml
            name = f"r16_{prof}_{cell}"
            write(name, ml, comps)
            res[name] = {"cell": cell, "profile": prof, "ml": ml}
    for name, r in res.items():
        r["dvmaf_vs_c01"] = pooled(r["ml"], base[r["profile"]], "vmaf_mean")
        r["dyin_vs_c01"] = pooled(r["ml"], base[r["profile"]], "yin_qoe")
        r["dreb_vs_c01"] = pooled(r["ml"], base[r["profile"]], "rebuffer_ratio")
        del r["ml"]
    names = list(res)
    for k in range(0, len(names), 4):                       # 4 scorers at a time
        ps = [subprocess.Popen([sys.executable, "-I", str(G / "score_gate14.py"), "--cand", n, "--standin", "--b", B, "--title",
                                f"R16 SEL descriptive ({n})"], cwd=G, stdout=open(G / "results_standin" / f"{n}.log", "w"), stderr=subprocess.STDOUT)
              for n in names[k:k + 4]]
        for p in ps:
            assert p.wait() == 0, "score_gate14 failed"
    L = [f"# R16 SEL re-rank — DESCRIPTIVE ONLY (sim untrusted for stall ranking; DECISIONS ff363cb6). SEL 1200 imod K76, B {B}", "",
         "Under 'final', ML margins on the RobustMPC/Fugu rebuffer tests and the Yin tests are likely OVERSTATED (the final profile over-stalls the "
         "comparators on normal windows, R16-V). Thr-rebuffer z is shown but is not a ranking criterion here.", ""]
    for prof in ("final", "none"):
        rows = [r for r in res.values() if r["profile"] == prof]
        order = None
        L += [f"## profile: {prof}", ""]
        for r in rows:
            g = json.loads((G / "results_standin" / f"r16_{prof}_{r['cell']}" / "gate.json").read_text())
            r["z"], r["sec"] = g["primary_z"], g["analysis"]["gate"]["secondary_ok"]
            prim = {f"{t['comparator']}:{t['metric']}": t for t in g["analysis"]["primary"]}
            r["rejected"] = {k: bool(t["reject"]) for k, t in prim.items()}
            r["other9_all_rejected"] = all(v for k, v in r["rejected"].items() if k != "dashjs_throughput:rebuffer_ratio")
            order = order or list(r["z"])
        L += ["| cell | dVMAF vs R15 | dYin vs R15 | dRebuf vs R15 | other 9 all Holm-rejected | secondary_ok | " + " | ".join(order) + " |",
              "|---|---|---|---|---|---|" + "---|" * len(order)]
        for r in rows:
            L.append(f"| {r['cell']} | {r['dvmaf_vs_c01']:+.3f} | {r['dyin_vs_c01']:+.4f} | {r['dreb_vs_c01']:+.5f} | {r['other9_all_rejected']} | {r['sec']} | "
                     + " | ".join(f"{r['z'][k]:.2f}" for k in order) + " |")
        L.append("")
    kill = {}
    for c in ("c09_R15_bm0.3", "c10_R15_bm0.6"):
        r = res[f"r16_final_{c}"]
        kill[c] = {"vmaf_part": r["dvmaf_vs_c01"] < -0.1, "other9_part": not r["other9_all_rejected"], "killed": r["dvmaf_vs_c01"] < -0.1 or not r["other9_all_rejected"]}
    L += ["## Registered C1 kill check (prereg 11:18:34Z, evaluator = final, members 0+2)", ""] + [f"- {c}: {v}" for c, v in kill.items()]
    (HERE / "SEL_REPORT16.md").write_text("\n".join(L) + "\n")
    (HERE / "SEL_REPORT16.json").write_text(json.dumps({"results": res, "c1_kill": kill, "B": B}, indent=1) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
