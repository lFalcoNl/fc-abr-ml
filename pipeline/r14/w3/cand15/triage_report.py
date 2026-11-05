"""Audit-1 triage report (owner 02:00Z: the 6 tests vs Fugu and BOLA lead; all 12 kept).  For ML cells with 1-seed rows in runs/sel_v2 (any shard layout):
rescore (main metrics, then the V4 rule), build runs/<out> (comparators + fixed-port BOLA + cells + base), score raw + sym (score_screen), and print per cell:
12-pass, the 6 Fugu/BOLA z (raw | sym), min6, VMAF vs Fugu, rebuffer vs BOLA, and the paired cell - base difference (recording-clustered bootstrap, B 4000):
pooled / slow VMAF, pooled / slow rebuffer, Yin.  Writes results/<out>/TRIAGE.md.
  python3 -I triage_report.py OUT BASE CELL[,CELL...]"""
import glob
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
out, base, cells = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
keys = [base] + cells
py = [sys.executable, "-I"]
pat = ",".join(keys)
for script in ("rescore_main.py", "rescore_v4.py"):
    if script == "rescore_main.py":
        subprocess.run(py + [str(HERE / "rescore_main_keys.py"), "runs/sel_v2", pat], check=True, cwd=HERE, stdout=subprocess.DEVNULL)
    else:
        subprocess.run(py + [str(HERE / script), "runs/sel_v2", "0/1", pat], check=True, cwd=HERE, stdout=subprocess.DEVNULL)
subprocess.run(py + [str(HERE / "make_rows_dir.py"), "sel", out, pat], check=True, cwd=HERE, stdout=subprocess.DEVNULL)
subprocess.run(py + [str(HERE / "score_screen.py"), "--list", "sel", "--rows", out, "--calibrated", "rawsym", "--only", pat], check=True, cwd=HERE,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
res = {m: json.loads((HERE / f"results/{out}/{f}").read_text())["variants"] for m, f in (("raw", "SCREEN.json"), ("sym", "SCREEN_sym.json"))}
SIX = [(c, m) for c in ("dashjs_bola", "fugu") for m in ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")]


def rows(k):
    d = {}
    for f in glob.glob(str(HERE / f"runs/{out}/{k}.jsonl")) + glob.glob(str(HERE / f"runs/{out}/{k}.s*.jsonl")):
        for l in open(f):
            r = json.loads(l)
            d[r["i"]] = r
    return d


B = rows(base)
rng = np.random.default_rng(15)


def paired(C, ids, fld):
    rec = {}
    for i in ids:
        rec.setdefault(B[i]["name"].split("#")[0], []).append(C[i]["m"][fld] - B[i]["m"][fld])
    g = list(rec.values())
    s, c = np.array([sum(x) for x in g]), np.array([len(x) for x in g])
    ix = rng.integers(0, len(g), (4000, len(g)))
    bs = s[ix].sum(1) / c[ix].sum(1)
    return f"{s.sum() / c.sum():+.3f} [{np.percentile(bs, 2.5):+.3f},{np.percentile(bs, 97.5):+.3f}]" if fld != "rebuffer_ratio" else \
        f"{s.sum() / c.sum():+.4f} [{np.percentile(bs, 2.5):+.4f},{np.percentile(bs, 97.5):+.4f}]"


L = ["| cell | 12 pass raw/sym | 6 z raw (BOLA Yin,reb,VMAF; Fugu Yin,reb,VMAF) | 6 z sym | min6 raw/sym | VMAF vs Fugu | reb vs BOLA raw/sym | "
     "d VMAF pooled | d VMAF slow | d reb pooled | d Yin pooled |", "|" + "---|" * 11]
for k in keys:
    zz = {}
    for m in ("raw", "sym"):
        v = res[m][k]
        z = dict(zip([(t["comparator"], t["metric"]) for t in v["primary"]], v["z"] if isinstance(v["z"], list) else v["z"].values()))
        zz[m] = ([z[x] for x in SIX], v["primary_passed"], {(t["comparator"], t["metric"]): t for t in v["primary"]})
    vf = zz["raw"][2][("fugu", "vmaf_mean")]
    rb = [zz[m][2][("dashjs_bola", "rebuffer_ratio")]["advantage"] for m in ("raw", "sym")]
    C = rows(k)
    ids = sorted(B)
    slow = [i for i in ids if B[i]["stratum"] == "slow"]
    d = ["", "", "", ""] if k == base else [paired(C, ids, "vmaf_mean"), paired(C, slow, "vmaf_mean"), paired(C, ids, "rebuffer_ratio"), paired(C, ids, "yin_qoe_bitrate")]
    L.append(f"| {k.replace(base, 'BASE') if k != base else 'BASE ' + base} | {zz['raw'][1]}/{zz['sym'][1]} | {', '.join(f'{x:.2f}' for x in zz['raw'][0])} | "
             f"{', '.join(f'{x:.2f}' for x in zz['sym'][0])} | {min(zz['raw'][0]):.2f}/{min(zz['sym'][0]):.2f} | {vf['advantage']:+.3f} [{vf['ci95'][0]:+.3f},{vf['ci95'][1]:+.3f}] | "
             f"{rb[0]:+.4f}/{rb[1]:+.4f} | " + " | ".join(d) + " |")
(HERE / f"results/{out}/TRIAGE.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
