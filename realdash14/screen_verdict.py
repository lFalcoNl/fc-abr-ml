#!/usr/bin/env python3
"""R16 browser screen rules (DECISIONS 14:40Z, 14:50Z, 17:50Z A2-A5, A9), on the windows.json of screen_report.py:
    python realdash14/screen_verdict.py PRIMARY_DIR [SECONDARY_DIR] [--desc c4] [--groups-primary F] [--groups-secondary F] [--B 4000] [--out FILE]
Inputs are refused unless provenance.json says verdict_input == OK (no unclassified/identity/row_sha256 problem, no HARNESS failure awaiting re-play) and the window counts are 610 / 200
(half-B n = 99). ARM failures (playback started but did not finish, torn logs) are IMPUTED with the window's worst rebuffer ratio / worst VMAF over all 7 arms; windows with a persisting
HARNESS failure or a first-rung mismatch are left out; the complete-case result (no imputation) is a sensitivity. Bootstrap: recording-clustered, B=4000, seed 16.
PASS needs (a) pooled primary candidate-R15 rebuffer 95% CI < 0, (b) VMAF loss vs R15 <= 0.1 (point), (c) candidate-Thr not worse than R15-Thr on the triple-complete set (point), (d) secondary half-B
candidate-R15 rebuffer point <= 0 (secondary missing/incomplete = incomplete, not a fail), AND ARM-failure count on PRIMARY <= R15's. Selection: largest pooled primary gain among passers outside DESC
(DESC = {c1b} plus the override, default c4 until the coordinator clears W3's C4 kill check). ADVANCE also needs, on strict-slow primary windows (416): the selected candidate's ML-Thr point < 0 and
required N <= 1200, BINDING N_req = N_obs x ((2.5 + 1.2816) x SE_boot / |ub80|)^2 (DECISIONS 17:59Z), SE_boot = SD of the recording-clustered bootstrap distribution of the strict-slow ML-Thr difference, N_obs = strict-slow windows used, ub80 = one-sided 80th percentile (less favourable end; ML-Thr < 0 = better); ub80 >= 0 means no advance. The per-window-SD formula is kept as a DESCRIPTIVE number only. Sensitivities: complete-case,
excluding the reassigned (screenR) slices (any flip of pass/fail flags the verdict 'fragile'), by play position tercile, by source (rp_218 / w4dev_392) with a heterogeneity line."""
import argparse, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
LABELS = ["r15", "c1a", "c1b", "c2a", "c4"]; CANDS = ["c1a", "c1b", "c2a", "c4"]; THR, BOLA = "dashjs_throughput", "dashjs_bola"
ZA, ZB = 2.5, 1.2816


def load(d, expect):
    d = Path(d); prov = json.loads((d / "provenance.json").read_text()); W = json.loads((d / "windows.json").read_text())
    if prov["verdict_input"] != "OK": raise SystemExit(f"REFUSED: {d} provenance verdict_input = {prov['verdict_input']} {prov.get('refusal_reasons')}")
    if len(W) != expect: raise SystemExit(f"REFUSED: {len(W)} windows, expected {expect}")
    nm = sum(1 for r in W if r["first_rung_mismatch"])
    if nm > 0.02 * len(W): raise SystemExit(f"REFUSED: {nm} of {len(W)} windows have an ML first-rung mismatch (> 2%)")
    return prov, W


def values(W, imputed, keep_mm=False):
    """per window: {arm: (rebuffer, vmaf, kind)} kind in ok / imputed / None (excluded for this pair)."""
    out = {}
    for r in W:
        if r["first_rung_mismatch"] and not keep_mm: continue
        ok = {k: v for k, v in r["arms"].items() if v["status"] == "ok"}
        worst_r = max(v["rebuffer_ratio"] for v in ok.values()) if ok else None; worst_v = min(v["vmaf_mean"] for v in ok.values()) if ok else None
        e = {}
        for k, v in r["arms"].items():
            if v["status"] == "ok": e[k] = (v["rebuffer_ratio"], v["vmaf_mean"], "ok")
            elif v["status"] == "ARM_FAIL" and imputed and ok: e[k] = (worst_r, worst_v, "imputed")
            else: e[k] = None
        out[r["i"]] = e
    return out


def boot(x, rec, B=4000, seed=16, q=None):
    x = np.asarray(x, float); recs = sorted(set(rec)); ix = {r: [k for k, y in enumerate(rec) if y == r] for r in recs}
    rng = np.random.default_rng(seed); n = len(recs); bs = np.empty(B)
    for b in range(B):
        sel = [k for p in rng.integers(0, n, n) for k in ix[recs[p]]]; bs[b] = x[sel].mean()
    sd = bs.std(); m = float(x.mean())
    return {"n": len(x), "se_boot": float(sd), "mean": m, "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], "z": float(m / sd) if sd > 0 else None, "ub80": float(np.percentile(bs, 80)), "sd_window": float(x.std(ddof=1)) if len(x) > 1 else None}


def pair(V, rec, ids, a, b, metric=0, B=4000, need_ok=False):
    sel = [i for i in ids if i in V and V[i].get(a) and V[i].get(b) and (not need_ok or (V[i][a][2] == "ok" and V[i][b][2] == "ok"))]
    if len(sel) < 3: return {"n": len(sel)}
    return boot([V[i][a][metric] - V[i][b][metric] for i in sel], [rec[i] for i in sel], B)


def rules(Wp, ids, groups, Vi, Vc, rec, arm_fail_unused, sec, B):
    res = {}; arm_fail = arm_fail_counts(Wp, ids)
    for L in CANDS:
        a = pair(Vi, rec, ids, L, "r15", 0, B); b = pair(Vi, rec, ids, L, "r15", 1, B)
        tri = [i for i in ids if i in Vi and all(Vi[i].get(k) for k in (L, "r15", THR))]                       # A4(c): the same A2-imputed data as (a)/(b), on windows where all three have a value
        c = float(np.mean([(Vi[i][L][0] - Vi[i][THR][0]) - (Vi[i]["r15"][0] - Vi[i][THR][0]) for i in tri])) if tri else None
        tri_c = [i for i in ids if i in Vc and all(Vc[i].get(k) for k in (L, "r15", THR))]
        c_nonimp = float(np.mean([Vc[i][L][0] - Vc[i]["r15"][0] for i in tri_c])) if tri_c else None             # sensitivity only
        d = None if sec is None else sec.get(L)
        ok = {"a": bool(a.get("ci95") and a["ci95"][1] < 0), "b": bool(b.get("mean") is not None and b["mean"] >= -0.1), "c": bool(c is not None and c <= 0),
              "d": None if d is None else bool(d <= 0), "arm_fail_le_r15": arm_fail[L] <= arm_fail["r15"]}
        res[L] = {"a_cand_minus_r15_rebuffer": a, "b_vmaf_cand_minus_r15": b, "c_triple_n": len(tri), "c_point": c, "c_point_nonimputed_sensitivity": c_nonimp, "d_secondary_halfB_point": d, "rules": ok,
                  "pass": all(v is not False for v in ok.values()) and ok["d"] is not None}
    return res


def arm_fail_counts(W, ids):
    S = set(ids)
    return {k: sum(1 for r in W if r["i"] in S and r["arms"][k]["status"] == "ARM_FAIL") for k in LABELS + [THR, BOLA]}


def sha(p):
    import hashlib
    return hashlib.sha256(Path(p).read_bytes()).hexdigest() if p and Path(p).exists() else None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("primary"); ap.add_argument("secondary", nargs="?"); ap.add_argument("--desc", default="c4"); ap.add_argument("--B", type=int, default=4000)
    ap.add_argument("--groups-primary", default=str(ROOT / "realdash14/lists/screen_primary_groups.json")); ap.add_argument("--groups-secondary", default=str(ROOT / "realdash14/lists/screen200_groups.json")); ap.add_argument("--out", default=""); ap.add_argument("--sim", default="", help="sim_prepare.py output (descriptive rho)"); ap.add_argument("--earlier-r15", default="", help="calib300 browser.scored.jsonl (descriptive R15-vs-R15 spread)")
    a = ap.parse_args(); DESC = {"c1b"} | set(x for x in a.desc.split(",") if x); B = a.B
    pprov, Wp = load(a.primary, 610); G = json.loads(Path(a.groups_primary).read_text())
    rec = {r["i"]: r["recording"] for r in Wp}; ids = [r["i"] for r in Wp]
    # primary arm-failure counts
    arm_fail = {k: sum(1 for r in Wp if r["arms"][k]["status"] == "ARM_FAIL") for k in LABELS + [THR, BOLA]}
    hz = {"harness_failures_persisting": sum(1 for r in Wp for v in r["arms"].values() if v["status"] in ("HARNESS_PERSIST", "HARNESS_FINAL", "HARNESS_FAIL"))}
    sec_pt = None; sec_info = {"status": "missing"}
    if a.secondary:
        sprov, Ws = load(a.secondary, 200); GS = json.loads(Path(a.groups_secondary).read_text()); hb = set(GS["halfB"]); assert len(hb) == 99, f"half-B n = {len(hb)}, expected 99"
        Vs = values(Ws, True); recs = {r["i"]: r["recording"] for r in Ws}
        sec_pt = {L: (pair(Vs, recs, [i for i in hb if i in Vs], L, "r15", 0, B).get("mean")) for L in CANDS}; sec_info = {"status": "ok", "halfB_n_ids": len(hb), "halfB_windows_used": len([i for i in hb if i in Vs])}
        sec_pt = {L: v for L, v in sec_pt.items() if v is not None} or None
        sec_pt = None if sec_pt is None else {**{L: None for L in CANDS}, **sec_pt}
        if sec_pt is not None and any(v is None for v in sec_pt.values()): sec_pt = None
    Vi, Vc = values(Wp, True), values(Wp, False)
    main_r = rules(Wp, ids, G, Vi, Vc, rec, arm_fail, sec_pt, B)
    cc_r = rules(Wp, ids, G, Vc, Vc, rec, arm_fail, sec_pt, B)
    ex_ids = [r["i"] for r in Wp if not r["reassigned"]]; ex_r = rules(Wp, ex_ids, G, Vi, Vc, rec, arm_fail, sec_pt, B)
    allarm_ids = [r["i"] for r in Wp if not r.get("first_rung_mismatch_all_arms")]; al_r = rules(Wp, allarm_ids, G, Vi, Vc, rec, arm_fail, sec_pt, B)
    Vik, Vck = values(Wp, True, True), values(Wp, False, True); km_r = rules(Wp, ids, G, Vik, Vck, rec, arm_fail, sec_pt, B)
    sens = {"keep_ml_first_rung_mismatch_windows": {L: km_r[L]["pass"] for L in CANDS}, "drop_all_arm_first_rung_mismatch": {L: al_r[L]["pass"] for L in CANDS}, "n_after_all_arm_drop": len(allarm_ids), "complete_case": {L: cc_r[L]["pass"] for L in CANDS}, "excluding_reassigned_slices": {L: ex_r[L]["pass"] for L in CANDS}, "n_after_exclusion": len(ex_ids)}
    fragile = [L for L in CANDS if main_r[L]["pass"] != ex_r[L]["pass"]]
    tips = {"primary": pprov.get("tips"), "secondary": (sprov.get("tips") if a.secondary else None)}
    import collections
    t_first = {r["i"]: min([v["ts"] for v in r["arms"].values() if v.get("ts")] or [float("inf")]) for r in Wp}              # play position from session timestamps (earliest arm start of the window)
    by_slice = collections.defaultdict(list)
    for r in Wp: by_slice[(r["slice"], r["source"])].append(r["i"])
    frac = {}
    for key_, lst in by_slice.items():
        for rank, i in enumerate(sorted(lst, key=lambda i: t_first[i])): frac[i] = rank / max(1, len(lst))
    terc = [[r for r in Wp if frac.get(r["i"], 0) < 1 / 3], [r for r in Wp if 1 / 3 <= frac.get(r["i"], 0) < 2 / 3], [r for r in Wp if frac.get(r["i"], 0) >= 2 / 3]]
    by_pos = {f"pos_t{t + 1}": {L: pair(Vi, rec, [r["i"] for r in rs], L, "r15", 0, B) for L in CANDS} for t, rs in enumerate(terc)}
    srcs = {"rp_218": [r["i"] for r in Wp if r["week"] in ("rp13", "rp9")], "w4dev_392": [r["i"] for r in Wp if r["week"] == "dev4"]}
    by_src = {g: {L: pair(Vi, rec, s, L, "r15", 0, B) for L in CANDS} for g, s in srcs.items()}
    het = {L: (lambda x, y: {"diff": x["mean"] - y["mean"], "z": (x["mean"] - y["mean"]) / np.sqrt(((x["ci95"][1] - x["ci95"][0]) / 3.92) ** 2 + ((y["ci95"][1] - y["ci95"][0]) / 3.92) ** 2)} if x.get("mean") is not None and y.get("mean") is not None else None)(by_src["rp_218"][L], by_src["w4dev_392"][L]) for L in CANDS}
    strict = [i for i in G["strict_slow_all"] if i in Vi]
    adv = {}
    for L in LABELS:
        e = pair(Vi, rec, strict, L, THR, 0, B)
        n_req = n_desc = None
        if e.get("mean") is not None and e["mean"] < 0 and e["ub80"] < 0 and e.get("se_boot"):
            n_req = float(e["n"] * ((ZA + ZB) * e["se_boot"] / abs(e["ub80"])) ** 2)             # BINDING (DECISIONS 17:59Z): N_obs x ((2.5+1.2816) x SE_boot / |ub80|)^2
            if e.get("sd_window"): n_desc = float(((ZA + ZB) * e["sd_window"] / abs(e["ub80"])) ** 2)   # descriptive only: per-window-SD formula
        adv[L] = {"ml_minus_thr": e, "required_N_90pct_power_z2.5": n_req, "required_N_per_window_sd_DESCRIPTIVE": n_desc, "advance_ok": bool(n_req is not None and n_req <= 1200)}
    # descriptive: rho = browser / sim mean rebuffer on strict-slow primary windows, with a recording-clustered bootstrap CI (never a rule)
    rho = {}
    if a.sim:
        simd = json.loads(Path(a.sim).read_text())["rows"]
        for L in LABELS:
            rows_ = {}
            for k_, d_ in simd.items():                      # key on (source list, window id): primary = w1scr (rp13/rp9 ids) + dev4; calib_slow ids collide with w1scr and are never merged in
                if k_ in (f"{L}|w1scr", f"{L}|dev4"): rows_.update({int(i): v for i, v in d_.items()})
            sel = [i for i in strict if Vi.get(i, {}).get(L) and Vi[i][L][2] == "ok" and i in rows_]
            if len(sel) >= 3:
                x = np.array([Vi[i][L][0] for i in sel]); y = np.array([rows_[i] for i in sel]); rc = [rec[i] for i in sel]; recs_ = sorted(set(rc)); ix = {r_: [k for k, z in enumerate(rc) if z == r_] for r_ in recs_}
                rng = np.random.default_rng(16); bs = []
                for _ in range(B):
                    sl_ = [k for p_ in rng.integers(0, len(recs_), len(recs_)) for k in ix[recs_[p_]]]; bs.append(x[sl_].mean() / max(y[sl_].mean(), 1e-12))
                rho[L] = {"n": len(sel), "rho": float(x.mean() / max(y.mean(), 1e-12)), "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]}
    # descriptive: new R15 minus the earlier R15 browser run (calib300) on the secondary windows
    floor = None
    if a.earlier_r15 and a.secondary:
        old = {json.loads(l)["i"]: json.loads(l)["arms"]["ml"]["rebuffer_ratio"] for l in Path(a.earlier_r15).read_text().splitlines() if l.strip()}
        sel = [i for i in Vs if Vs[i].get("r15") and Vs[i]["r15"][2] == "ok" and i in old]
        if len(sel) >= 3: floor = boot([Vs[i]["r15"][0] - old[i] for i in sel], [recs[i] for i in sel], B)
    passers = [L for L in CANDS if main_r[L]["pass"] and L not in DESC]
    winner = min(passers, key=lambda L: main_r[L]["a_cand_minus_r15_rebuffer"]["mean"]) if passers else None
    out = {"primary_provenance_commit": pprov["report_commit"], "tip_map": tips, "desc_only": sorted(DESC), "arm_failures_primary": arm_fail, **hz, "secondary": sec_info, "main_imputed": main_r, "sensitivities": sens, "fragile_flag_candidates": fragile,
           "by_play_position": by_pos, "by_source": by_src, "heterogeneity_rp218_vs_w4dev": het, "strict_slow_ML_minus_Thr_and_required_N": adv, "winner": winner if sec_pt is not None else None, "verdict_commit": __import__("subprocess").run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(), "command": " ".join(sys.argv), "input_hashes": {k_: sha(v_) for k_, v_ in {"primary/windows.json": str(Path(a.primary) / "windows.json"), "primary/provenance.json": str(Path(a.primary) / "provenance.json"), "secondary/windows.json": str(Path(a.secondary) / "windows.json") if a.secondary else None, "secondary/provenance.json": str(Path(a.secondary) / "provenance.json") if a.secondary else None, "groups_primary": a.groups_primary, "groups_secondary": a.groups_secondary, "sim": a.sim or None, "earlier_r15": a.earlier_r15 or None, "screen_verdict.py": str(ROOT / "realdash14/screen_verdict.py")}.items() if v_}, "rho_descriptive_strict_slow": rho, "r15_replay_spread_descriptive": floor,
           "advance": bool(sec_pt is not None and winner and adv[winner]["advance_ok"]), "secondary_incomplete": sec_pt is None}
    if a.out: Path(a.out).write_text(json.dumps(out, indent=1, default=float))
    print("tip map (primary branches read):", {k_.split("r14-w1-")[1]: v_[:8] for k_, v_ in (tips["primary"] or {}).items()}); print("tip map (secondary):", {k_.split("r14-w1-")[1]: v_[:8] for k_, v_ in (tips["secondary"] or {}).items()})
    print("rows with 'produced no result' (per arm / per pass=source kind):", pprov.get("no_result_rows")); print("input hashes: primary windows.json", sha(str(Path(a.primary) / "windows.json"))[:16], "provenance.json", sha(str(Path(a.primary) / "provenance.json"))[:16])
    print("ML first-rung mismatches per arm vs r15 (counted; the MAIN analysis EXCLUDES windows with an ML first-rung mismatch, at most 2%; the keep-mismatches sensitivity keeps them):", pprov.get("ml_first_rung_mismatch_per_arm_vs_r15"), "| all-arm mismatch windows (sensitivity):", pprov.get("first_rung_mismatch_all_arms_windows_sensitivity"))
    print("ARM failures (primary):", arm_fail, hz)
    for L in CANDS:
        r = main_r[L]; tag = "DESCRIPTIVE ONLY" if L in DESC else ("PASS" if r["pass"] else ("INCOMPLETE(d)" if r["rules"]["d"] is None else "FAIL"))
        print(L, tag, "a: %s" % ({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r["a_cand_minus_r15_rebuffer"].items() if k in ("n", "mean", "ci95", "z")}), "b vmaf %s" % r["b_vmaf_cand_minus_r15"].get("mean"), "c %s (n %d)" % (r["c_point"], r["c_triple_n"]), "d %s" % r["d_secondary_halfB_point"], r["rules"])
    print("sensitivities (pass):", sens, "| fragile:", fragile or "no")
    for L in LABELS: print("strict-slow ML-Thr", L, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in adv[L]["ml_minus_thr"].items() if k in ("n", "mean", "z", "ub80")}, "required N (binding, SE_boot)", adv[L]["required_N_90pct_power_z2.5"], "(descriptive per-window-sd N:", adv[L]["required_N_per_window_sd_DESCRIPTIVE"], ")", "advance_ok", adv[L]["advance_ok"])
    print("rho (descriptive, strict-slow):", {k: (v["n"], round(v["rho"], 2), [round(x, 2) for x in v["ci95"]]) for k, v in rho.items()}, "| R15 replay spread:", None if floor is None else (floor["n"], round(floor["mean"], 5), [round(x, 5) for x in floor["ci95"]]))
    if sec_pt is None: print("VERDICT INCOMPLETE: the SECONDARY is missing or incomplete (no winner is declared)")
    else: print("WINNER:", winner, "| ADVANCE:", out["advance"])


if __name__ == "__main__":
    main()
