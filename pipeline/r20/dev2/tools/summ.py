"""Summary of one scored run (round 2): plan 4.2 lines (tools/crit.py), E1/E2 (RUNS2.md rule 5) or the half-B new line (rule 6), and the
diagnostic rows named in the task (under-500-kbit/s stalls vs the dash.js rules, 6.6-20 Mbit/s volatile bitrate vs Fugu, normal segments 1-4).

  python3 tools2/summ.py RUNDIR CFG HALF [--json OUT]
"""
import glob, json, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, "/home/user/r20_work/cand20/tools")
import crit  # noqa: E402

SIM = "/home/user/desc_work/sim"
R15 = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
FEAT = json.load(open("/home/user/r20_work/headroom/out/trace_features.json"))
LAD = [145, 365, 730, 1100, 2000, 3000, 4500, 6000]
R20B = {"A": {"qoe": 8.25, "share": -0.26}, "B": {"qoe": 7.79, "share": 0.82}}


def rows(spec, want):
    out = {}
    for part in spec.split(","):
        for f in sorted(glob.glob(part)):
            for line in open(f):
                r = json.loads(line)
                if r["i"] in want:
                    out[r["i"]] = r
    return out


def diag(cand, want):
    arms = {"cand": cand, "r19n": rows(f"{SIM}/r19n.s*of4.jsonl", want), "r15": rows(f"{SIM}/{R15}.s*of4.jsonl", want),
            "thr": rows(f"{SIM}/dashjs_throughput.s*of4.jsonl", want), "bola": rows(f"{SIM}/dashjs_bola.s*of4.jsonl", want),
            "rmpc": rows(f"{SIM}/released_robustmpc.s*of4.jsonl", want), "fugu": rows(f"{SIM}/released_fugu.s*of4.jsonl", want)}
    ids = sorted(want)
    slow = [i for i in ids if cand[i]["stratum"] == "slow"]
    norm = [i for i in ids if cand[i]["stratum"] == "normal"]
    cap = {i: FEAT[str(i)]["mean"] for i in ids}
    out = {}
    lo = [i for i in slow if cap[i] < 500]
    out["slow_cap_lt500"] = {"n": len(lo), **{a: {"stall_s": float(np.mean([R[i]["m"]["stall_duration_s"] for i in lo])),
                                                  "stalls": float(np.mean([R[i]["m"]["stall_count"] for i in lo])),
                                                  "any_stall": float(np.mean([R[i]["m"]["stall_count"] > 0 for i in lo])),
                                                  "vmaf": float(np.mean([R[i]["m"]["vmaf_mean"] for i in lo])),
                                                  "vmaf_p5": float(np.mean([R[i]["m"]["vmaf_p5"] for i in lo]))} for a, R in arms.items()}}
    hc = [i for i in slow if 6600 <= cap[i] < 20000]
    med = float(np.median([FEAT[str(i)]["cv"] for i in hc]))
    hv = [i for i in hc if FEAT[str(i)]["cv"] > med]
    out["slow_6.6-20_volatile"] = {"n": len(hv), "cv_median_cut": med,
                                   **{a: {"kbps": float(np.mean([R[i]["m"]["delivered_bitrate_kbps"] for i in hv])),
                                          "stall_s": float(np.mean([R[i]["m"]["stall_duration_s"] for i in hv])),
                                          "any_stall": float(np.mean([R[i]["m"]["stall_count"] > 0 for i in hv])),
                                          "vmaf": float(np.mean([R[i]["m"]["vmaf_mean"] for i in hv])),
                                          "yin_qoe": float(np.mean([R[i]["m"]["yin_qoe_bitrate"] for i in hv]))} for a, R in arms.items()}}
    seg = {}
    for a, R in arms.items():
        x = np.array([[LAD[c[-1][0]] for c in R[i]["st"]["copies"][1:5]] for i in norm], float)
        f1 = float(np.mean([R[i]["st"]["copies"][1][0][0] for i in norm]))
        seg[a] = {"seg1_4_kbps": x.mean(0).round(1).tolist(), "seg1_4_mean_kbps": float(x.mean()), "seg1_first_request_rung": f1}
    out["normal_segments_1_4"] = {"n": len(norm), **seg}
    return out


def main():
    d, cfg, half = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    sc, tl = crit.load(d)
    L = crit.lines_42(sc, tl)
    s = lambda n: crit.P(sc, "slow", n)
    qoe, share, stalls = s("yin_qoe")["rel_pct"], 100 * s("any_stall")["diff"], s("stall_count")["diff"]
    ref = R20B[half]
    res = {"cfg": cfg, "half": half, "lines": L, "all_42": all(x["pass"] for x in L), "n_fail_42": sum(not x["pass"] for x in L),
           "fails_42": [x["line"] + ": " + x["value"] for x in L if not x["pass"]],
           "slow_qoe_pct": qoe, "slow_qoe_se": tl["strata"]["slow"]["metrics"]["yin_qoe"]["se"], "slow_share_pt": share, "slow_stalls": stalls}
    if half == "A":  # RUNS2.md amendment: half-A p99 stall line read against R20b's half-A p99 (18.469 s)
        for x in L:
            if x["line"].startswith("p99 stall time"):
                c = sc["tails"]["slow"][sc["candidate"]]["stall_s p99"]
                x["line"] = "p99 stall time <= R20b's half-A p99 18.469 s (amended half-A form)"
                x["pass"] = bool(c <= 18.469 + 1e-9)
        res["all_42"] = all(x["pass"] for x in L)
        res["n_fail_42"] = sum(not x["pass"] for x in L)
        res["fails_42"] = [x["line"] + ": " + x["value"] for x in L if not x["pass"]]
        qoe = round(qoe, 2)
        res["E1"] = share <= 0 and stalls <= 0
        res["E2"] = qoe >= ref["qoe"] or (qoe >= ref["qoe"] - 0.5 and share <= ref["share"] - 0.5)
        res["eligible"] = res["all_42"] and res["E1"] and res["E2"]
        res["eligible_fallback_noE1"] = res["all_42"] and res["E2"]
    else:
        res["new_line"] = qoe >= ref["qoe"] or (qoe >= ref["qoe"] - 0.5 and share <= ref["share"] - 0.5)
    cand = rows(str(d / f"{cfg}.jsonl"), set(range(6000)))
    cand = {i: r for i, r in cand.items() if i % 2 == (0 if half == "A" else 1)}
    res["diag"] = diag(cand, set(cand))
    if "--json" in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
    print(f"{cfg} half {half}: 4.2 {'ALL PASS' if res['all_42'] else 'FAIL x' + str(res['n_fail_42'])}; slow QoE {qoe:+.2f}% (se {res['slow_qoe_se']:.2f} abs), "
          f"share {share:+.2f} pt, stalls {stalls:+.3f}" + (f"; E1 {res['E1']} E2 {res['E2']} eligible {res['eligible']}" if half == "A" else f"; new line {res['new_line']}"))
    for f in res["fails_42"]:
        print("   FAIL", f)
    dg = res["diag"]
    print("   <500 kbit/s n=%d: stalls/session " % dg["slow_cap_lt500"]["n"] + ", ".join(f"{a} {v['stalls']:.2f}" for a, v in dg["slow_cap_lt500"].items() if a != "n"))
    print("   6.6-20 volatile n=%d: kbps " % dg["slow_6.6-20_volatile"]["n"] + ", ".join(f"{a} {v['kbps']:.0f}" for a, v in dg["slow_6.6-20_volatile"].items() if isinstance(v, dict)))
    print("   normal seg1-4 mean kbps: " + ", ".join(f"{a} {v['seg1_4_mean_kbps']:.0f}" for a, v in dg["normal_segments_1_4"].items() if isinstance(v, dict)))


if __name__ == "__main__":
    main()
