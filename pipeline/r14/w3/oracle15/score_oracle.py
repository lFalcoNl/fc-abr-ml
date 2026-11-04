"""Frontier tables + LEDGER gate for oracles A and B vs the comparators / reference cells on the same SEL windows.
  python3 -I score_oracle.py [--partial]   -> ORACLE.json, ORACLE.md
All numbers are means of the score14 metrics of the rows (sim15, qc 0.36, dash.js 4.7.4 port for dashjs_*) on the stated windows; comparators are shown raw and
browser-calibrated (score_screen.calibrate_row with browser_ratios(): slow rebuffer / stall x ratio, Yin re-charged; normal unchanged).  Pooled = 0.5 slow + 0.5 normal.
Gate (LEDGER 0ae41b14): feasible iff some cell has  slow VMAF >= Fugu(sim15) + 0.5  AND  slow rebuffer <= BOLA(calibrated) - 0.002  AND  normal VMAF >= best comparator
normal VMAF  AND  pooled Yin(bitrate) > every comparator (calibrated).  Comparator levels are taken on the same windows as the cell."""
import glob
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "cand15"), str(W3 / "gate14")]
import score_screen as SS  # noqa: E402

COMPS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
REFS = ["f1_c1_Fnone_sw0.75", "f1_c1_Fnone_sw0.75_fs0.5", "c0.4_gnone_q0", "c0.5_gnone_q0_vu1_nr04_ct"]
SCALE = {"vmaf_slow": 0.5, "rebuf_slow": 0.002, "vmaf_normal": 0.5, "yin": 50.0}      # for ranking shortfalls only


def load(pattern):
    by = defaultdict(dict)
    for f in sorted(glob.glob(pattern)):
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                by[r["key"]][r["i"]] = r
    return by


def stats(rows):
    out = {}
    for g in ("slow", "normal"):
        sub = [r for r in rows if r["stratum"] == g]
        out[g] = {"n": len(sub), **{k: float(np.mean([r["m"][k] for r in sub])) if sub else None
                                    for k in ("vmaf_mean", "rebuffer_ratio", "yin_qoe_bitrate", "yin_qoe_vmaf", "stall_count", "delivered_bitrate_kbps", "switch_count")}}
    out["pooled_yin_bitrate"] = 0.5 * (out["slow"]["yin_qoe_bitrate"] + out["normal"]["yin_qoe_bitrate"])
    out["pooled_yin_vmaf"] = 0.5 * (out["slow"]["yin_qoe_vmaf"] + out["normal"]["yin_qoe_vmaf"])
    out["pooled_vmaf"] = 0.5 * (out["slow"]["vmaf_mean"] + out["normal"]["vmaf_mean"])
    out["pooled_rebuffer"] = 0.5 * (out["slow"]["rebuffer_ratio"] + out["normal"]["rebuffer_ratio"])
    return out


def gate(cell, comp_raw, comp_cal):
    fugu, bola = comp_raw["released_fugu"], comp_cal["dashjs_bola"]
    best_norm = max(v["normal"]["vmaf_mean"] for v in comp_cal.values())
    best_norm_arm = max(comp_cal, key=lambda c: comp_cal[c]["normal"]["vmaf_mean"])
    yin_max = max(v["pooled_yin_bitrate"] for v in comp_cal.values())
    yin_arm = max(comp_cal, key=lambda c: comp_cal[c]["pooled_yin_bitrate"])
    d = {"vmaf_slow": cell["slow"]["vmaf_mean"] - (fugu["slow"]["vmaf_mean"] + 0.5),
         "rebuf_slow": (bola["slow"]["rebuffer_ratio"] - 0.002) - cell["slow"]["rebuffer_ratio"],
         "vmaf_normal": cell["normal"]["vmaf_mean"] - best_norm,
         "yin": cell["pooled_yin_bitrate"] - yin_max}
    ok = {k: bool(v >= 0) if k != "yin" else bool(v > 0) for k, v in d.items()}
    short = sum(max(0.0, -d[k]) / SCALE[k] for k in d)
    return {"distance": d, "pass": ok, "n_fail": sum(not v for v in ok.values()), "feasible": all(ok.values()), "shortfall_scaled": short,
            "targets": {"fugu_slow_vmaf_plus_0.5": fugu["slow"]["vmaf_mean"] + 0.5, "bola_cal_slow_rebuffer_minus_0.002": bola["slow"]["rebuffer_ratio"] - 0.002,
                        "best_comparator_normal_vmaf": best_norm, "best_normal_arm": best_norm_arm, "max_comparator_pooled_yin_cal": yin_max, "yin_arm": yin_arm}}


def section(name, cells, base_rows, ids):
    rat = SS.browser_ratios()
    comp_raw = {c: stats([base_rows[c][i] for i in sorted(ids)]) for c in COMPS}
    comp_cal = {c: stats([SS.calibrate_row(base_rows[c][i], rat[c]) for i in sorted(ids)]) for c in COMPS}
    res = {"name": name, "n_windows": len(ids), "comparators_raw": comp_raw, "comparators_cal": comp_cal, "cells": {}, "refs": {}}
    for k, rows in cells.items():
        have = [i for i in sorted(ids) if i in rows]
        if len(have) != len(ids):
            res["cells"][k] = {"incomplete": len(have)}
            continue
        s = stats([rows[i] for i in have])
        s["gate"] = gate(s, comp_raw, comp_cal)
        res["cells"][k] = s
    for k in REFS:
        if k in base_rows and all(i in base_rows[k] for i in ids):
            s = stats([base_rows[k][i] for i in sorted(ids)])
            s["gate"] = gate(s, comp_raw, comp_cal)
            res["refs"][k] = s
    done = {k: v for k, v in res["cells"].items() if "gate" in v}
    res["any_feasible"] = any(v["gate"]["feasible"] for v in done.values())
    if done:
        res["closest"] = min(done, key=lambda k: (done[k]["gate"]["n_fail"], done[k]["gate"]["shortfall_scaled"]))
    return res


def table(res):
    cp, cc = res["comparators_raw"], res["comparators_cal"]
    L = [f"### {res['name']} ({res['n_windows']} windows: {cp['released_fugu']['slow']['n']} slow + {cp['released_fugu']['normal']['n']} normal)", "",
         "| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |", "|---|---|---|---|---|---|---|---|"]

    def row(label, s, g=None):
        gs = "" if g is None else " / ".join(f"{g['distance'][k]:+.3f}{'' if g['pass'][k] else ' X'}" if k != "yin" else f"{g['distance'][k]:+.1f}{'' if g['pass'][k] else ' X'}"
                                             for k in ("vmaf_slow", "rebuf_slow", "vmaf_normal", "yin"))
        L.append(f"| {label} | {s['slow']['vmaf_mean']:.2f} | {s['slow']['rebuffer_ratio']:.4f} | {s['normal']['vmaf_mean']:.2f} | {s['normal']['rebuffer_ratio']:.5f} | "
                 f"{s['pooled_yin_bitrate']:.1f} | {s['pooled_yin_vmaf']:.2f} | {gs} |")
    for c in COMPS:
        row(f"{c} (raw)", cp[c])
        if cc[c]["slow"]["rebuffer_ratio"] != cp[c]["slow"]["rebuffer_ratio"]:
            row(f"{c} (browser-cal)", cc[c])
    for k, s in res["refs"].items():
        row(f"ref {k}", s, s["gate"])
    for k, s in res["cells"].items():
        if "gate" in s:
            row(k + (" **closest**" if k == res.get("closest") else ""), s, s["gate"])
        else:
            L.append(f"| {k} | incomplete ({s['incomplete']}/{res['n_windows']}) |||||||")
    t = next((s["gate"]["targets"] for s in res["cells"].values() if "gate" in s), None)
    if t:
        L += ["", f"Gate targets on these windows: slow VMAF >= {t['fugu_slow_vmaf_plus_0.5']:.2f} (Fugu + 0.5); slow rebuffer <= {t['bola_cal_slow_rebuffer_minus_0.002']:.4f} (BOLA browser-cal - 0.002); "
              f"normal VMAF >= {t['best_comparator_normal_vmaf']:.2f} ({t['best_normal_arm']}); pooled Yin > {t['max_comparator_pooled_yin_cal']:.1f} ({t['yin_arm']}, calibrated)."]
    return "\n".join(L)


def main():
    comp = load(str(W3 / "cand15/runs/sel/*.jsonl"))
    wins = json.loads((W3 / "cand15/lists/sel.json").read_text())["windows"]
    allids = {w["i"] for w in wins}
    sub = json.loads((HERE / "lists/subB.json").read_text())
    subids = set(sub["slow"]) | set(sub["normal"])
    for c in COMPS + REFS:
        miss = allids - set(comp[c])
        assert not miss, (c, len(miss))
    orows = load(str(HERE / "runs/*.jsonl"))
    A = {k: v for k, v in orows.items() if k.startswith("oA_")}
    B = {k: v for k, v in orows.items() if k.startswith("oB_")}
    out = {"A_all_1200": section("Oracle A (forecast oracle), all SEL windows", dict(sorted(A.items(), key=lambda kv: (kv[0].split("_vu")[1], int(kv[0].split("_sw")[1].split("_")[0])))), comp, allids),
           "gate_rule": "LEDGER 0ae41b14", "subB": sub["rule"]}
    cfgs = sorted({k.split("_")[1] for k in B}, key=lambda c: ["H6b1", "H6b4", "H10b4"].index(c))
    for cfg in cfgs:
        cells = {k: v for k, v in B.items() if k.split("_")[1] == cfg}
        out[f"B_{cfg}_subset300"] = section(f"Oracle B ({cfg}), subset 150 slow + 150 normal (seed 15100)", dict(sorted(cells.items(), key=lambda kv: int(kv[0].split("_lam")[1]))), comp, subids)
    out["A_on_subset300"] = section("Oracle A on the B subset (for comparison)", dict(sorted(A.items())), comp, subids)
    (HERE / "ORACLE.json").write_text(json.dumps(out, indent=1))
    md = [table(v) for k, v in out.items() if isinstance(v, dict) and "cells" in v]
    (HERE / "ORACLE_tables.md").write_text("\n\n".join(md) + "\n")
    for k, v in out.items():
        if isinstance(v, dict) and "cells" in v:
            print(k, "feasible:", v.get("any_feasible"), "closest:", v.get("closest"))
    print("\n\n".join(md))


main()
