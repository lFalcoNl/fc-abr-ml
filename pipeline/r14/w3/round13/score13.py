"""W3 round 13: score variants with analysis14 itself (main dc034dff; default_tests, Holm over 12, B=10000, seed 14050)
on the pooled 300 windows (ML unit i%5 is built into the played rows). python3 -I score13.py V1,V2,..."""
import sys, json, gzip, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent; W3 = HERE.parent
spec = importlib.util.spec_from_file_location("analysis14", HERE / "analysis14.py"); A = importlib.util.module_from_spec(spec)
sys.modules["analysis14"] = A; spec.loader.exec_module(A)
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
