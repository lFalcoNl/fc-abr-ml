"""W3 round 13: score variants with analysis14 itself (main dc034dff; default_tests, Holm over 12, B=10000, seed 14050)
on the pooled 300 windows (ML unit i%5 is built into the played rows). python3 -I score13.py V1,V2,..."""
import sys, json, gzip, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent; W3 = HERE.parent
import hashlib, subprocess, types                  # PIPELINE_SPEED A11: no local copy; the exact R13 version from git (dc034dff), sha-checked
_src = subprocess.run(["git", "-C", str(HERE), "show", "dc034dff:pipeline/r14/w4/analysis14.py"], check=True, capture_output=True).stdout
assert hashlib.sha256(_src).hexdigest() == "ac375fb6be7619e67f2e2532f62846206781dbff0b2ea09458a06b74d6703382", "analysis14 @ dc034dff sha mismatch"
A = types.ModuleType("analysis14"); A.__file__ = "analysis14@dc034dff"
sys.modules["analysis14"] = A; exec(compile(_src, A.__file__, "exec"), A.__dict__)
DIRS = ("round13", "round12", "round10", "round9", "round8")
MAP = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "robustmpc": "released_robustmpc", "fugu": "released_fugu"}
def load(a):
    for d in DIRS:
        p = W3 / d / "runs" / f"{a}.jsonl.gz"
        if p.exists(): return {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(p, "rt"))}
    raise FileNotFoundError(a)
comp = {c: load(f) for c, f in MAP.items()}
out = {}
for v in sys.argv[1].split(","):
    ml = load("ml_" + v); keys = sorted(ml)
    rows = []
    for n, k in enumerate(keys):
        arms = {"ml": ml[k]["m"], **{c: comp[c][k]["m"] for c in MAP}}
        rows.append({"i": n, "name": ml[k]["name"], "arms": arms})
    res = A.analyse(rows, seed=A.SEED, b=A.B, secondary=False)
    out[v] = {"decision": res["decision"], "passed": res["passed"], "n": res["n_windows"], "primary": [
        {k: t[k] for k in ("comparator", "metric", "type", "advantage", "lower95_one_sided", "p", "p_holm", "reject")} for t in res["primary"]]}
    print(v, res["decision"], res["passed"], "/12", "n", res["n_windows"], flush=True)
    for t in out[v]["primary"]:
        print("  ", t["comparator"], t["metric"], t["type"], f"adv {t['advantage']:.4g} p {t['p']:.4f} holm {t['p_holm']:.4f}", "REJECT" if t["reject"] else "FAIL", flush=True)
(HERE / "results" / f"R13_primary_{sys.argv[2] if len(sys.argv)>2 else 'x'}.json").write_text(json.dumps(out, indent=1))
