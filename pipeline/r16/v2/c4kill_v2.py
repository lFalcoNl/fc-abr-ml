"""R16-V2 T1: independent C4 kill check (LEDGER_C4 line 1; DECISIONS A5, 18:00Z strict rule). Own member averaging (recursive), own pooled dVMAF,
registered scorer score_gate14.py + analysis14 (sha 19fbb188, checked by the scorer against HASHES14.json at origin/main) for Holm and secondary_ok."""
import gzip, json, math, subprocess, sys
from pathlib import Path
import numpy as np
D = Path(__file__).resolve().parent.parent / "data"
WT = Path(sys.argv[1]); G = WT / "pipeline/r14/w3/gate14"; B = sys.argv[2] if len(sys.argv) > 2 else "10000"
def load(tag, arm=None):
    rows = {}
    for l in open(D / f"{tag}.jsonl"):
        x = json.loads(l)
        if arm is None or x["arm"] == arm:
            r = x["row"]; assert r["i"] not in rows, (tag, r["i"]); rows[r["i"]] = r
    assert len(rows) == 1200, (tag, arm, len(rows)); return rows
def rmean(vals, path=""):
    """recursive member mean: numbers averaged; dicts recurse over the UNION of keys (missing key in any member -> error); equal non-numbers kept."""
    v0 = vals[0]
    if all(isinstance(v, bool) for v in vals) or all(isinstance(v, str) for v in vals) or all(v is None for v in vals):
        assert all(v == v0 for v in vals), ("differing non-numeric", path, vals); return v0
    if all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in vals): return float(sum(vals)) / len(vals)
    if all(isinstance(v, dict) for v in vals):
        keys = set().union(*vals); assert all(set(v) == keys for v in vals), ("key sets differ", path)
        return {k: rmean([v[k] for v in vals], path + "/" + k) for k in sorted(keys)}
    raise AssertionError(("mixed types", path, [type(v).__name__ for v in vals]))
def avg(sets):
    out = {}
    assert all(set(s) == set(sets[0]) for s in sets)
    for i in sets[0]:
        rs = [s[i] for s in sets]; assert all(r["name"] == rs[0]["name"] and r["stratum"] == rs[0]["stratum"] for r in rs)
        out[i] = {"i": i, "name": rs[0]["name"], "stratum": rs[0]["stratum"], "m": rmean([r["m"] for r in rs], "m")}
    return out
COMPS = ("dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu")
def first(tag_prefix):
    return sorted(p.stem for p in D.glob(tag_prefix + "@*.jsonl"))[0]
ML = {("final", "c01"): [first("c01_R15_n3cb3_j0"), first("c01_R15_n3cb3_j2")], ("none", "c01"): ["c01_none@w3"]}
for c, nm in (("c15", "c15_rfB4_m0.2"), ("c16", "c16_rfB4_m0")):
    ML[("final", c)] = [first(f"{nm}_final_j0"), first(f"{nm}_final_j2")]; ML[("none", c)] = [first(f"{nm}_none_j0")]
CMP = {"final": {a: avg([load("comps_j0@w3", a), load("comps_j2@w3", a)]) for a in COMPS},
       "none": {a: (load("nonecomp_x1ck76@w3", a) if a == "released_fugu" else load("nonecomp_v2k76imod@w3", a)) for a in COMPS}}
def mlrows(prof, c):
    sets = []
    for t in ML[(prof, c)]:
        rs = load(t); arms = {json.loads(l)["arm"] for l in open(D / f"{t}.jsonl")}; assert len(arms) == 1, arms; sets.append(rs)
    return avg(sets) if len(sets) > 1 else {i: {"i": i, "name": r["name"], "stratum": r["stratum"], "m": r["m"]} for i, r in sets[0].items()}
def pooled(a, b, key):
    ids = sorted(a); s = np.array([a[i]["stratum"] == "slow" for i in ids]); x = np.array([a[i]["m"][key] - b[i]["m"][key] for i in ids])
    assert all(a[i]["stratum"] == b[i]["stratum"] and a[i]["name"] == b[i]["name"] for i in ids)
    return float(0.5 * x[s].mean() + 0.5 * x[~s].mean()), int(s.sum()), int((~s).sum()), x, s
def boot_ci(x, s, n=2000, seed=14):
    rng = np.random.default_rng(seed); xs, xn = x[s], x[~s]; bs = []
    for _ in range(n): bs.append(0.5 * xs[rng.integers(0, len(xs), len(xs))].mean() + 0.5 * xn[rng.integers(0, len(xn), len(xn))].mean())
    return [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
res = {}
for prof in ("final", "none"):
    base = mlrows(prof, "c01")
    for c in ("c15", "c16"):
        ml = mlrows(prof, c); name = f"v2_{prof}_{c}"; d = G / "results_standin" / name; d.mkdir(parents=True, exist_ok=True)
        for a, rows in [("ml", ml)] + list(CMP[prof].items()):
            assert set(rows) == set(ml)
            with gzip.open(d / f"{a}.jsonl.gz", "wt") as g:
                for i in sorted(rows): r = dict(rows[i]); r["slow"] = r["stratum"] == "slow"; g.write(json.dumps(r) + "\n")
        dv, ns, nn, x, s = pooled(ml, base, "vmaf_mean")
        res[name] = {"cell": c, "profile": prof, "dvmaf_vs_c01": dv, "dvmaf_ci95_window_boot2000": boot_ci(x, s), "n_slow": ns, "n_normal": nn,
                     "dvmaf_slow": float(x[s].mean()), "dvmaf_normal": float(x[~s].mean()), "dreb_vs_c01": pooled(ml, base, "rebuffer_ratio")[0]}
ps = {n: subprocess.Popen([sys.executable, "-I", str(G / "score_gate14.py"), "--cand", n, "--standin", "--b", B, "--analysis-commit", "origin/main", "--title", f"R16-V2 C4 check {n}"],
                         cwd=G, stdout=open(G / "results_standin" / f"{n}.log", "w"), stderr=subprocess.STDOUT) for n in res}
for n, p in ps.items(): assert p.wait() == 0, (n, (G / "results_standin" / f"{n}.log").read_text()[-1500:])
for n, r in res.items():
    g = json.loads((G / "results_standin" / n / "gate.json").read_text())
    prim = {f"{t['comparator']}:{t['metric']}": t for t in g["analysis"]["primary"]}; assert len(prim) == 10, len(prim)
    r["analysis14_sha256"] = g["analysis14_sha256"]; r["B"] = g["B"]; r["seed"] = g["seed"]
    r["other9_all_rejected"] = all(bool(t["reject"]) for k, t in prim.items() if k != "dashjs_throughput:rebuffer_ratio")
    r["not_rejected"] = [k for k, t in prim.items() if not t["reject"]]
    r["secondary_ok"] = bool(g["analysis"]["gate"]["secondary_ok"]); r["z"] = {k: round(t["z"], 2) for k, t in prim.items()}; r["min_z_other9"] = min(t["z"] for k, t in prim.items() if k != "dashjs_throughput:rebuffer_ratio")
for c in ("c15", "c16"):
    r = res[f"v2_final_{c}"]; ii = r["dvmaf_vs_c01"] < -0.1; iii = not (r["other9_all_rejected"] and r["secondary_ok"])
    r["verdict"] = {"i": "moot", "ii_strict_dvmaf_lt_-0.1": ii, "iii": iii, "killed": ii or iii, "within_0.005_of_-0.1": abs(r["dvmaf_vs_c01"] + 0.1) < 0.005}
json.dump(res, open(D.parent / "c4kill_v2.json", "w"), indent=1)
for n, r in res.items(): print(n, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items() if k not in ("z",)}); print("   z", r["z"])
