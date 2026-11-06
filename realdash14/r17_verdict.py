#!/usr/bin/env python3
"""R17 screen verdict (R17_PREREG §4 + the R16 A-rules unchanged: imputation of ARM failures, ARM-fail <= R15, one source per window, identity, first-rung over ML arms, 2% mismatch refusal):
    python realdash14/r17_verdict.py DIR --sim-kill sim_kill.json [--out FILE] [--B 4000]
Bootstrap: recording-clustered, B = 4000, seed 17. A candidate PASSES only if (a) pooled candidate-R15 rebuffer 95% CI < 0, (b) it is not killed by the simulator kill rule (--sim-kill: JSON
{label: {"killed": true|false, ...}} from W3/W6; a missing label refuses), (c) N_req <= 2000 where N_req = N_obs x ((2.5 + 1.2816) x SE_boot / |ub80|)^2 on the candidate's ML-Thr rebuffer effect over the
strict-slow windows used (ub80 = one-sided 80th percentile, the less favourable end; effect >= 0 or ub80 >= 0 = no pass), and its ARM-failure count <= R15's. Selection: the largest pooled gain among passers;
none passes = R17 STOPS NEGATIVE (no confirmation is drawn). Reported, not rules: VMAF, complete-case, excluding reassigned slices (fragile flag), keeping ML first-rung mismatches, per source."""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import screen_verdict as SV  # noqa: E402
SV.boot.__defaults__ = (4000, 17, None)                               # seed 17 for every bootstrap of this verdict
THR = "dashjs_throughput"; ZA, ZB = 2.5, 1.2816


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--sim-kill", required=True); ap.add_argument("--B", type=int, default=4000); ap.add_argument("--out", default=""); ap.add_argument("--expect", type=int, default=416)
    a = ap.parse_args(); B = a.B; d = Path(a.dir)
    prov = json.loads((d / "provenance.json").read_text()); W = json.loads((d / "windows.json").read_text())
    if prov["verdict_input"] != "OK": raise SystemExit(f"REFUSED: provenance verdict_input = {prov['verdict_input']} {prov.get('refusal_reasons')}")
    if len(W) != a.expect: raise SystemExit(f"REFUSED: {len(W)} windows, expected {a.expect}")
    nm = sum(1 for r in W if r["first_rung_mismatch"])
    if nm > 0.02 * len(W): raise SystemExit(f"REFUSED: {nm} of {len(W)} windows have an ML first-rung mismatch (> 2%)")
    labels = [k for k in prov["identity_expected"]]; cands = [k for k in labels if k != "r15"]
    kill = json.loads(Path(a.sim_kill).read_text())
    for L in cands:
        if L not in kill or "killed" not in kill[L]: raise SystemExit(f"REFUSED: sim kill result missing for {L}")
    rec = {r["i"]: r["recording"] for r in W}; ids = [r["i"] for r in W]
    Vi, Vc, Vk = SV.values(W, True), SV.values(W, False), SV.values(W, True, True)
    def af(ids_):
        S = set(ids_); return {k: sum(1 for r in W if r["i"] in S and r["arms"][k]["status"] == "ARM_FAIL") for k in labels + [THR]}
    def rules(ids_, V, Vcomp):
        res = {}; fails = af(ids_)
        for L in cands:
            ra = SV.pair(V, rec, ids_, L, "r15", 0, B); rv = SV.pair(V, rec, ids_, L, "r15", 1, B); et = SV.pair(V, rec, ids_, L, THR, 0, B)
            n_req = None
            if et.get("mean") is not None and et["mean"] < 0 and et["ub80"] < 0 and et.get("se_boot"): n_req = float(et["n"] * ((ZA + ZB) * et["se_boot"] / abs(et["ub80"])) ** 2)
            ok = {"a_ci_below_0": bool(ra.get("ci95") and ra["ci95"][1] < 0), "b_not_killed": not bool(kill[L]["killed"]), "c_Nreq_le_2000": bool(n_req is not None and n_req <= 2000), "arm_fail_le_r15": fails[L] <= fails["r15"]}
            res[L] = {"a_cand_minus_r15_rebuffer": ra, "vmaf_cand_minus_r15_reported": rv, "ml_minus_thr": et, "N_req": n_req, "rules": ok, "pass": all(ok.values()), "arm_failures": fails[L], "r15_arm_failures": fails["r15"]}
        return res
    main_r = rules(ids, Vi, Vc); cc = rules(ids, Vc, Vc); keep = rules(ids, Vk, Vc); ex_ids = [r["i"] for r in W if not r["reassigned"]]; ex = rules(ex_ids, Vi, Vc)
    fragile = [L for L in cands if main_r[L]["pass"] != ex[L]["pass"]]
    by_src = {wk: {L: SV.pair(Vi, rec, [r["i"] for r in W if r["week"] == wk], L, "r15", 0, B) for L in cands} for wk in sorted({r["week"] for r in W})}
    passers = [L for L in cands if main_r[L]["pass"]]; winner = min(passers, key=lambda L: main_r[L]["a_cand_minus_r15_rebuffer"]["mean"]) if passers else None
    out = {"verdict": ("WINNER " + winner) if winner else "R17 STOPS NEGATIVE", "winner": winner, "main_imputed": main_r, "sens_complete_case": {L: cc[L]["pass"] for L in cands}, "sens_keep_ml_first_rung_mismatch": {L: keep[L]["pass"] for L in cands},
           "sens_excluding_reassigned": {L: ex[L]["pass"] for L in cands}, "n_after_excluding_reassigned": len(ex_ids), "fragile": fragile, "by_source": by_src, "tips": prov.get("tips"), "arm_failures": af(ids),
           "ml_first_rung_mismatch_windows": len(prov["ml_first_rung_mismatch_windows"]), "verdict_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(), "command": " ".join(sys.argv),
           "input_hashes": {"windows.json": SV.sha(str(d / "windows.json")), "provenance.json": SV.sha(str(d / "provenance.json")), "sim_kill": SV.sha(a.sim_kill), "r17_verdict.py": SV.sha(str(ROOT / "realdash14/r17_verdict.py"))}}
    if a.out: Path(a.out).write_text(json.dumps(out, indent=1, default=float))
    print("ARM failures:", out["arm_failures"], "| ML first-rung mismatch windows (excluded from main):", out["ml_first_rung_mismatch_windows"])
    for L in cands:
        r = main_r[L]; print(L, "PASS" if r["pass"] else "FAIL", "a:", {k: (round(v, 5) if isinstance(v, float) else v) for k, v in r["a_cand_minus_r15_rebuffer"].items() if k in ("n", "mean", "ci95", "z")}, "| killed:", kill[L]["killed"], "| ML-Thr:", {k: (round(v, 5) if isinstance(v, float) else v) for k, v in r["ml_minus_thr"].items() if k in ("n", "mean", "z", "ub80", "se_boot")}, "N_req", r["N_req"], r["rules"], "| vmaf (reported)", round(r["vmaf_cand_minus_r15_reported"].get("mean", float("nan")), 4))
    print("sensitivities (pass): complete-case", out["sens_complete_case"], "| keep mismatches", out["sens_keep_ml_first_rung_mismatch"], "| excluding reassigned", out["sens_excluding_reassigned"], "| fragile:", fragile or "no")
    print("VERDICT:", out["verdict"], "| verdict_commit", out["verdict_commit"][:8], "| windows.json", out["input_hashes"]["windows.json"][:16], "provenance.json", out["input_hashes"]["provenance.json"][:16])


if __name__ == "__main__":
    main()
