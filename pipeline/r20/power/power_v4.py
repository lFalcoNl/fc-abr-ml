"""R20 prereg V4 power (R20_PREREG.md section 9). R19n is the only ML arm (DECISIONS 2026-11-13 11:37 "pilot 3 NOT passed").
Reads power_inputs.json (clustered SEs from committed R19 browser and simulator rows) plus, embedded with their sources, the R19n-minus-R15
simulator differences and CIs (CONF19_SIM.json) and Pensieve's simulator results (PENSIEVE_PORT.md section 6). Nothing is simulated or played.

    python pipeline/r20/power/power_v4.py pipeline/r20/power/power_inputs.json [--json OUT]

Design: 7 arms: ml (R19n), r15, dashjs_throughput, dashjs_bola, robustmpc, fugu, pensieve.
  F-slow (primary): R19n vs each of the 6 other arms on 5 main metrics + 3 guard NI cells; Holm two-sided 0.05; superiority cells also need
    z >= 2.81 (browser) / 4.0 (simulator). Cell rules (V3, applied mechanically to the planning values, before any R20 data):
      stalls per session vs BOLA is NI 0.05 (as R19);
      a main-metric cell is superiority only if its planning power at slow N 3000 (browser, Holm bound) is >= 0.5, otherwise NI with the
      main-metric margin;
      an NI cell (main or guard) whose planning power at slow N 3000 is < 0.5 moves to the secondary family S1 (cannot be met, or an
      expected loss).
  F-normal (primary, do no harm): R19n vs each of the 6 other arms, NI on all 8 metrics.
Planning values (no shrinkage: R19n is the arm that was measured):
  vs ThroughputRule, BOLA, RobustMPC, Fugu: browser = R19 browser advantage and SD (start-up vs RobustMPC/Fugu: simulator difference,
    harness artefact removed); simulator = R19 simulator advantage and SD.
  vs R15: R19n-minus-R15 simulator difference (the start-ramp effect); SD from its CI; browser SD = 2 x simulator SD, floored at 0.5 x the
    smallest R19 browser SD of R19n vs a comparator for that metric.
  vs Pensieve: R19n's simulator advantage over Pensieve, both runs; SD of the R19 comparator closest to Pensieve on that metric (Yin QoE:
    Pensieve's own CI-derived SD; browser never below the proxy's browser SD); P.1203 from the VMAF difference (R19n-R15 ratio).
"""
import argparse, json, math
from statistics import NormalDist

ND = NormalDist()
INFL, FLOOR = 2.0, 0.5
MAIN = ["any_stall", "vmaf_mean", "p1203", "stall_count", "yin_qoe"]
GUARDS = {"startup_s": 0.25, "switches": 1.0, "vmaf_p5": 1.0}
MAIN_MARGIN = {"any_stall": 0.02, "stall_count": 0.05, "vmaf_mean": 0.5, "p1203": 0.05, "yin_qoe": 50.0}
FORCED_NI = {("bola", "stall_count")}
OTHERS = ["r15", "thr", "bola", "rmpc", "fugu", "pensieve"]
COMP = ["thr", "bola", "rmpc", "fugu"]
ZBAR = {"browser": 2.81, "sim": 4.0}
LOWER = {"any_stall", "stall_count", "startup_s", "switches"}
N_GRID = {("browser", "slow"): (1000, 1500, 2000, 2500, 3000, 3250, 3500, 4000), ("browser", "normal"): (500, 1000, 1500, 2000, 2500, 3000, 3250, 3500, 4000),
          ("sim", "slow"): (2000, 4000, 6000, 8000, 10000), ("sim", "normal"): (2000, 4000)}
RULE_N = 3000

# CONF19_SIM.json (claude/r19-results d95e2a76): paired.<stratum> R19n - R15, raw mean_diff and per-window SD = (CI width / 3.92) x sqrt(3000).
R15 = {"slow": {"yin_qoe": (11.367327206666669, 64.38893269648851), "vmaf_mean": (0.02228538666666685, 0.13080445548971412),
                "p1203": (0.0017308674049517911, 0.028119148507005025), "stall_count": (-0.001, 0.11140784029451106),
                "startup_s": (0.0, 0.0), "switches": (-0.06666666666666667, 0.5068658467556252), "vmaf_p5": (0.08212366666666657, 1.0881732761552874),
                "any_stall": (0.0, 0.0)},
       "normal": {"yin_qoe": (46.877572913333324, 78.68501088967344), "vmaf_mean": (0.09880818666666835, 0.1863749132043428),
                  "p1203": (0.009032496273986413, 0.020213118379918908), "stall_count": (0.001, 0.03733470734020192),
                  "startup_s": (0.0, 0.0), "switches": (-0.3403333333333333, 0.5352091185283114), "vmaf_p5": (0.290353999999999, 0.8447869948464224),
                  "any_stall": (0.0, 0.0)}}


def _w(a, b, na, nb):
    return (a * na + b * nb) / (na + nb)


# PENSIEVE_PORT.md section 6 (origin/main): advantage of R19n over Pensieve (positive = R19n better), halves A+B weighted by window counts.
R19N_OVER_PENSIEVE = {
    "slow": {"yin_qoe": _w(173.8, 145.7, 1537, 1463), "vmaf_mean": _w(8.07, 7.37, 1537, 1463), "vmaf_p5": _w(8.88, 8.16, 1537, 1463),
             "any_stall": _w(0.308, 0.321, 1537, 1463), "stall_count": _w(3.18, 3.26, 1537, 1463), "startup_s": 0.0,
             "switches": _w(2.90 - 6.73, 2.81 - 6.68, 1537, 1463)},
    "normal": {"yin_qoe": -_w(29.1, 25.0, 1463, 1537), "vmaf_mean": _w(97.23 - 97.31, 97.24 - 97.30, 1463, 1537),
               "vmaf_p5": -_w(0.48, 0.28, 1463, 1537), "any_stall": _w(0.020, 0.014, 1463, 1537),
               "stall_count": _w(0.041 - 0.001, 0.029 - 0.002, 1463, 1537), "startup_s": 0.0,
               "switches": _w(1.17 - 1.31, 1.15 - 1.24, 1463, 1537)}}
for _st in ("slow", "normal"):
    R19N_OVER_PENSIEVE[_st]["p1203"] = R15[_st]["p1203"][0] / R15[_st]["vmaf_mean"][0] * R19N_OVER_PENSIEVE[_st]["vmaf_mean"]
PENSIEVE_YIN_SD = {"slow": ((214.8 - 133.3) / 3.92 * 1537 ** 0.5 + (188.9 - 103.8) / 3.92 * 1463 ** 0.5) / 2,
                   "normal": ((38.4 - 19.5) / 3.92 * 1463 ** 0.5 + (33.9 - 16.2) / 3.92 * 1537 ** 0.5) / 2}


def power(eff, sd, n, z):
    if sd <= 0:
        return 1.0 if eff > 0 else 0.0
    return ND.cdf(eff / (sd / math.sqrt(n)) - z)


def zbonf(m):
    return ND.inv_cdf(1 - 0.05 / (2 * m))


def proxy_comparator(r, st, k):
    kk = "vmaf_mean" if k == "p1203" else k
    return min(COMP, key=lambda c: abs(r[("sim", st, "r19n-" + c, kk)]["adv"] - R19N_OVER_PENSIEVE[st][kk]))


def plan(r, run, st, other, k):
    """(planning advantage of R19n over `other`, per-window SD) for metric k."""
    if other == "r15":
        d, sd = R15[st][k]
        e = -d if k in LOWER else d
        if run == "browser":
            return e, max(INFL * sd, FLOOR * min(r[("browser", st, "r19n-" + c, k)]["sd_eff"] for c in COMP))
        return e, sd
    if other == "pensieve":
        e = R19N_OVER_PENSIEVE[st][k]
        c = proxy_comparator(r, st, k)
        sdc = r[(run, st, "r19n-" + c, k)]["sd_eff"]
        if k == "yin_qoe":
            return e, (max(sdc, PENSIEVE_YIN_SD[st]) if run == "browser" else PENSIEVE_YIN_SD[st])
        return e, sdc
    if run == "browser":
        b = r[("browser", st, "r19n-" + other, k)]
        e = r[("sim", st, "r19n-" + other, k)]["adv"] if (k == "startup_s" and other in ("rmpc", "fugu")) else b["adv"]
        return e, b["sd_eff"]
    s = r[("sim", st, "r19n-" + other, k)]
    return s["adv"], s["sd_eff"]


def cell_types(r):
    """Registered slow-stratum cell types: {(other, metric): 'sup' | 'NI' | 'S1'}."""
    zs, zn = max(zbonf(48), ZBAR["browser"]), zbonf(48)
    t = {}
    for o in OTHERS:
        for k in MAIN + list(GUARDS):
            e, sd = plan(r, "browser", "slow", o, k)
            if k in MAIN and (o, k) not in FORCED_NI and power(e, sd, RULE_N, zs) >= 0.5:
                t[(o, k)] = "sup"
                continue
            mg = GUARDS.get(k, MAIN_MARGIN.get(k))
            t[(o, k)] = "NI" if power(e + mg, sd, RULE_N, zn) >= 0.5 else "S1"
    return t


def cells(r, run, st, types):
    out = []
    for o in OTHERS:
        for k in MAIN + list(GUARDS):
            mg = GUARDS.get(k, MAIN_MARGIN.get(k))
            if st == "slow":
                t = types[(o, k)]
                if t == "S1":
                    continue
                mg = 0.0 if t == "sup" else mg
            else:
                t = "NI"
            e, sd = plan(r, run, st, o, k)
            out.append(dict(run=run, stratum=st, other=o, metric=k, type=t, margin=mg, effect=e + mg, raw_effect=e, sd=sd))
    return out


def fam(cs, n, run, upper=False):
    zb = zbonf(len(cs))
    p = 1.0
    for c in cs:
        z = (ZBAR[run] if upper else max(zb, ZBAR[run])) if c["type"] == "sup" else (1.96 if upper else zb)
        p *= power(c["effect"], c["sd"], n, z)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs")
    ap.add_argument("--json")
    a = ap.parse_args()
    r = {(x["run"], x["stratum"], x["contrast"], x["metric"]): x for x in json.load(open(a.inputs))}
    types = cell_types(r)
    res = {"types": {f"{o}:{k}": t for (o, k), t in types.items()}, "cells": [], "family": {}, "s1": []}
    print("slow cell types (R19n vs other):")
    for o in OTHERS:
        print(f"  {o:9} " + "  ".join(f"{k}={types[(o, k)]}" for k in MAIN + list(GUARDS)))
    for run in ("browser", "sim"):
        for st in ("slow", "normal"):
            cs = cells(r, run, st, types)
            zb = zbonf(len(cs))
            for n in N_GRID[(run, st)]:
                for c in cs:
                    z = max(zb, ZBAR[run]) if c["type"] == "sup" else zb
                    res["cells"].append({**c, "n": n, "z_crit": z, "power": power(c["effect"], c["sd"], n, z)})
                ni = [power(c["effect"], c["sd"], n, zb) for c in cs if c["type"] == "NI"]
                lo, hi = fam(cs, n, run), fam(cs, n, run, True)
                res["family"][f"{run}:{st}:{n}"] = {"all_cells": lo, "all_cells_upper": hi, "n_cells": len(cs), "min_ni_power": min(ni)}
                print(f"{run:7} {st:6} n={n:5} cells={len(cs)}: P(family won) {lo:.3f} [upper {hi:.3f}]; min NI cell power {min(ni):.3f}")
    s1 = [(o, k) for (o, k), t in types.items() if t == "S1"]
    for run in ("browser", "sim"):
        for o, k in s1:
            e, sd = plan(r, run, "slow", o, k)
            mg = GUARDS.get(k, MAIN_MARGIN.get(k))
            res["s1"].append({"run": run, "other": o, "metric": k, "effect": e, "sd": sd, "margin": mg,
                              "power_at_3000": power(e + mg, sd, 3000, zbonf(max(1, len(s1))))})

    def smallest(run, st, key, thr):
        ok = [n for n in N_GRID[(run, st)] if res["family"][f"{run}:{st}:{n}"][key] >= thr]
        return ok[0] if ok else None
    rec = {"browser_slow": smallest("browser", "slow", "all_cells", 0.8), "browser_normal": smallest("browser", "normal", "min_ni_power", 0.9),
           "sim_slow": smallest("sim", "slow", "all_cells", 0.8), "sim_normal": smallest("sim", "normal", "min_ni_power", 0.9)}
    rec["browser_sessions_7_arms"] = (rec["browser_slow"] + rec["browser_normal"]) * 7 if rec["browser_slow"] and rec["browser_normal"] else None
    res["recommendation"] = rec
    print("S1 cells:", [(x["run"], x["other"], x["metric"], round(x["effect"], 4), round(x["power_at_3000"], 3)) for x in res["s1"]])
    print("recommendation (Holm bound):", rec)
    print("weakest primary cells at the recommended sizes:")
    for run, st, key in (("browser", "slow", "browser_slow"), ("browser", "normal", "browser_normal"), ("sim", "slow", "sim_slow"), ("sim", "normal", "sim_normal")):
        n = rec[key]
        w = sorted([c for c in res["cells"] if c["run"] == run and c["stratum"] == st and c["n"] == n], key=lambda c: c["power"])[:4]
        print(f"  {run} {st} n={n}: " + "; ".join(f"{c['other']}:{c['metric']}:{c['type']} {c['power']:.3f}" for c in w))
    if a.json:
        json.dump(res, open(a.json, "w"), indent=0, default=str)


if __name__ == "__main__":
    main()
