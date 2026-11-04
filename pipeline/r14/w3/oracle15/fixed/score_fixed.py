"""Stage 3: frontier table + gate for oracle B under the fixed rules (LEDGER 50ef336b).  Reads rows (already scored by cand15/rescore_main.py) in runs/ and the
comparator rows cand15/runs/sel_v2 (start rung 2, on-screen time-weighted, main@53b0c107) restricted to the subB windows.   python3 -I score_fixed.py
Gate (literal, LEDGER 50ef336b): feasible iff slow VMAF >= Fugu(raw) + 0.5 AND slow rebuffer <= BOLA(browser-calibrated) - 0.002 AND normal VMAF >= best comparator normal VMAF
AND pooled Yin (bitrate, main metric) > every comparator's (calibrated).  Pooled = 0.5 slow + 0.5 normal."""
import glob
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
O = HERE.parent
W3 = O.parent
sys.path[:0] = [str(W3 / "cand15"), str(W3 / "gate14")]
import score_screen as SS  # noqa: E402

COMPS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
REF = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2"
FIELDS = ("vmaf_mean", "rebuffer_ratio", "yin_qoe_bitrate", "yin_qoe_vmaf", "stall_count", "delivered_bitrate_kbps", "switch_count", "p1203_o46")


def load(pattern):
    by = defaultdict(dict)
    for f in sorted(glob.glob(pattern)):
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                by[r["key"]][r["i"]] = r
    return by


def mode_row(r, mode):
    return r if mode == "onscreen_tw" else {**r, "m": {**r["m"], **r["alt"][mode]}}


def stats(rows):
    out = {}
    for g in ("slow", "normal"):
        sub = [r for r in rows if r["stratum"] == g]
        out[g] = {"n": len(sub), **{k: float(np.mean([r["m"][k] for r in sub])) for k in FIELDS}}
    for k in ("yin_qoe_bitrate", "yin_qoe_vmaf", "vmaf_mean", "rebuffer_ratio"):
        out["pooled_" + k] = 0.5 * (out["slow"][k] + out["normal"][k])
    return out


def gate(cell, raw, cal):
    fugu, bola = raw["released_fugu"], cal["dashjs_bola"]
    nb = max(cal, key=lambda c: cal[c]["normal"]["vmaf_mean"])
    ya = max(cal, key=lambda c: cal[c]["pooled_yin_qoe_bitrate"])
    d = {"vmaf_slow": cell["slow"]["vmaf_mean"] - (fugu["slow"]["vmaf_mean"] + 0.5),
         "rebuf_slow": (bola["slow"]["rebuffer_ratio"] - 0.002) - cell["slow"]["rebuffer_ratio"],
         "vmaf_normal": cell["normal"]["vmaf_mean"] - cal[nb]["normal"]["vmaf_mean"],
         "yin": cell["pooled_yin_qoe_bitrate"] - cal[ya]["pooled_yin_qoe_bitrate"]}
    ok = {k: bool(v >= 0) if k != "yin" else bool(v > 0) for k, v in d.items()}
    sc = {"vmaf_slow": 0.5, "rebuf_slow": 0.002, "vmaf_normal": 0.5, "yin": 50.0}
    return {"distance": d, "pass": ok, "n_fail": sum(not v for v in ok.values()), "feasible": all(ok.values()), "shortfall_scaled": sum(max(0.0, -d[k]) / sc[k] for k in d),
            "targets": {"fugu_slow_vmaf_plus_0.5": fugu["slow"]["vmaf_mean"] + 0.5, "bola_cal_slow_rebuffer_minus_0.002": bola["slow"]["rebuffer_ratio"] - 0.002,
                        "best_comparator_normal_vmaf": cal[nb]["normal"]["vmaf_mean"], "best_normal_arm": nb,
                        "max_comparator_pooled_yin_cal": cal[ya]["pooled_yin_qoe_bitrate"], "yin_arm": ya,
                        "mpc_slow_vmaf": raw["released_robustmpc"]["slow"]["vmaf_mean"], "mpc_pooled_vmaf": raw["released_robustmpc"]["pooled_vmaf_mean"],
                        "fugu_pooled_yin_raw": fugu["pooled_yin_qoe_bitrate"], "fugu_pooled_yin_cal": cal["released_fugu"]["pooled_yin_qoe_bitrate"]},
            "extra": {"vs_mpc_slow_vmaf": cell["slow"]["vmaf_mean"] - raw["released_robustmpc"]["slow"]["vmaf_mean"],
                      "vs_mpc_pooled_vmaf": cell["pooled_vmaf_mean"] - raw["released_robustmpc"]["pooled_vmaf_mean"],
                      "vs_fugu_yin_raw": cell["pooled_yin_qoe_bitrate"] - fugu["pooled_yin_qoe_bitrate"],
                      "vs_fugu_yin_cal": cell["pooled_yin_qoe_bitrate"] - cal["released_fugu"]["pooled_yin_qoe_bitrate"]}}


def main():
    comp = load(str(W3 / "cand15/runs/sel_v2/*.jsonl"))
    wins = {w["i"]: w for w in json.loads((W3 / "cand15/lists/sel.json").read_text())["windows"]}
    sub = json.loads((O / "lists/subB.json").read_text())
    ids = sorted(set(sub["slow"]) | set(sub["normal"]))
    for c in COMPS + [REF]:
        assert all(i in comp[c] for i in ids), c
        for i in ids:
            assert comp[c][i]["name"] == wins[i]["name"] and comp[c][i]["stratum"] == wins[i]["stratum"], (c, i)
            assert comp[c][i].get("metrics") == "main@53b0c107"
    assert [wins[i]["stratum"] for i in sub["slow"]] == ["slow"] * 150 and [wins[i]["stratum"] for i in sub["normal"]] == ["normal"] * 150
    rat = SS.browser_ratios()
    orows = load(str(HERE / "runs/*.jsonl"))
    out = {"ratios": rat, "windows": len(ids), "cells": {}, "modes": {}}
    for mode in ("onscreen_tw", "strict_in_time"):
        raw = {c: stats([mode_row(comp[c][i], mode) for i in ids]) for c in COMPS}
        cal = {c: stats([SS.calibrate_row(mode_row(comp[c][i], mode), rat[c]) for i in ids]) for c in COMPS}
        res = {"comparators_raw": raw, "comparators_cal": cal, "cells": {}}
        res["ml_ref"] = stats([mode_row(comp[REF][i], mode) for i in ids])
        res["ml_ref"]["gate"] = gate(res["ml_ref"], raw, cal)
        for k, rows in sorted(orows.items()):
            assert all(i in rows for i in ids), (k, len(rows))
            for i in ids:
                assert rows[i]["name"] == wins[i]["name"] and rows[i].get("metrics") == "main@53b0c107"
            s = stats([mode_row(rows[i], mode) for i in ids])
            s["gate"] = gate(s, raw, cal)
            s["first_rung_counts"] = {str(r): sum(1 for i in ids if rows[i]["st"]["first_rung"] == r) for r in range(8) if any(rows[i]["st"]["first_rung"] == r for i in ids)}
            s["mean_requests"] = float(np.mean([rows[i]["st"]["requests"] for i in ids]))
            s["mean_redo_requests"] = float(np.mean([rows[i]["st"]["redo_requests"] for i in ids]))
            s["mean_abandons"] = float(np.mean([rows[i]["st"]["abandons"] for i in ids]))
            res["cells"][k] = s
        done = res["cells"]
        res["any_feasible"] = any(v["gate"]["feasible"] for v in done.values())
        for grp in ("free", "f2"):
            g = {k: v for k, v in done.items() if f"_{grp}_" in k}
            res[f"closest_{grp}"] = min(g, key=lambda k: (g[k]["gate"]["n_fail"], g[k]["gate"]["shortfall_scaled"]))
            res[f"any_feasible_{grp}"] = any(v["gate"]["feasible"] for v in g.values())
        out["modes"][mode] = res
    (HERE / "ORACLE_FIXED.json").write_text(json.dumps(out, indent=1))
    P = out["modes"]["onscreen_tw"]
    L = []
    for grp, title in (("f2", "segment 0 = rung 2 (rule-consistent; PRIMARY)"), ("free", "segment 0 chosen by the oracle (as the original oracle B)")):
        L += [f"### Oracle B, fixed rules, {title}", "", "| lambda | search | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin | d(slow VMAF) | d(slow rebuf) | d(normal VMAF) | d(Yin) | vs MPC slow VMAF | vs MPC pooled VMAF | vs Fugu Yin raw / cal | verdict |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for k, s in P["cells"].items():
            if f"_{grp}_" not in k:
                continue
            cfg, lam = k.split("_")[1], k.split("lam")[1]
            g, e = s["gate"], s["gate"]["extra"]
            dd = g["distance"]
            f = lambda key, fmt: f"{dd[key]:{fmt}}" + ("" if g["pass"][key] else " X")      # noqa: E731
            L.append(f"| {lam} | {cfg} | {s['slow']['vmaf_mean']:.2f} | {s['slow']['rebuffer_ratio']:.4f} | {s['normal']['vmaf_mean']:.2f} | {s['normal']['rebuffer_ratio']:.5f} | {s['pooled_yin_qoe_bitrate']:.0f} | "
                     f"{f('vmaf_slow', '+.2f')} | {f('rebuf_slow', '+.4f')} | {f('vmaf_normal', '+.2f')} | {f('yin', '+.0f')} | {e['vs_mpc_slow_vmaf']:+.2f} | {e['vs_mpc_pooled_vmaf']:+.2f} | {e['vs_fugu_yin_raw']:+.0f} / {e['vs_fugu_yin_cal']:+.0f} | {'FEASIBLE' if g['feasible'] else str(g['n_fail']) + ' fail'} |")
        L.append("")
    t = next(iter(P["cells"].values()))["gate"]["targets"]
    L += ["### Comparators on the same 300 windows (start rung 2, on-screen time-weighted, main@53b0c107)", "",
          "| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | slow Yin | normal Yin | pooled Yin | pooled VMAF |", "|---|---|---|---|---|---|---|---|---|"]
    for c in COMPS:
        for lab, d in (("raw", P["comparators_raw"][c]), ("browser-cal", P["comparators_cal"][c])):
            if lab == "browser-cal" and d["slow"]["rebuffer_ratio"] == P["comparators_raw"][c]["slow"]["rebuffer_ratio"]:
                continue
            L.append(f"| {c} ({lab}) | {d['slow']['vmaf_mean']:.2f} | {d['slow']['rebuffer_ratio']:.4f} | {d['normal']['vmaf_mean']:.2f} | {d['normal']['rebuffer_ratio']:.5f} | {d['slow']['yin_qoe_bitrate']:.0f} | {d['normal']['yin_qoe_bitrate']:.0f} | {d['pooled_yin_qoe_bitrate']:.0f} | {d['pooled_vmaf_mean']:.2f} |")
    d = P["ml_ref"]
    L.append(f"| ML anchor {REF} | {d['slow']['vmaf_mean']:.2f} | {d['slow']['rebuffer_ratio']:.4f} | {d['normal']['vmaf_mean']:.2f} | {d['normal']['rebuffer_ratio']:.5f} | {d['slow']['yin_qoe_bitrate']:.0f} | {d['normal']['yin_qoe_bitrate']:.0f} | {d['pooled_yin_qoe_bitrate']:.0f} | {d['pooled_vmaf_mean']:.2f} |")
    L += ["", f"Targets: slow VMAF >= {t['fugu_slow_vmaf_plus_0.5']:.2f} (Fugu raw + 0.5); slow rebuffer <= {t['bola_cal_slow_rebuffer_minus_0.002']:.4f} (BOLA calibrated - 0.002); normal VMAF >= {t['best_comparator_normal_vmaf']:.2f} ({t['best_normal_arm']}); "
          f"pooled Yin > {t['max_comparator_pooled_yin_cal']:.0f} ({t['yin_arm']}, calibrated). RobustMPC slow / pooled VMAF {t['mpc_slow_vmaf']:.2f} / {t['mpc_pooled_vmaf']:.2f}; Fugu pooled Yin raw / cal {t['fugu_pooled_yin_raw']:.0f} / {t['fugu_pooled_yin_cal']:.0f}."]
    S_ = out["modes"]["strict_in_time"]
    L += ["", "### Sensitivity: strict in-time scoring (comparators and oracle), slow VMAF / pooled Yin", "", "| cell | slow VMAF on-screen | slow VMAF strict | pooled Yin on-screen | pooled Yin strict |", "|---|---|---|---|---|"]
    for k in P["cells"]:
        L.append(f"| {k} | {P['cells'][k]['slow']['vmaf_mean']:.2f} | {S_['cells'][k]['slow']['vmaf_mean']:.2f} | {P['cells'][k]['pooled_yin_qoe_bitrate']:.0f} | {S_['cells'][k]['pooled_yin_qoe_bitrate']:.0f} |")
    L.append(f"| Fugu raw | {P['comparators_raw']['released_fugu']['slow']['vmaf_mean']:.2f} | {S_['comparators_raw']['released_fugu']['slow']['vmaf_mean']:.2f} | {P['comparators_raw']['released_fugu']['pooled_yin_qoe_bitrate']:.0f} | {S_['comparators_raw']['released_fugu']['pooled_yin_qoe_bitrate']:.0f} |")
    (HERE / "ORACLE_FIXED_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    for grp in ("f2", "free"):
        print(grp, "feasible:", P[f"any_feasible_{grp}"], "closest:", P[f"closest_{grp}"])
    print("ratios", {c: round(rat[c]["slow"]["rebuffer"], 3) for c in rat})


main()
