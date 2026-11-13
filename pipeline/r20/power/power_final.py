"""R20 final power table (R20_PREREG.md section 9). Reads power_inputs.json only (clustered SEs from committed R19 rows and
R20b development rows; written by power_inputs.py). Nothing is simulated or played.

    python pipeline/r20/power/power_final.py pipeline/r20/power/power_inputs.json [--shrink 0.5] [--infl 2.0] [--json OUT]

Registered design (R20_PREREG.md sections 4 and 9):
  * family per stratum = R20b vs each of 4 comparators (5 main + 3 NI guard cells; V2: stalls vs BOLA and normal VMAF vs Fugu are NI) and R19n vs each comparator (same):
    2 x 4 x 8 = 64 cells; Holm at two-sided alpha 0.05 within each stratum family.
  * a superiority cell also needs z (advantage / bootstrap SD) >= 2.81 in the browser and >= 4.0 in the simulator; NI cells use Holm only (as R19).
  * critical value used for power: sup max(Bonferroni two-sided z over 64 cells, run z bar); NI the Bonferroni z. Bonferroni is a lower
    bound on Holm's power. The column "last step" uses the z bar (sup) or 1.96 (NI) alone (Holm's last step), an upper bound.
  * browser n = 1000 windows per stratum, simulator n = 4000 windows per stratum (DECISIONS 2026-11-12 13:47).
  * R20b vs R19n is secondary (outside the family); its power is shown at two-sided 0.05 per cell (z 1.96) and at the z bar.
Planning effects (power_calc.py, unchanged):
  browser, X vs C:   R19 browser advantage of R19n over C (+ SHRINK x simulator R20b-R19n advantage for X = R20b); SD = R19 browser SD.
  browser start-up vs RobustMPC/Fugu: simulator difference (the harness artefact is removed in R20).
  simulator, X vs C: simulator R19n-C advantage (+ SHRINK x simulator R20b-R19n for X = R20b); SD = simulator SD of X vs C.
  R20b vs R19n: SHRINK x simulator advantage; SD = INFL x simulator SD in the browser, 1 x in the simulator.
  NI cells: effect + margin.
"""
import argparse, json, math
from statistics import NormalDist

ND = NormalDist()
SUP = ["any_stall", "vmaf_mean", "p1203", "stall_count", "yin_qoe"]
NI = {"startup_s": 0.25, "switches": 1.0, "vmaf_p5": 1.0}
NI_R19N_EXTRA = {"any_stall": 0.02, "stall_count": 0.05}
COMP = ["thr", "bola", "rmpc", "fugu"]
N_RUN = {"browser": 1000, "sim": 4000}
ZBAR = {"browser": 2.81, "sim": 4.0}
FAMILY = 2 * len(COMP) * (len(SUP) + len(NI))  # 64
# V2 (pre-data, R20_PREREG.md 4.2): cells whose planning effect cannot support superiority are NI, as R19 did for stalls vs BOLA
CONVERTED_NI = {("slow", "bola", "stall_count"): 0.05, ("normal", "bola", "stall_count"): 0.05, ("normal", "fugu", "vmaf_mean"): 1.0}


def power(eff, sd, n, z):
    if sd <= 0:
        return 1.0 if eff > 0 else 0.0
    return ND.cdf(eff / (sd / math.sqrt(n)) - z)


def nreq(eff, sd, z, p=0.8):
    if eff <= 0:
        return float("inf")
    return ((z + ND.inv_cdf(p)) * sd / eff) ** 2


def cells(r, shrink, infl):
    out = []
    for run in ("browser", "sim"):
        for st in ("slow", "normal"):
            for c in COMP:
                for k in SUP + list(NI):
                    s = r[("sim", st, "r20b-r19n", k)]
                    if run == "browser":
                        base = r[("browser", st, "r19n-" + c, k)]
                        e19 = base["adv"]
                        if k == "startup_s" and c in ("rmpc", "fugu"):
                            e19 = r[("sim", st, "r19n-" + c, k)]["adv"]
                        sd19 = sd20 = base["sd_eff"]
                    else:
                        e19 = r[("sim", st, "r19n-" + c, k)]["adv"]
                        sd19 = r[("sim", st, "r19n-" + c, k)]["sd_eff"]
                        sd20 = r[("sim", st, "r20b-" + c, k)]["sd_eff"]
                    m = NI.get(k, CONVERTED_NI.get((st, c, k), 0.0))
                    t = "NI" if (k in NI or (st, c, k) in CONVERTED_NI) else "sup"
                    out.append(dict(run=run, stratum=st, contrast=f"R20b vs {c}", metric=k, type=t, family="primary",
                                    effect=e19 + shrink * s["adv"] + m, sd=sd20))
                    out.append(dict(run=run, stratum=st, contrast=f"R19n vs {c}", metric=k, type=t, family="primary",
                                    effect=e19 + m, sd=sd19))
            f = infl if run == "browser" else 1.0
            for k in SUP + list(NI):
                s = r[("sim", st, "r20b-r19n", k)]
                out.append(dict(run=run, stratum=st, contrast="R20b vs R19n", metric=k, type="NI" if k in NI else "sup",
                                family="secondary", effect=shrink * s["adv"] + NI.get(k, 0.0), sd=f * s["sd_eff"]))
            for k, m in NI_R19N_EXTRA.items():
                s = r[("sim", st, "r20b-r19n", k)]
                out.append(dict(run=run, stratum=st, contrast="R20b vs R19n", metric=k, type="NI", family="secondary",
                                effect=shrink * s["adv"] + m, sd=f * s["sd_eff"]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs")
    ap.add_argument("--shrink", type=float, default=0.5)
    ap.add_argument("--infl", type=float, default=2.0)
    ap.add_argument("--json")
    a = ap.parse_args()
    r = {(x["run"], x["stratum"], x["contrast"], x["metric"]): x for x in json.load(open(a.inputs))}
    zb = ND.inv_cdf(1 - 0.05 / (2 * FAMILY))
    print(f"family {FAMILY} cells per stratum; Bonferroni two-sided z {zb:.3f}; z bar browser {ZBAR['browser']} sim {ZBAR['sim']}; "
          f"shrink {a.shrink}; browser noise x{a.infl} for R20b vs R19n; n browser {N_RUN['browser']}, sim {N_RUN['sim']} per stratum")
    rows = []
    for c in cells(r, a.shrink, a.infl):
        n = N_RUN[c["run"]]
        if c["family"] == "primary":   # NI cells: Holm only (as R19); superiority cells: Holm and the z bar
            zc, zl = (max(zb, ZBAR[c["run"]]), ZBAR[c["run"]]) if c["type"] == "sup" else (zb, 1.96)
        else:
            zc, zl = (1.96, ZBAR[c["run"]]) if c["type"] == "sup" else (1.96, 1.96)
        c.update(n=n, z_crit=zc, power=power(c["effect"], c["sd"], n, zc), power_last_step=power(c["effect"], c["sd"], n, zl),
                 n80=nreq(c["effect"], c["sd"], zc))
        rows.append(c)
    print(f"{'run':7} {'stratum':7} {'contrast':14} {'metric':11} {'type':4} {'fam':4} {'effect':>10} {'SD':>9} {'zcrit':>5} {'power':>6} {'last':>6} {'n80':>8}")
    for c in rows:
        print(f"{c['run']:7} {c['stratum']:7} {c['contrast']:14} {c['metric']:11} {c['type']:4} {c['family'][:4]:4} {c['effect']:10.4f} {c['sd']:9.4f} "
              f"{c['z_crit']:5.2f} {c['power']:6.3f} {c['power_last_step']:6.3f} {c['n80']:8.0f}")
    print("\nProbability that the whole primary family is won under the planning effects (product of cell powers, Bonferroni critical")
    print("values = lower bound; 'last step' critical values = upper bound; cells assumed independent):")
    fam = {}
    for run in ("browser", "sim"):
        for st in ("slow", "normal"):
            for n in ((1000, 1500, 2000) if run == "browser" else (4000,)):
                pc = [c for c in rows if c["run"] == run and c["stratum"] == st and c["family"] == "primary"]
                lo = math.prod(power(c["effect"], c["sd"], n, c["z_crit"]) for c in pc)
                hi = math.prod(power(c["effect"], c["sd"], n, 1.96 if c["type"] == "NI" else ZBAR[run]) for c in pc)
                arms = {x: math.prod(power(c["effect"], c["sd"], n, c["z_crit"]) for c in pc if c["contrast"].startswith(x)) for x in ("R20b", "R19n")}
                fam[f"{run}:{st}:{n}"] = {"all_64": lo, "all_64_upper": hi, **{f"{x}_32": v for x, v in arms.items()}}
                print(f"  {run:7} {st:6} n={n:5}: all 64 cells {lo:.3f} (upper {hi:.3f}); R20b's 32 cells {arms['R20b']:.3f}; R19n's 32 cells {arms['R19n']:.3f}")
    for st in ("slow", "normal"):
        ok = [n for n in (1000, 1500, 2000) if fam[f"browser:{st}:{n}"]["all_64"] >= 0.8]
        print(f"  smallest browser N per stratum in {{1000, 1500, 2000}} with P(all 64 won) >= 0.8, {st}: {ok[0] if ok else 'none'}")
    if a.json:
        json.dump(fam, open(a.json.replace(".json", "_family.json"), "w"), indent=1)
        json.dump(rows, open(a.json, "w"), indent=0, default=str)


if __name__ == "__main__":
    main()
