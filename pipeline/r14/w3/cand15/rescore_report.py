"""RESCORE.md from results/sel (old: start rung 0 for released arms, strict in-time rule) and results/sel_v2 (new rows, three scoring modes).
  python3 -I rescore_report.py     -> results/sel_v2/RESCORE.md
Effects: START RUNG = old -> sel_v2 strict_in_time (same scoring rule as old; only the released arms' first request differs, ML rows must be unchanged);
SCORING RULE = sel_v2 strict_in_time -> onscreen_tw (same rows)."""
import glob
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD, NEW = HERE / "results" / "sel", HERE / "results" / "sel_v2"
CELLS = ["srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2", "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv5", "f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct_rqs", "c0.4_gnone_q0_vs1_la0.5_nr04_ct_rqs",
         "c0.4_gnone_q0_vs1_la0.5_nr04_ct", "c0_gnone_q0"]
L5 = [v["name"] for v in json.loads((HERE / "variants15_l5.json").read_text())["variants"]]
ARMS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]


def old_doc(cal):
    out = {}
    for f in sorted(glob.glob(str(OLD / f"SCREEN*{'_cal' if cal else ''}.json"))):
        if (not cal) and f.endswith("_cal.json"):
            continue
        d = json.loads(Path(f).read_text())
        for k, v in d["variants"].items():
            out[k] = (v, d)
        for c, v in d["comparators"].items():
            out.setdefault("__comp__" + c, (v, d))
    return out


def new_doc(mode, cal, start0=False):
    f = NEW / f"SCREEN{'_start0' if start0 else ''}{'' if (mode == 'onscreen_tw' and not start0) else '_' + mode}{'_cal' if cal else ''}.json"
    return json.loads(f.read_text()) if f.exists() else None


def vadv(v):
    for t in v["primary"]:
        if t["comparator"] == "fugu" and t["metric"] == "vmaf_mean":
            return t["advantage"]


def fmt(x, p=2):
    return "n/a" if x is None else f"{x:.{p}f}"


COLS = [("old (legacy rows+metrics)", None, None), ("A start0/strict", "strict_in_time", True), ("B start2/strict", "strict_in_time", False),
        ("C start2/onscreen_tw", "onscreen_tw", False), ("D start2/lastdl", "last_download", False)]


def main():
    o_raw, o_cal = old_doc(False), old_doc(True)
    D = {}
    for name, mode, s0 in COLS[1:]:
        for cal in (False, True):
            D[(name, cal)] = new_doc(mode, cal, s0)
    L = ["# RESCORE: SEL, start-rung fix + on-screen scoring (metrics: main@53b0c107)", "",
         "Four parts change between the old SEL scoring (results/sel) and the new one; they are separated by scoring the same sessions in steps:",
         "- old: legacy rows (released arms start at rung 0), strict in-time rule, sim14 pins 52751f7e (Yin q = delivered kbit/s).",
         "- A start0/strict: released arms still start at rung 0 (re-simulated with logging), strict in-time rule (W1's `strict`), main's CURRENT metrics (Yin q = nominal ladder rate).  old -> A = METRIC DEFINITION (main 53b0c107) + W1 strict definition (copy present when the playhead reaches the segment).",
         "- B start2/strict: all arms start at rung 2.  A -> B = START-RUNG effect.",
         "- C start2/onscreen_tw: time-weighted copy on screen (W1's rule).  B -> C = SCORING-RULE effect (same sessions).  D: last-download (sensitivity).",
         "The ML sessions are identical in A, B, C, D (the ML always started at rung 2); only the comparators' sessions change from A to B.  min z = min over the 12 superiority tests (cal = browser-calibrated comparators).", "",
         "## Per cell: min z raw/cal and VMAF advantage vs Fugu (raw, pooled, points)", "",
         "| cell | min z old | min z A | min z B | min z C | min z D | VMAF adv vs Fugu old / A / B / C / D | passed C raw/cal (of 12) |", "|---|---|---|---|---|---|---|---|"]
    def mz(d, k):
        return None if d is None or k not in d["variants"] else d["variants"][k]["min_z"]
    for k in CELLS + L5:
        ow, oc = o_raw.get(k, (None,))[0], o_cal.get(k, (None,))[0]
        z = [f"{fmt(ow['min_z']) if ow else 'n/a'}/{fmt(oc['min_z']) if oc else 'n/a'}"] + [f"{fmt(mz(D[(n, False)], k))}/{fmt(mz(D[(n, True)], k))}" for n, _, _ in COLS[1:]]
        adv = [vadv(ow) if ow else None] + [vadv(D[(n, False)]["variants"][k]) if D[(n, False)] and k in D[(n, False)]["variants"] else None for n, _, _ in COLS[1:]]
        pc = [D[("C start2/onscreen_tw", c)]["variants"][k]["primary_passed"] if D[("C start2/onscreen_tw", c)] and k in D[("C start2/onscreen_tw", c)]["variants"] else None for c in (False, True)]
        L.append(f"| {k} | " + " | ".join(z) + f" | {' / '.join(fmt(x, 3) for x in adv)} | {pc[0]}/{pc[1]} |")
    L += ["", "## Per arm: pooled means over the 1200 SEL windows (raw, uncalibrated)", "", "Same column code. Yin = Yin bitrate QoE (old: delivered kbit/s as q; A-D: nominal ladder rate as q, so old vs A also contains that definition change).", "",
          "| arm | VMAF old | A | B | C | D | Yin old | A | B | C | D | slow rebuffer old | A | B | C |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    def means(d, arm):
        if d is None:
            return None
        return d["comparators"][arm] if arm in ARMS else d["variants"][arm]["means"]
    for arm in ARMS + CELLS[:2] + CELLS[2:]:
        src = [o_raw["__comp__" + arm][0] if arm in ARMS else (o_raw[arm][0]["means"] if arm in o_raw else None)] + [means(D[(n, False)], arm) for n, _, _ in COLS[1:]]
        g = lambda x, st, f: None if x is None else x[st][f]  # noqa: E731
        L.append(f"| {arm} | " + " | ".join(fmt(g(x, "all", "vmaf_mean"), 2) for x in src) + " | " + " | ".join(fmt(g(x, "all", "yin_qoe_bitrate"), 0) for x in src) + " | "
                 + " | ".join(fmt(g(x, "slow", "rebuffer_ratio"), 4) for x in src[:4]) + " |")
    L += ["", "## Reading", "",
          "- The binding test in every cell, old and new, is VMAF vs Fugu (one-sided with the registered margin); the only other negative z is rebuffer ratio vs dash.js BOLA (raw). min z is therefore the VMAF-vs-Fugu z.",
          "- A equals old for VMAF in every cell and arm (same sessions, same strict rule): the logged re-run and W1's strict rule reproduce the old rows. The old -> A change in Yin is the item-6 metric definition only.",
          "- START RUNG (A -> B): Fugu +0.99 VMAF, RobustMPC +1.46 VMAF (their segment 0 moves from rung 0 to rung 2); the ML and dash.js arms are unchanged. The VMAF advantage vs Fugu falls by about 1.0 in every cell.",
          "- SCORING RULE (B -> C): every arm gains VMAF (Fugu +0.18, RobustMPC +0.25, Throughput +0.32, BOLA +0.28, ML +0.04 to +0.08, sw15 +0.45); the ML gains LESS than the comparators, so the advantage vs Fugu falls a further ~0.1. The panel's expectation that last-download favours the ML does not hold in this simulator on SEL (D is above C for every arm and the comparators gain more).",
          "- Calibrated and raw min z are equal when the binding test is VMAF vs Fugu (calibration only scales stall metrics).",
          "- Old raw min z is n/a where only calibrated old scores exist (results/sel has no raw file for those cells).", ""]
    (NEW / "RESCORE.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


main()
