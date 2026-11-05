"""Audit-1 5-seed report: cells of runs/sel_v2msavg (merge_seeds --bola-fix), scored raw + sym (results/sel_v2msavg/SCREEN*.json): 12-pass, the 6 Fugu/BOLA z,
min6, VMAF vs Fugu, rebuffer vs BOLA, and the paired cell - base difference (recording-clustered bootstrap B 4000): VMAF pooled / slow, rebuffer pooled / slow,
Yin pooled.  Writes results/sel_v2msavg/MS_<tag>.md.   python3 -I ms_report.py TAG BASE CELL[,CELL...]"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
tag, base, cells = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
D = sys.argv[4] if len(sys.argv) > 4 else "sel_v2msavg"          # rows/results dir (re-check on fresh seeds: sel_v2ms59avg)
res = {m: json.loads((HERE / f"results/{D}/{f}").read_text())["variants"] for m, f in (("raw", "SCREEN.json"), ("sym", "SCREEN_sym.json"))}
SIX = [(c, m) for c in ("dashjs_bola", "fugu") for m in ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")]
rows = lambda k: {json.loads(l)["i"]: json.loads(l) for l in open(HERE / f"runs/{D}/{k}.jsonl")}  # noqa: E731
B = rows(base)
rng = np.random.default_rng(15)


def paired(C, ids, f, nd):
    rec = {}
    for i in ids:
        rec.setdefault(B[i]["name"].split("#")[0], []).append(C[i]["m"][f] - B[i]["m"][f])
    g = list(rec.values())
    s, c = np.array([sum(x) for x in g]), np.array([len(x) for x in g])
    bs = s[rng.integers(0, len(g), (4000, len(g)))].sum(1) / c[rng.integers(0, len(g), (1, len(g)))].sum() if False else None
    ix = rng.integers(0, len(g), (4000, len(g)))
    bs = s[ix].sum(1) / c[ix].sum(1)
    fmt = "{:+.%df}" % nd
    return f"{fmt.format(s.sum() / c.sum())} [{fmt.format(np.percentile(bs, 2.5))},{fmt.format(np.percentile(bs, 97.5))}]"


L = ["| cell | 12 pass raw/sym | 6 z raw (BOLA Yin,reb,VMAF; Fugu Yin,reb,VMAF) | 6 z sym | min6 raw/sym | VMAF vs Fugu | reb vs BOLA raw/sym | d VMAF pooled | d VMAF slow | d reb pooled | d reb slow | d Yin pooled |",
     "|" + "---|" * 12]
for k in [base] + cells:
    zz = {}
    for m in ("raw", "sym"):
        v = res[m][k]
        z = dict(zip([(t["comparator"], t["metric"]) for t in v["primary"]], v["z"] if isinstance(v["z"], list) else v["z"].values()))
        zz[m] = ([z[x] for x in SIX], v["primary_passed"], {(t["comparator"], t["metric"]): t for t in v["primary"]})
    vf = zz["raw"][2][("fugu", "vmaf_mean")]
    rb = [zz[m][2][("dashjs_bola", "rebuffer_ratio")]["advantage"] for m in ("raw", "sym")]
    if k == base:
        d = [""] * 5
    else:
        C = rows(k)
        ids = sorted(B)
        slow = [i for i in ids if B[i]["stratum"] == "slow"]
        d = [paired(C, ids, "vmaf_mean", 3), paired(C, slow, "vmaf_mean", 3), paired(C, ids, "rebuffer_ratio", 4), paired(C, slow, "rebuffer_ratio", 4),
             paired(C, ids, "yin_qoe_bitrate", 1)]
    L.append(f"| {'BASE ' + k if k == base else k.replace(base, 'BASE')} | {zz['raw'][1]}/{zz['sym'][1]} | {', '.join(f'{x:.2f}' for x in zz['raw'][0])} | "
             f"{', '.join(f'{x:.2f}' for x in zz['sym'][0])} | {min(zz['raw'][0]):.2f}/{min(zz['sym'][0]):.2f} | {vf['advantage']:+.3f} [{vf['ci95'][0]:+.3f},{vf['ci95'][1]:+.3f}] | "
             f"{rb[0]:+.4f}/{rb[1]:+.4f} | " + " | ".join(d) + " |")
(HERE / f"results/{D}/MS_{tag}.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
