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


def new_doc(mode, cal):
    f = NEW / f"SCREEN{'' if mode == 'onscreen_tw' else '_' + mode}{'_cal' if cal else ''}.json"
    return json.loads(f.read_text()) if f.exists() else None


def vadv(v):
    for t in v["primary"]:
        if t["comparator"] == "fugu" and t["metric"] == "vmaf_mean":
            return t["advantage"]


def fmt(x, p=2):
    return "n/a" if x is None else f"{x:.{p}f}"


def main():
    o_raw, o_cal = old_doc(False), old_doc(True)
    N = {(m, c): new_doc(m, c) for m in ("onscreen_tw", "strict_in_time", "last_download") for c in (False, True)}
    L = ["# RESCORE: SEL, start-rung fix + on-screen scoring", "",
         "old = results/sel (released arms start at rung 0, strict in-time rule, legacy rows); new = results/sel_v2 (all arms start at rung 2; every row scored under three rules).",
         "START effect = old -> v2 strict_in_time. SCORING effect = v2 strict_in_time -> onscreen_tw (same sessions). min z = min over the 12 superiority tests (calibrated comparators = 'cal').", "",
         "## Per cell", "",
         "| cell | min z old raw/cal | min z v2-strict raw/cal | min z v2-onscreen_tw raw/cal | min z v2-lastdl raw/cal | VMAF adv vs Fugu old / strict / tw / lastdl (raw) | passed tw raw/cal |", "|---|---|---|---|---|---|---|"]
    for k in CELLS + L5:
        def mz(d, key):
            return None if d is None or key not in d["variants"] else d["variants"][key]["min_z"]
        ow, oc = o_raw.get(k, (None,))[0], o_cal.get(k, (None,))[0]
        a = [vadv(ow) if ow else None] + [vadv(N[(m, False)]["variants"][k]) if N[(m, False)] and k in N[(m, False)]["variants"] else None for m in ("strict_in_time", "onscreen_tw", "last_download")]
        def two(m):
            return f"{fmt(mz(N[(m, False)], k))}/{fmt(mz(N[(m, True)], k))}"
        pt = [N[("onscreen_tw", c)]["variants"][k]["primary_passed"] if N[("onscreen_tw", c)] and k in N[("onscreen_tw", c)]["variants"] else None for c in (False, True)]
        L.append(f"| {k} | {fmt(ow['min_z']) if ow else 'n/a'}/{fmt(oc['min_z']) if oc else 'n/a'} | {two('strict_in_time')} | {two('onscreen_tw')} | {two('last_download')} | "
                 f"{' / '.join(fmt(x, 3) for x in a)} | {pt[0]}/{pt[1]} of 12 |")
    L += ["", "## Per arm: pooled means (slow+normal, 600+600 windows)", "",
          "VMAF, Yin (bitrate) QoE, slow-stratum rebuffer ratio. START = old -> strict; SCORING = strict -> onscreen_tw.", "",
          "| arm | VMAF old | VMAF strict | VMAF tw | VMAF lastdl | Yin old | Yin strict | Yin tw | Yin lastdl | slow rebuf old | slow rebuf strict | slow rebuf tw |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    ref = N[("onscreen_tw", False)]
    def means(d, arm, key):
        return d["comparators"][arm] if arm in ARMS else d["variants"][arm]["means"]
    arms = ARMS + [c for c in CELLS if ref and c in ref["variants"]]
    for arm in arms:
        row = []
        src = [o_raw["__comp__" + arm][0] if arm in ARMS else (o_raw[arm][0]["means"] if arm in o_raw else None)] + [means(N[(m, False)], arm, None) if N[(m, False)] else None for m in ("strict_in_time", "onscreen_tw", "last_download")]
        def g(x, st, f):
            return None if x is None else x[st][f]
        L.append(f"| {arm} | " + " | ".join(fmt(g(x, "all", "vmaf_mean"), 2) for x in src) + " | " + " | ".join(fmt(g(x, "all", "yin_qoe_bitrate"), 0) for x in src) + " | "
                 + " | ".join(fmt(g(x, "slow", "rebuffer_ratio"), 4) for x in src[:3]) + " |")
    (NEW / "RESCORE.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


main()
