#!/usr/bin/env python3
"""Scopus Ф8 — score advanced_improved vs advanced_full vs pensieve_trained on
IDENTICAL (scenario,seed) cells, using the COMMITTED linear-QoE scorer
(scripts/score_linear_qoe.py :: linear_qoe), and apply the honest HARD GATE.

Reads result JSONs from a scoring dir that holds all three algos' cells. Emits a
per-scenario table (mean over seeds) + per-seed easy-tier detail + gate verdict.

Usage:
  .venv-ml/bin/python3 _work/scopus/improve/analyze_improve.py <scoring_dir> \
       [--json out.json] [--md out.md]
"""
import json, glob, os, sys, argparse, statistics, importlib.util
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
_spec = importlib.util.spec_from_file_location(
    "scl", os.path.join(ROOT, "scripts", "score_linear_qoe.py"))
scl = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(scl)
linear_qoe = scl.linear_qoe                       # authoritative committed formula
MU_P, MU_S = 16.0, 4.3

IMPROVED, FULL, PENS = "advanced_improved", "advanced_full", "pensieve_trained"
ALGOS = [IMPROVED, FULL, PENS]

EASY = ["office_wifi_easy", "stable_wifi_easy"]
CLIFF_WINS = ["dsl_crosstalk_retrain", "lte_5g_handover",
              "starlink_obstruction_cluster", "train_tunnel_fades",
              "wifi_roam_congested_ap"]
ALL_PROFILES = EASY + ["fake_recovery_mobile", "home_evening_mild_congestion",
                       "stadium_congestion_collapse"] + CLIFF_WINS


def load(folder):
    """{algo: {profile: {seed: metricdict}}} from result JSONs."""
    out = {a: defaultdict(dict) for a in ALGOS}
    for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        m = d.get("metadata", {}); s = d.get("summary", {}); res = d.get("results")
        algo = m.get("algo") or m.get("algorithm")
        prof = m.get("profile"); seed = m.get("seed")
        if algo not in ALGOS or not prof or not res:
            continue
        stall = s.get("stall_seconds", 0) or 0
        out[algo][prof][seed] = {
            "qp": linear_qoe(res, stall, MU_P),
            "qs": linear_qoe(res, stall, MU_S),
            "stall": stall,
            "events": s.get("total_stalls", 0) or 0,
            "mbps": (s.get("mean_bitrate", 0) or 0) / 1000.0,
            "buf_below3_pct": s.get("percent_time_buffer_below_3s"),
        }
    return out


def cellmean(d, algo, prof, key):
    rows = d[algo][prof].values()
    vals = [r[key] for r in rows if r.get(key) is not None]
    return statistics.mean(vals) if vals else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scoring_dir")
    ap.add_argument("--json", default="")
    ap.add_argument("--md", default="")
    a = ap.parse_args()
    d = load(a.scoring_dir)

    seeds = sorted({s for prof in d[IMPROVED].values() for s in prof})
    lines = []
    def P(x=""):
        print(x); lines.append(x)

    P(f"Scopus Ф8 improvement scoring   source: {a.scoring_dir}")
    P(f"seeds present (advanced_improved): {seeds}")
    P(f"committed metric: linear_qoe, mu_primary={MU_P}, mu_sens={MU_S}\n")

    # ---- per-scenario table (mean over seeds), mu=R_max ----
    hdr = f"{'scenario':<32}{'tier':<7}" + \
          f"{'impV_QoE':>9}{'full_QoE':>9}{'pens_QoE':>9}" + \
          f"{'impV-pens':>10}{'impV-full':>10}" + \
          f"{'impV_st':>8}{'pens_st':>8}{'impV_mb':>8}{'full_mb':>8}{'pens_mb':>8}"
    P(hdr); P("-" * len(hdr))
    def tier(p):
        return "easy" if p in EASY else ("cliff" if p in CLIFF_WINS else "other")
    agg = {a_: {"qp": 0.0, "qs": 0.0, "stall": 0.0, "n": 0} for a_ in ALGOS}
    rows_json = []
    for p in ALL_PROFILES:
        iv = cellmean(d, IMPROVED, p, "qp"); fv = cellmean(d, FULL, p, "qp"); pv = cellmean(d, PENS, p, "qp")
        ivs = cellmean(d, IMPROVED, p, "qs"); fvs = cellmean(d, FULL, p, "qs"); pvs = cellmean(d, PENS, p, "qs")
        ist = cellmean(d, IMPROVED, p, "stall"); pst = cellmean(d, PENS, p, "stall"); fst = cellmean(d, FULL, p, "stall")
        imb = cellmean(d, IMPROVED, p, "mbps"); fmb = cellmean(d, FULL, p, "mbps"); pmb = cellmean(d, PENS, p, "mbps")
        def f(x, w=9, dec=2): return (f"{x:>{w}.{dec}f}" if x is not None else f"{'--':>{w}}")
        dvp = (iv - pv) if (iv is not None and pv is not None) else None
        dvf = (iv - fv) if (iv is not None and fv is not None) else None
        P(f"{p:<32}{tier(p):<7}{f(iv)}{f(fv)}{f(pv)}{f(dvp,10)}{f(dvf,10)}{f(ist,8)}{f(pst,8)}{f(imb,8)}{f(fmb,8)}{f(pmb,8)}")
        rows_json.append({"scenario": p, "tier": tier(p),
                          "improved": {"qoe_p": iv, "qoe_s": ivs, "stall": ist, "mbps": imb},
                          "full": {"qoe_p": fv, "qoe_s": fvs, "stall": fst, "mbps": fmb},
                          "pensieve": {"qoe_p": pv, "qoe_s": pvs, "stall": pst, "mbps": pmb},
                          "improved_minus_pens": dvp, "improved_minus_full": dvf})
        for a_, qp_, qs_, st_ in ((IMPROVED, iv, ivs, ist), (FULL, fv, fvs, fst), (PENS, pv, pvs, pst)):
            if qp_ is not None:
                agg[a_]["qp"] += qp_; agg[a_]["qs"] += qs_; agg[a_]["stall"] += (st_ or 0); agg[a_]["n"] += 1

    # ---- aggregate (mean per scenario, matching diagnosis convention) ----
    P("")
    n = agg[IMPROVED]["n"]
    def aggmean(a_, k): return agg[a_][k] / agg[a_]["n"] if agg[a_]["n"] else None
    P(f"AGGREGATE over {n} scenarios (mean per-scenario QoE):")
    P(f"  advanced_improved : mu=R_max {aggmean(IMPROVED,'qp'):.3f}  | mu=4.3 {aggmean(IMPROVED,'qs'):.3f}  | total stall {agg[IMPROVED]['stall']:.2f}s")
    P(f"  advanced_full     : mu=R_max {aggmean(FULL,'qp'):.3f}  | mu=4.3 {aggmean(FULL,'qs'):.3f}  | total stall {agg[FULL]['stall']:.2f}s")
    P(f"  pensieve_trained  : mu=R_max {aggmean(PENS,'qp'):.3f}  | mu=4.3 {aggmean(PENS,'qs'):.3f}  | total stall {agg[PENS]['stall']:.2f}s")
    aggr = {a_: {"qoe_p_mean": aggmean(a_, "qp"), "qoe_s_mean": aggmean(a_, "qs"),
                 "total_stall_s": round(agg[a_]["stall"], 3), "n": agg[a_]["n"]} for a_ in ALGOS}

    # ---- HARD GATE ----
    P("\n" + "=" * 70)
    P("HARD GATE (honest accept/reject)")
    P("=" * 70)
    verdict = {}

    # (a) easy tier QoE ~15-16 on ALL 8 seeds (per seed, per easy trace)
    P("\n(a) easy tier QoE climbs to ~15-16 on ALL seeds (per easy trace, per seed):")
    a_ok = True; a_detail = []
    for p in EASY:
        for s in seeds:
            r = d[IMPROVED][p].get(s)
            q = r["qp"] if r else None
            ok = (q is not None and q >= 15.0)
            a_ok = a_ok and ok
            a_detail.append({"scenario": p, "seed": s, "qoe_p": q, "ok": ok})
            flag = "OK " if ok else "FAIL"
            P(f"    [{flag}] {p:<20} seed{s:<3} QoE={q if q is None else round(q,2)} (>=15.0)")
    verdict["a_easy_qoe_15plus"] = {"pass": a_ok, "detail": a_detail}

    # (b) total stall on both easy < 0.5s across ALL 8 seeds
    P("\n(b) total stall on both easy traces < 0.5s across ALL seeds:")
    b_ok = True; b_detail = []
    for p in EASY:
        for s in seeds:
            r = d[IMPROVED][p].get(s)
            st = r["stall"] if r else None
            ok = (st is not None and st < 0.5)
            b_ok = b_ok and ok
            b_detail.append({"scenario": p, "seed": s, "stall": st, "ok": ok})
            if not ok:
                P(f"    [FAIL] {p:<20} seed{s:<3} stall={st}s (>=0.5)")
    P(f"    -> {'all < 0.5s' if b_ok else 'STALL REGRESSION detected'}")
    verdict["b_easy_stall_under_0p5"] = {"pass": b_ok, "detail": b_detail}

    # (c) 5 cliff wins preserved vs Pensieve, no stall regression vs advanced_full
    P("\n(c) 5 telemetry-visible cliff wins preserved vs Pensieve (QoE) + no stall regression vs advanced_full:")
    c_ok = True; c_detail = []
    for p in CLIFF_WINS:
        iv = cellmean(d, IMPROVED, p, "qp"); pv = cellmean(d, PENS, p, "qp")
        ist = cellmean(d, IMPROVED, p, "stall"); fst = cellmean(d, FULL, p, "stall")
        win = (iv is not None and pv is not None and iv >= pv)
        no_reg = (ist is not None and fst is not None and ist <= fst + 0.5)  # 0.5s tolerance
        ok = win and no_reg
        c_ok = c_ok and ok
        c_detail.append({"scenario": p, "improved_qoe": iv, "pens_qoe": pv,
                         "improved_stall": ist, "full_stall": fst, "win_vs_pens": win, "no_stall_reg": no_reg})
        P(f"    [{'OK ' if ok else 'FAIL'}] {p:<30} impV={None if iv is None else round(iv,2)} vs pens={None if pv is None else round(pv,2)} "
          f"(win={win}) stall impV={None if ist is None else round(ist,2)} full={None if fst is None else round(fst,2)} (no_reg={no_reg})")
    verdict["c_cliff_wins_preserved"] = {"pass": c_ok, "detail": c_detail}

    # (d) aggregate improved QoE > Pensieve at mu=R_max
    P("\n(d) aggregate advanced_improved QoE > Pensieve aggregate QoE at mu=R_max:")
    di = aggmean(IMPROVED, "qp"); dp = aggmean(PENS, "qp")
    d_ok = (di is not None and dp is not None and di > dp)
    P(f"    advanced_improved {di:.3f}  {'>' if d_ok else '<='}  pensieve {dp:.3f}   margin {di-dp:+.3f}")
    verdict["d_aggregate_beats_pensieve"] = {"pass": d_ok, "improved": di, "pensieve": dp, "margin": di - dp}

    allpass = a_ok and b_ok and c_ok and d_ok
    P("\n" + "=" * 70)
    P(f"VERDICT: {'ACCEPT' if allpass else 'REJECT'}   "
      f"(a={'P' if a_ok else 'F'} b={'P' if b_ok else 'F'} c={'P' if c_ok else 'F'} d={'P' if d_ok else 'F'})")
    P("=" * 70)

    report = {"source": os.path.abspath(a.scoring_dir), "seeds": seeds,
              "mu_primary": MU_P, "mu_sens": MU_S,
              "scenarios": rows_json, "aggregate": aggr,
              "gate": verdict, "accept": allpass}
    if a.json:
        json.dump(report, open(a.json, "w"), indent=2, default=lambda o: None)
        P(f"\nwritten {a.json}")
    if a.md:
        open(a.md, "w").write("\n".join(lines) + "\n")
        P(f"written {a.md}")


if __name__ == "__main__":
    main()
