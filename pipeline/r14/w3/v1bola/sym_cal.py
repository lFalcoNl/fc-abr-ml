"""Audit-1 V2: symmetric browser/sim calibration ratios (slow stratum; normal = 1, not estimable), one per arm, the ML included.
- dashjs_throughput, released_robustmpc, released_fugu, ml: sim15/results/VALIDATION.json (browser vs sim15_qc / dj14_sim15_qc on the 127 burned slow windows).
- dashjs_bola: the FIXED port (Opts bola_fix) vs browser on the same burned slow windows (v1bola/results/sim_fix.json, browser.json via analyze's reduction:
  the rebuffer ratios printed in validation_closed_loop.txt), with a window bootstrap CI.
- ml: the frozen sw15 ML's ratio (the only ML with browser rows; srch has no browser decider yet, audit V5) -- an assumption, reported as such.
  python3 -I sym_cal.py  -> results/SYM_CAL.json"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
d = json.loads((W3 / "sim15/results/VALIDATION.json").read_text())["groups"]["slow"]["arms"]
key = {"dashjs_throughput": "dj14_sim15_qc", "released_robustmpc": "sim15_qc", "released_fugu": "sim15_qc", "ml": "sim15_qc"}
out = {}
for a, k in key.items():
    b, s = d[a]["browser"]["rebuffer_ratio"], d[a][k]["value"]["rebuffer_ratio"]
    out[a] = {"slow": b / s, "browser": b, "sim": s, "sim_col": k, "n": d[a]["n"], "source": "sim15/results/VALIDATION.json"}
txt = (HERE / "results/validation_closed_loop.txt").read_text()
blk = txt[txt.index("dashjs_bola") if "dashjs_bola" in txt else 0:]
m = re.search(r"fix\s+VMAF [\d.]+ \(sim-browser [^)]*\)\s+kbps [^)]*\)\s+stall [^)]*\)\s+rebuf-ratio ([\d.]+)% \(([-+][\d.]+)pp", txt)
sim_fix = float(m.group(1)) / 100
browser = sim_fix - float(m.group(2)) / 100
out["dashjs_bola"] = {"slow": browser / sim_fix, "browser": browser, "sim": sim_fix, "sim_col": "dashjs14 + Opts(bola_fix=True)", "n": 127,
                      "source": "v1bola/results/validation_closed_loop.txt (first 'fix' row = BOLA slow)"}
out["ml"]["note"] = "frozen sw15 ML's ratio applied to every ML cell (srch has no browser rows yet: audit V5)"
(HERE / "results/SYM_CAL.json").write_text(json.dumps(out, indent=1))
for a, v in out.items():
    print(f"{a:20s} slow ratio {v['slow']:.3f}  (browser {v['browser']:.5f} / sim {v['sim']:.5f})")
