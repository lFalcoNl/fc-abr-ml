"""R16-V2 T3 comparison against W1 (claude/r14-w1 ff0c5b94) under the tolerance registered in CHECKS2.md 8afc18b6."""
import json
from pathlib import Path
W1 = Path("w1"); M = json.load(open("out/v2_result.json")); V = json.load(open(W1 / "verdict.json"))
bad = []; rep = {}
def chk(name, ok, detail): rep[name] = {"ok": bool(ok), "detail": detail}; (None if ok else bad.append(name))
# 1. presence / source / status, and 2. per-window values
for kind in ("primary", "secondary"):
    mine = {r["id"]: r for r in json.load(open(f"out/windows_{kind}.json"))}; w1 = {r["i"]: r for r in json.load(open(W1 / f"{kind}__windows.json"))}
    chk(f"{kind}_window_ids", set(mine) == set(w1), (len(mine), len(w1)))
    src_bad = [i for i in mine if mine[i]["src"] != w1[i]["source"].replace("claude/r14-w1-", "")]; chk(f"{kind}_source", not src_bad, len(src_bad))
    reas = [i for i in mine if mine[i]["reassigned"] != w1[i]["reassigned"]]; chk(f"{kind}_reassigned_flag", not reas, len(reas))
    st_bad = []; dr = dv = 0.0; fr_bad = []
    for i in mine:
        for a, v in mine[i]["arms"].items():
            o = w1[i]["arms"][a]; s1 = "ok" if v["st"] == "ok" else v["st"]
            if s1 != o["status"]: st_bad.append((i, a, s1, o["status"])); continue
            if s1 == "ok": dr = max(dr, abs(v["reb"] - o["rebuffer_ratio"])); dv = max(dv, abs(v["vmaf"] - o["vmaf_mean"]))
        if mine[i]["ml_fr_mismatch"] != w1[i]["first_rung_mismatch"]: fr_bad.append(i)
    chk(f"{kind}_arm_status", not st_bad, st_bad[:5]); chk(f"{kind}_first_rung_flag", not fr_bad, len(fr_bad))
    chk(f"{kind}_per_window_rebuffer_le_1e-6", dr <= 1e-6, dr); chk(f"{kind}_per_window_vmaf_le_1e-4", dv <= 1e-4, dv)
# 3/4. pooled values and CIs, 5. decisions
mm = M["main"]; wm = V["main_imputed"]
for L in ("c1a", "c1b", "c2a", "c4"):
    a, b = mm[L]["a"], wm[L]["a_cand_minus_r15_rebuffer"]
    chk(f"{L}_a_mean", abs(a["mean"] - b["mean"]) <= 1e-6, a["mean"] - b["mean"]); chk(f"{L}_a_n", a["n"] == b["n"], (a["n"], b["n"]))
    chk(f"{L}_a_ci95_le_1e-9", max(abs(x - y) for x, y in zip(a["ci95"], b["ci95"])) <= 1e-9, [x - y for x, y in zip(a["ci95"], b["ci95"])])
    chk(f"{L}_b_vmaf", abs(mm[L]["b_vmaf"]["mean"] - wm[L]["b_vmaf_cand_minus_r15"]["mean"]) <= 1e-4, mm[L]["b_vmaf"]["mean"] - wm[L]["b_vmaf_cand_minus_r15"]["mean"])
    chk(f"{L}_b_vmaf_ci95_le_1e-9", max(abs(x - y) for x, y in zip(mm[L]["b_vmaf"]["ci95"], wm[L]["b_vmaf_cand_minus_r15"]["ci95"])) <= 1e-9, None)
    chk(f"{L}_c", abs(mm[L]["c"] - wm[L]["c_point"]) <= 1e-6 and mm[L]["c_n"] == wm[L]["c_triple_n"], (mm[L]["c"] - wm[L]["c_point"], mm[L]["c_n"], wm[L]["c_triple_n"]))
    chk(f"{L}_d", abs(mm[L]["d"] - wm[L]["d_secondary_halfB_point"]) <= 1e-6, mm[L]["d"] - wm[L]["d_secondary_halfB_point"])
    r1 = mm[L]["rules"]; r2 = wm[L]["rules"]
    chk(f"{L}_rules", all(r1[k] == r2[k] for k in r1), (r1, r2)); chk(f"{L}_pass", mm[L]["pass"] == wm[L]["pass"], (mm[L]["pass"], wm[L]["pass"]))
for k, v in M["sensitivities"].items():
    wk = {"complete_case": "complete_case", "excluding_reassigned": "excluding_reassigned_slices", "keep_ml_first_rung_mismatch": "keep_ml_first_rung_mismatch_windows"}[k]
    chk(f"sens_{k}", all(v[L] == V["sensitivities"][wk][L] for L in v), (v, V["sensitivities"][wk]))
chk("fragile", M["fragile"] == [x for x in V["fragile_flag_candidates"] if x in ("c1a", "c2a")], (M["fragile"], V["fragile_flag_candidates"]))
chk("arm_failures", all(V["arm_failures_primary"][a] == 0 for a in V["arm_failures_primary"]), V["arm_failures_primary"])
wa = V["strict_slow_ML_minus_Thr_and_required_N"]
for L in ("r15", "c1a", "c1b", "c2a", "c4"):
    e1, e2 = M["advancement"][L]["ml_minus_thr_strict"], wa[L]["ml_minus_thr"]
    chk(f"adv_{L}_mean", abs(e1["mean"] - e2["mean"]) <= 1e-6 and e1["n"] == e2["n"], e1["mean"] - e2["mean"])
    chk(f"adv_{L}_ub80_se", abs(e1["ub80"] - e2["ub80"]) <= 1e-9 and abs(e1["se_boot"] - e2["se_boot"]) <= 1e-9, (e1["ub80"] - e2["ub80"], e1["se_boot"] - e2["se_boot"]))
    n1, n2 = M["advancement"][L]["N_req_binding"], wa[L]["required_N_90pct_power_z2.5"]
    chk(f"adv_{L}_Nreq", (n1 is None and n2 is None) or abs(n1 - n2) <= max(5, 0.01 * n2), (n1, n2))
    chk(f"adv_{L}_ok", M["advancement"][L]["advance_ok"] == wa[L]["advance_ok"], None)
chk("winner", M["winner"] == V["winner"], (M["winner"], V["winner"])); chk("advance", M["advance"] == V["advance"], (M["advance"], V["advance"]))
chk("secondary_complete", V["secondary_incomplete"] is False, V["secondary_incomplete"])
# borderline: any registered statistic within MC/rounding of its threshold
border = []
for L in ("c1a", "c2a"):
    a = mm[L]["a"]; hw = (a["ci95"][1] - a["ci95"][0]) / 2
    if abs(a["ci95"][1]) <= 0.10 * hw: border.append((L, "a upper CI near 0", a["ci95"][1]))
    if abs(mm[L]["b_vmaf"]["mean"] + 0.1) < 0.005: border.append((L, "b near -0.1"))
    for k in ("c", "d"):
        if abs(mm[L][k]) < 1e-5: border.append((L, k, mm[L][k]))
rep["_borderline"] = border
json.dump(rep, open("out/compare_w1.json", "w"), indent=1, default=str)
print("checks", len([k for k in rep if not k.startswith("_")]), "failed", bad); print("borderline", border)
