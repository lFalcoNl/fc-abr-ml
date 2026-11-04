"""Program F0 scoring on subB: per cell, slow/normal VMAF and rebuffer, advantage vs Fugu (VMAF) and vs BOLA (rebuffer, raw and browser-calibrated), 95% CIs by a
recording-clustered bootstrap (B 4000, seed 15) over the stratum's windows; plus the paired difference to the blend:0 frame control.
Comparators and the anchor are the sel_v2 rows (cand15/runs/sel_v2).   python3 -I score_f0.py  -> progF/results/F0.json, F0.md"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "cand15")]
import score_screen as SS  # noqa: E402

MAIN = "main@53b0c107"


def load(pat):
    d = {}
    for f in sorted(glob.glob(pat)):
        for l in open(f):
            r = json.loads(l)
            assert r.get("metrics") == MAIN, (f, r.get("metrics"))
            d.setdefault(r["key"], {})[r["i"]] = r
    return d


sub = json.loads((W3 / "oracle15/lists/subB.json").read_text())
SV = str(W3 / "cand15/runs/sel_v2")
anchor = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2"
rows = load(str(HERE / "runs/*.jsonl"))
for k in ("released_fugu", "dashjs_bola", anchor):
    rows.update(load(f"{SV}/{k}.s*.jsonl"))
rat = SS.browser_ratios()
bola_cal = {i: SS.calibrate_row(r, rat["dashjs_bola"]) for i, r in rows["dashjs_bola"].items()}
oracle = load(str(W3 / "oracle15/fixed/runs/*.jsonl"))
order = ["fc", "blend0", "blend0p25", "blend0p5", "blend0p75", "blend1", "shift2", "shift4", "shiftm2", "shiftm4", "depth0", "depth0p5", "smooth6", "level", "fc_ab_a1", "blend0p75_ab_a1", "blend1_ab_a1", "fc_srch_abm", "blend1_srch_abm"]
cells = [anchor] + ["f0_" + x for x in order if "f0_" + x in rows] + sorted(k for k in oracle if "f2" in k and ("lam40" in k or "lam80" in k))
rows.update({k: v for k, v in oracle.items() if k in cells})

rng = np.random.default_rng(15)
B = 4000


def boot(ids, d):
    """mean and clustered 95% CI of per-window values d (dict i -> value) over ids; cluster = recording (name before '#')."""
    rec = {}
    for i in ids:
        rec.setdefault(rows["released_fugu"][i]["name"].split("#")[0], []).append(d[i])
    g = [np.asarray(v) for v in rec.values()]
    sums, cnts = np.array([x.sum() for x in g]), np.array([len(x) for x in g])
    idx = rng.integers(0, len(g), (B, len(g)))
    bs = sums[idx].sum(1) / cnts[idx].sum(1)
    return float(sums.sum() / cnts.sum()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


out = {}
for c in cells:
    R = rows[c]
    e = {}
    for g in ("slow", "normal"):
        ids = [i for i in sub[g] if i in R]
        if len(ids) < len(sub[g]):
            e["incomplete"] = True
        e[g] = {
            "n": len(ids),
            "vmaf": float(np.mean([R[i]["m"]["vmaf_mean"] for i in ids])),
            "rebuf": float(np.mean([R[i]["m"]["rebuffer_ratio"] for i in ids])),
            "vmaf_vs_fugu": boot(ids, {i: R[i]["m"]["vmaf_mean"] - rows["released_fugu"][i]["m"]["vmaf_mean"] for i in ids}),
            "rebuf_adv_vs_bola_raw": boot(ids, {i: rows["dashjs_bola"][i]["m"]["rebuffer_ratio"] - R[i]["m"]["rebuffer_ratio"] for i in ids}),
            "rebuf_adv_vs_bola_cal": boot(ids, {i: bola_cal[i]["m"]["rebuffer_ratio"] - R[i]["m"]["rebuffer_ratio"] for i in ids}),
        }
        if c.startswith("f0_") and "f0_blend0" in rows and c != "f0_blend0":
            b0 = rows["f0_blend0"]
            e[g]["vmaf_vs_blend0"] = boot(ids, {i: R[i]["m"]["vmaf_mean"] - b0[i]["m"]["vmaf_mean"] for i in ids})
            e[g]["rebuf_vs_blend0"] = boot(ids, {i: R[i]["m"]["rebuffer_ratio"] - b0[i]["m"]["rebuffer_ratio"] for i in ids})
    out[c] = e
(HERE / "results").mkdir(exist_ok=True)
(HERE / "results/F0.json").write_text(json.dumps(out, indent=1))


def f(t, s="{:+.2f}"):
    return f"{s.format(t[0])} [{s.format(t[1])}, {s.format(t[2])}]"


L = ["| cell | slow VMAF | VMAF vs Fugu (slow) | vs blend0 (slow) | slow rebuf | rebuf adv vs BOLA raw | vs BOLA cal | normal VMAF vs Fugu | normal rebuf adv vs BOLA |",
     "|---|---|---|---|---|---|---|---|---|"]
for c, e in out.items():
    s, nm = e["slow"], e["normal"]
    L.append(f"| {c.replace('srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2', 'anchor (sel_v2 rows)')}{' (incomplete)' if e.get('incomplete') else ''} | {s['vmaf']:.2f} | {f(s['vmaf_vs_fugu'])} | "
             f"{f(s['vmaf_vs_blend0']) if 'vmaf_vs_blend0' in s else ''} | {s['rebuf']:.4f} | {f(s['rebuf_adv_vs_bola_raw'], '{:+.4f}')} | "
             f"{f(s['rebuf_adv_vs_bola_cal'], '{:+.4f}')} | {f(nm['vmaf_vs_fugu'])} | {f(nm['rebuf_adv_vs_bola_raw'], '{:+.4f}')} |")
(HERE / "results/F0_table.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
