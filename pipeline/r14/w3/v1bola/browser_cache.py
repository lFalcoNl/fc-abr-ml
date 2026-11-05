"""Reduce the burned browser logs (dashjs arms) to per-window rungs/VMAF/kbps/stalls; writes results/browser.json.   python3 -I browser_cache.py WINDOWS.json W1RO"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import v1lib as V

L = json.load(open(sys.argv[1]))
w1 = sys.argv[2]
byrun = {}
for x in L:
    byrun.setdefault(x["run"], {})[x["i"]] = x
out = {}
for run, m in sorted(byrun.items()):
    for w in V.browser_logs(w1, run, ""):
        x = m.get(w["i"])
        if x is None:
            continue
        key = f"{x['set']}:{x['pos']}"
        out[key] = {}
        for arm in ("dashjs_bola", "dashjs_throughput"):
            if arm in w["logs"]:
                try:
                    out[key][arm] = V.browser_reduce(w["logs"][arm])
                except Exception as e:
                    print("fail", key, arm, type(e).__name__, e, file=sys.stderr)
Path(__file__).resolve().parent.joinpath("results").mkdir(exist_ok=True)
(Path(__file__).resolve().parent / "results" / "browser.json").write_text(json.dumps(out))
print(len(out), "windows;", sum(len(v) for v in out.values()), "arm sessions")
