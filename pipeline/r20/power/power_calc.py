"""Power per registered cell for R20, per stratum. Inputs: power_inputs.json (clustered SEs from committed rows).
Planning effect, R20 vs comparator C = browser R19 advantage of R19n over C + SHRINK x simulator advantage of R20b over R19n.
Planning effect, R20 vs R19n = SHRINK x simulator advantage; planning SD = INFL x simulator SD (browser noise allowance).
Planning SD, R20 vs C and R19n vs C = browser R19 SD of R19n vs C.  NI cells: effect + margin.
Start-up vs RobustMPC/Fugu: the harness artefact is removed in R20, so the planned true difference is the simulator one (0)."""
import json, math, sys
from statistics import NormalDist
N = NormalDist()
SHRINK, INFL = float(sys.argv[2]), float(sys.argv[3])
r = {(x["run"], x["stratum"], x["contrast"], x["metric"]): x for x in json.load(open(sys.argv[1]))}
SUP = ["any_stall", "vmaf_mean", "p1203", "stall_count", "yin_qoe"]
NI = {"startup_s": 0.25, "switches": 1.0, "vmaf_p5": 1.0}
NI_R19N_EXTRA = {"any_stall": 0.01, "stall_count": 0.05}
COMP = ["thr", "bola", "rmpc", "fugu"]
cells = []
for st in ["slow", "normal"]:
    for c in COMP:
        for k in SUP + list(NI):
            b = r[("browser", st, "r19n-" + c, k)]; s = r[("sim", st, "r20b-r19n", k)]
            eff_r19 = b["adv"]
            if k == "startup_s" and c in ("rmpc", "fugu"):
                eff_r19 = r[("sim", st, "r19n-" + c, k)]["adv"]
            m = NI.get(k, 0.0) if k in NI else 0.0
            cells.append((st, f"R20 vs {c}", k, "NI" if k in NI else "sup", eff_r19 + SHRINK * s["adv"] + m, b["sd_eff"]))
            cells.append((st, f"R19n vs {c}", k, "NI" if k in NI else "sup", eff_r19 + m, b["sd_eff"]))
    for k in SUP + list(NI):
        s = r[("sim", st, "r20b-r19n", k)]
        m = NI.get(k, 0.0)
        cells.append((st, "R20 vs R19n", k, "NI" if k in NI else "sup", SHRINK * s["adv"] + m, INFL * s["sd_eff"]))
    for k, m in NI_R19N_EXTRA.items():
        s = r[("sim", st, "r20b-r19n", k)]
        cells.append((st, "R20 vs R19n", k, "NI", SHRINK * s["adv"] + m, INFL * s["sd_eff"]))
M = len([c for c in cells if c[0] == "slow"])
zb = N.inv_cdf(1 - 0.05 / M)
z8 = N.inv_cdf(1 - 0.05 / 8)
print(f"family size per stratum {M}; Bonferroni z {zb:.3f}; z at alpha/8 {z8:.3f}; SHRINK {SHRINK}; INFL {INFL}")
def pw(eff, sd, n, z):
    if sd <= 0: return 1.0 if eff > 0 else 0.0
    return N.cdf(eff / (sd / math.sqrt(n)) - z)
def nreq(eff, sd, z, p):
    if eff <= 0: return float("inf")
    if sd <= 0: return 0
    return ((z + N.inv_cdf(p)) * sd / eff) ** 2
print(f"{'stratum':7} {'contrast':13} {'metric':11} {'type':4} {'effect':>9} {'SD':>9} {'p@3000':>7} {'p@4000':>7} {'p@5000':>7} {'n80':>8} {'n90':>8}")
for st, con, k, t, eff, sd in cells:
    ps = [pw(eff, sd, n, zb) for n in (3000, 4000, 5000)]
    n80, n90 = nreq(eff, sd, zb, .8), nreq(eff, sd, zb, .9)
    flag = "" if n80 <= 5000 else "  <- not powered"
    print(f"{st:7} {con:13} {k:11} {t:4} {eff:9.4f} {sd:9.4f} {ps[0]:7.3f} {ps[1]:7.3f} {ps[2]:7.3f} {n80:8.0f} {n90:8.0f}{flag}")
