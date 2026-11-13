"""R20 prereg V3 power (R20_PREREG.md section 9). Reads power_inputs.json (clustered SEs from committed R19 browser rows, R19
simulator rows and R20b development rows) and the R19n-minus-R15 simulator differences of CONF19_SIM.json (embedded below with
their source). Nothing is simulated or played.

    python pipeline/r20/power/power_v3.py pipeline/r20/power/power_inputs.json [--json OUT]

Design (V3, DECISIONS 2026-11-13 01:08 "R20 resumed"): 8 arms: r20 (candidate; planning values = R20b = r20b_5), ml (R19n), r15,
dashjs_throughput, dashjs_bola, robustmpc, fugu, pensieve.
  PRIMARY F-slow (slow stratum): r20 vs each of the 7 other arms, 5 main metrics + 3 guard NI cells = 56 cells; Holm two-sided 0.05;
      superiority cells also need z >= 2.81 (browser) / 4.0 (simulator).
      A main-metric cell is registered as superiority only if its planning power at slow N 3000 (Bonferroni bound, browser) is >= 0.5;
      otherwise it is an NI cell with the main-metric margin (the V2 rule, applied mechanically before any R20 data).
  PRIMARY F-normal (normal stratum, do no harm): r20 vs each of the 7 other arms, NI on all 8 metrics = 56 cells; Holm two-sided 0.05.
Planning values:
  r20 vs C in {thr, bola, rmpc, fugu}: browser R19 advantage of R19n over C + SHRINK x simulator R20b-R19n; SD = R19 browser SD.
  r20 vs pensieve: Pensieve's effect is unknown; Fugu's planning effect and SD are used (stated in the prereg).
  r20 vs R19n: SHRINK x simulator R20b-R19n; browser SD = INFL x simulator SD, floored at FLOOR x the smallest browser SD of R19n vs a
      comparator for that metric (two browser plays of near-identical arms are never noise-free).
  r20 vs R15: as vs R19n plus the R19n-minus-R15 simulator advantage (the start-ramp effect, CONF19_SIM.json); same SD as vs R19n.
  Start-up vs RobustMPC, Fugu, Pensieve in the browser: the simulator difference (harness artefact removed).
  Simulator: the same with simulator advantages and simulator SDs (vs R19n and R15: simulator SD, floor 0).
"""
import argparse, json, math
from statistics import NormalDist

ND = NormalDist()
SHRINK, INFL, FLOOR = 0.5, 2.0, 0.5
MAIN = ["any_stall", "vmaf_mean", "p1203", "stall_count", "yin_qoe"]
GUARDS = {"startup_s": 0.25, "switches": 1.0, "vmaf_p5": 1.0}
# Main-metric NI margins (prereg 4.3): from R19 variances, see margin_basis() and the prereg text.
MAIN_MARGIN = {"any_stall": 0.02, "stall_count": 0.05, "vmaf_mean": 0.5, "p1203": 0.05, "yin_qoe": 50.0}
FORCED_NI = {("slow", "bola", "stall_count")}            # V2: never superiority (as R19)
# V3: r20 vs R19n / R15 on share with a stall and stalls per session can be neither superiority (planning effect about 0) nor a
# powered NI cell in the browser at any affordable N (per-window SD about 1.5 stalls between near-identical arms); they are
# secondary family S1 in the slow stratum (prereg 4.4). In the normal stratum they stay in the do-no-harm family.
SLOW_SECONDARY = {("r19n", "any_stall"), ("r19n", "stall_count"), ("r15", "any_stall"), ("r15", "stall_count")}
OTHERS = ["r19n", "r15", "thr", "bola", "rmpc", "fugu", "pensieve"]
COMP = ["thr", "bola", "rmpc", "fugu"]
ZBAR = {"browser": 2.81, "sim": 4.0}
# CONF19_SIM.json (claude/r19-results d95e2a76, pipeline/r19/results/sim), paired.<stratum>.metrics.<m>.mean_diff = R19n - R15 (raw units)
R19N_MINUS_R15 = {
    "slow": {"yin_qoe": 11.367327206666669, "vmaf_mean": 0.02228538666666685, "p1203": 0.0017308674049517911, "stall_count": -0.001,
             "startup_s": 0.0, "switches": -0.06666666666666667, "vmaf_p5": 0.08212366666666657, "any_stall": 0.0},
    "normal": {"yin_qoe": 46.877572913333324, "vmaf_mean": 0.09880818666666835, "p1203": 0.009032496273986413, "stall_count": 0.001,
               "startup_s": 0.0, "switches": -0.3403333333333333, "vmaf_p5": 0.290353999999999, "any_stall": 0.0}}
LOWER = {"any_stall", "stall_count", "startup_s", "switches"}
N_SLOW = (1500, 2000, 3000, 3250, 3500, 4000)
N_NORMAL = (500, 1000)
N_SIM_SLOW = (4000, 6000, 8000, 10000)
N_SIM_NORMAL = (4000,)


def ramp_adv(st, k):
    v = R19N_MINUS_R15[st][k]
    return -v if k in LOWER else v


def power(eff, sd, n, z):
    if sd <= 0:
        return 1.0 if eff > 0 else 0.0
    return ND.cdf(eff / (sd / math.sqrt(n)) - z)


def plan(r, run, st, other, k):
    """(planning advantage of r20 over `other`, per-window SD) for metric k."""
    s = r[("sim", st, "r20b-r19n", k)]
    if other in ("r19n", "r15"):
        add = ramp_adv(st, k) if other == "r15" else 0.0
        if run == "browser":
            floor = FLOOR * min(r[("browser", st, "r19n-" + c, k)]["sd_eff"] for c in COMP)
            return SHRINK * s["adv"] + add, max(INFL * s["sd_eff"], floor)
        return SHRINK * s["adv"] + add, s["sd_eff"]
    c = "fugu" if other == "pensieve" else other
    if run == "browser":
        b = r[("browser", st, "r19n-" + c, k)]
        e = b["adv"]
        if k == "startup_s" and c in ("rmpc", "fugu"):
            e = r[("sim", st, "r19n-" + c, k)]["adv"]
        return e + SHRINK * s["adv"], b["sd_eff"]
    return r[("sim", st, "r19n-" + c, k)]["adv"] + SHRINK * s["adv"], r[("sim", st, "r20b-" + c, k)]["sd_eff"]


def zbonf(m):
    return ND.inv_cdf(1 - 0.05 / (2 * m))


def cell_types(r):
    """Registered type of each slow main-metric cell (rule in the module docstring)."""
    z = max(zbonf(56), ZBAR["browser"])
    types = {}
    for o in OTHERS:
        for k in MAIN:
            e, sd = plan(r, "browser", "slow", o, k)
            sup = (("slow", o, k) not in FORCED_NI) and power(e, sd, 3000, z) >= 0.5
            types[(o, k)] = "sup" if sup else "NI"
    return types


def cells(r, run, st, types):
    out = []
    for o in OTHERS:
        for k in MAIN + list(GUARDS):
            if st == "slow" and (o, k) in SLOW_SECONDARY:
                continue
            e, sd = plan(r, run, st, o, k)
            if k in GUARDS:
                t, mg = "NI", GUARDS[k]
            elif st == "slow" and types[(o, k)] == "sup":
                t, mg = "sup", 0.0
            else:
                t, mg = "NI", MAIN_MARGIN[k]
            out.append(dict(run=run, stratum=st, other=o, metric=k, type=t, margin=mg, effect=e + mg, raw_effect=e, sd=sd))
    return out


def fam_prob(cs, n, run, upper=False):
    zb = zbonf(len(cs))
    p = 1.0
    for c in cs:
        if c["type"] == "sup":
            z = ZBAR[run] if upper else max(zb, ZBAR[run])
        else:
            z = 1.96 if upper else zb
        p *= power(c["effect"], c["sd"], n, z)
    return p


def margin_basis(r):
    """Largest R19 browser per-window SD (R19n vs a comparator, normal stratum) and the zero-effect NI power at N 500 / 1000."""
    zb = zbonf(56)
    out = {}
    for k in MAIN:
        sds = {c: r[("browser", "normal", "r19n-" + c, k)]["sd_eff"] for c in COMP}
        mg = MAIN_MARGIN[k]
        out[k] = {"margin": mg, "sd_by_comparator": sds, "max_sd": max(sds.values()),
                  "power_zero_effect_at_max_sd": {n: power(mg, max(sds.values()), n, zb) for n in N_NORMAL},
                  "power_zero_effect_at_median_sd": {n: power(mg, sorted(sds.values())[1], n, zb) for n in N_NORMAL}}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs")
    ap.add_argument("--json")
    a = ap.parse_args()
    r = {(x["run"], x["stratum"], x["contrast"], x["metric"]): x for x in json.load(open(a.inputs))}
    types = cell_types(r)
    res = {"types": {f"{o}:{k}": t for (o, k), t in types.items()}, "cells": [], "family": {}, "margin_basis": margin_basis(r)}
    print("slow main-metric cell types (r20 vs other):")
    for o in OTHERS:
        print(f"  {o:9} " + "  ".join(f"{k}={types[(o, k)]}" for k in MAIN))
    for run, ns in (("browser", {"slow": N_SLOW, "normal": N_NORMAL}), ("sim", {"slow": N_SIM_SLOW, "normal": N_SIM_NORMAL})):
        for st in ("slow", "normal"):
            cs = cells(r, run, st, types)
            zb = zbonf(len(cs))
            for n in ns[st]:
                for c in cs:
                    z = max(zb, ZBAR[run]) if c["type"] == "sup" else zb
                    res["cells"].append({**c, "n": n, "z_crit": z, "power": power(c["effect"], c["sd"], n, z)})
                lo, hi = fam_prob(cs, n, run), fam_prob(cs, n, run, True)
                ni = [power(c["effect"], c["sd"], n, zb) for c in cs if c["type"] == "NI"]
                res["family"][f"{run}:{st}:{n}"] = {"all_cells": lo, "all_cells_upper": hi, "n_cells": len(cs),
                                                   "min_ni_power": min(ni), "all_ni": math.prod(ni)}
                print(f"{run:7} {st:6} n={n:5} cells={len(cs)}: P(family won) {lo:.3f} [upper {hi:.3f}]; min NI cell power {min(ni):.3f}; P(all NI met) {math.prod(ni):.3f}")
    def smallest(run, st, ns, key, thr):
        ok = [n for n in ns if res["family"][f"{run}:{st}:{n}"][key] >= thr]
        return ok[0] if ok else None
    rec = {"browser_slow_in_grid_1500_2000_3000": smallest("browser", "slow", (1500, 2000, 3000), "all_cells", 0.8),
           "browser_slow": smallest("browser", "slow", N_SLOW, "all_cells", 0.8),
           "browser_normal": smallest("browser", "normal", N_NORMAL, "min_ni_power", 0.9),
           "sim_slow": smallest("sim", "slow", N_SIM_SLOW, "all_cells", 0.8)}
    rec["browser_sessions"] = (rec["browser_slow"] + rec["browser_normal"]) * 8 if rec["browser_slow"] and rec["browser_normal"] else None
    res["recommendation"] = rec
    print("\nrecommendation (Holm bound = Bonferroni critical values):", rec)
    print("\nweakest cells, browser:")
    for c in sorted([c for c in res["cells"] if c["run"] == "browser"], key=lambda c: c["power"])[:24]:
        print(f"  {c['stratum']:6} n={c['n']:5} r20 vs {c['other']:9} {c['metric']:11} {c['type']:3} margin {c['margin']:<6} effect {c['raw_effect']:+.4f} sd {c['sd']:.4f} power {c['power']:.3f}")
    print("\nweakest cells, simulator:")
    for c in sorted([c for c in res["cells"] if c["run"] == "sim"], key=lambda c: c["power"])[:8]:
        print(f"  {c['stratum']:6} r20 vs {c['other']:9} {c['metric']:11} {c['type']:3} margin {c['margin']:<6} effect {c['raw_effect']:+.4f} sd {c['sd']:.4f} power {c['power']:.3f}")
    if a.json:
        json.dump(res, open(a.json, "w"), indent=0, default=str)


if __name__ == "__main__":
    main()
