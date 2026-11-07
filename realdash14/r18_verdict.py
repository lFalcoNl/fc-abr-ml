#!/usr/bin/env python3
"""R18 verdict (PRE-FREEZE, NOT REGISTERED): the registered browser bar on the r18_report.py output. Modes: verify (prints NO outcome value) | unseal (ONCE-only marker).
    python realdash14/r18_verdict.py --report DIR --mode verify|unseal --out DIR [--identity FILE]
Arms/identities come from pipeline/r18/IDENTITY_R18.json. ONE FG.gate call PER TESTED ML ARM (slot ml = R18c; slot ml_r15 = frozen R15 when R18c != R15): analysis14 19fbb188, B=10000, seed 14050, frozen_n=4000, natural_slow_share from
the draw record (via the report), never allow_incomplete, default_tests(), rows without 'regime'. The ML slot under test is presented to analysis14 as `ml`; the four comparators are the same rows in every call.
Bar (per ML arm, its own claim) = gate_holds AND all 10 primary z >= 2.81 (analysis14's per-test z field). Failed sessions are handled BEFORE analysis14 (which stays unmodified):
  ARM failure of an ML slot -> the window's WORST value over all arms that played it; ARM failure of a comparator -> the window's BEST value over those arms; per metric analysis14 reads
  (PRIMARY + SECONDARY + YIN_SENSITIVITY), direction from analysis14.LOWER_BETTER. HARNESS_PERSIST -> complete case for that arm (recorded as failed_sessions with 3 attempts); > 2% of 4000 windows = deviation (computed here).
Refusals: unusable report, identity table mismatch, missing session / IDENTITY_FAIL / UNCLASSIFIED / pending HARNESS, env not single-valued, row_sha256 mismatch, ML first-rung > 2%, a window with no scored arm.
Descriptive, never binding: paired R18c - R15, per-stratum and per-month tables, achieved power for P2, sensitivities (symmetric worst-arm imputation, look-1 Fugu rule, complete case, ML&Thr complete)."""
import argparse, collections, gzip, json, math, os, subprocess, sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "pipeline" / "r14"), str(ROOT / "pipeline" / "r14" / "fcabr"), str(ROOT / "pipeline" / "r14" / "w4")]
import r18_identity as ID  # noqa: E402
GN = {"robustmpc": "released_robustmpc", "fugu": "released_fugu"}; ZBAR = 2.81; SEED = 14050; B = 10000; N = 4000
P2_EFFECTS = (0.00301, 0.00058)                    # pre-named effects of PREREG §3/§6 (advantage = Thr - ML rebuffer, positive = ML better)
OK_STATUSES = ("ok", "ARM", "HARNESS_PERSIST")
HOME_MARKER = lambda: Path(os.environ.get("R18_HOME_MARKER") or (Path.home() / ".r18_unsealed"))  # noqa: E731


# ---------------------------------------------------------------- pure helpers
def get_metric(sc, m):
    v = (sc.get("primary") or {}).get(m)
    v = sc.get(m) if v is None else v
    return None if v is None else float(v)


def impute(played, worst, lower_better, keys, primary):
    """Imputed score dict from the scores of the arms that played the window: per metric the WORST (worst=True) or BEST value over `played`, direction from lower_better. None where no arm has the metric."""
    out = {"primary": {}, "first_rung": None, "imputed": True}
    for m in keys:
        v = [x for x in (get_metric(sc, m) for sc in played.values()) if x is not None]
        r = None if not v else ((max(v) if (m in lower_better) == worst else min(v)))
        (out["primary"] if m in primary else out)[m] = r
        if m in primary: out[m] = r
    return out


def rows_for_policy(wins, scores, ident, an, policy, ml_slot=None):
    """-> (vals {slot: {i: score}}, accounting). policy: asym (binding) | sym | cc | look1 | mlthr (needs ml_slot). A missing key = the window is dropped for that arm (complete case)."""
    ARMS = ID.arms(ident); MLS = ID.ml_slots(ident); keys = list(an.PRIMARY) + list(an.SECONDARY) + list(an.YIN_SENSITIVITY); lower = set(an.LOWER_BETTER)
    vals = {s: {} for s in ARMS}; acct = {s: collections.Counter() for s in ARMS}; no_ok = []
    for w in wins:
        i = w["i"]; played = scores[i]["arms"]; st = {s: w["arms"][s]["status"] for s in ARMS}
        drop_all = (policy == "look1" and st["fugu"] != "ok") or (policy == "mlthr" and (st[ml_slot] != "ok" or st["dashjs_throughput"] != "ok"))
        for s in ARMS:
            if drop_all: acct[s]["dropped_window"] += 1; continue
            if st[s] == "ok": vals[s][i] = played[s]; acct[s]["ok"] += 1
            elif st[s] == "HARNESS_PERSIST" or policy == "cc": acct[s]["dropped_complete_case"] += 1
            else:                                                                   # ARM failure: imputed from the arms that played this window
                if not played: acct[s]["no_ok_arm"] += 1; no_ok.append((i, s)); continue
                worst = (s in MLS) or policy == "sym"; vals[s][i] = impute(played, worst, lower, keys, set(an.PRIMARY)); acct[s]["imputed_worst" if worst else "imputed_best"] += 1
    return vals, acct, no_ok


class _A:
    """analysis14 proxy: injects natural_slow_share, frozen_n (binding call) or allow_incomplete (sensitivities only) and the recorded 3-attempt failures into analyse(); everything else is analysis14 itself."""
    def __init__(self, m, failed, nat, frozen_n): self._m, self._failed, self._nat, self._fn = m, failed, nat, frozen_n
    def __getattr__(self, k): return getattr(self._m, k)
    def analyse(self, rws, *args, **kw):
        rws = list(rws)
        for r in rws:
            f = self._failed.get(r["i"])
            if f: r["failed_sessions"] = f
        kw["natural_slow_share"] = self._nat; kw.pop("allow_incomplete", None); kw.pop("frozen_n", None)
        if self._fn is None: kw["allow_incomplete"] = True
        else: kw["frozen_n"] = self._fn
        return self._m.analyse(rws, *args, **kw)


def gate_call(an, FG, wins, vals, ident, ml_slot, nat, b, seed, frozen_n):
    """ONE FG.gate call for the ML arm `ml_slot` (shown to analysis14 as `ml`) against the four comparators."""
    by_arm, failed = {}, {}
    slot_of = {"ml": ml_slot, "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
    an_name = {"ml": "ml", "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
    for gname, slot in slot_of.items():
        by_arm[gname] = [{"i": w["i"], "name": w["name"], "m": vals[slot][w["i"]], "stratum": w["stratum"]} for w in wins if w["i"] in vals[slot]]
        for w in wins:
            if w["i"] not in vals[slot]: failed.setdefault(w["i"], {})[an_name[gname]] = {"attempts": 3, "cause": w["arms"][slot]["status"]}
    res = FG.gate(_A(an, failed, nat, frozen_n), by_arm, seed=seed, b=b)
    pz = dict(res["primary_z"]); bar = len(pz) == 10 and bool(res["gate_holds"]) and all(v is not None and v >= ZBAR for v in pz.values())
    return res, bar


def summarize(res, bar):
    prim = res["analysis"]["primary"]
    return {"browser_bar_pass": bool(bar), "gate_holds": bool(res["gate_holds"]), "primary_all_rejected": bool(res["primary_all_rejected"]), "secondary_ok": bool(res["secondary_ok"]), "min_z": res["primary_min_z"], "primary_z": res["primary_z"],
            "primary": [{k: t[k] for k in ("comparator", "metric", "advantage", "boot_sd", "z", "ci95", "p", "p_holm", "reject")} for t in prim], "excluded_cells_descriptive": res.get("excluded_cells_descriptive"),
            "n_windows": res["n_windows"], "n_recordings": res["n_recordings"], "drops": res["analysis"]["drops"], "secondary_cells_checked": res["secondary_cells_checked"], "secondary_losses": res["w3_secondary_losses_informational"]}


def achieved_power(se, effects=P2_EFFECTS, zbar=ZBAR):
    """PREREG §6 / A4: power of the one-sided z >= zbar test at true advantage `eff` with R18's bootstrap SE: Phi(eff / se - zbar). No observed-effect power."""
    Phi = lambda x: 0.5 * math.erfc(-x / math.sqrt(2.0))  # noqa: E731
    return {f"effect_{e}": float(Phi(e / se - zbar)) for e in effects} if se and se > 0 else None


def breakdown(an, wins, vals, ml_slot, key):
    """Descriptive: mean ML advantage per stratum / per month for the 10 registered primaries (n, mean, recording-cluster SE). key = 'stratum' | 'month'."""
    out = {}
    for t in an.default_tests():
        c, m = t["comparator"], t["metric"]; ids = [w for w in wins if w["i"] in vals[ml_slot] and w["i"] in vals[c]]
        for g in sorted({str(w[key]) for w in ids}):
            sub = [w for w in ids if str(w[key]) == g]
            d = np.array([an.advantage(np.array([get_metric(vals[ml_slot][w["i"]], m)]), np.array([get_metric(vals[c][w["i"]], m)]), m)[0] for w in sub]); rec = {}
            for w, x in zip(sub, d): rec.setdefault(w["recording"], []).append(x)
            mean = float(d.mean()); se = float(math.sqrt(sum((sum(v) - len(v) * mean) ** 2 for v in rec.values())) / len(d)) if len(rec) > 1 else None
            out.setdefault(f"{c}:{m}", {})[g] = {"n": len(sub), "mean_advantage": mean, "se_cluster": se}
    return out


def paired_ml(an, wins, vals, ml_slots, b, seed):
    """Descriptive R18c - R15 on the three primaries (raw units; rebuffer: negative = R18c better): mean, 95% CI, one-sided 95% upper bound, overall and for the slow stratum."""
    if len(ml_slots) < 2: return None
    out = {}
    for sub_name, pred in (("all", lambda w: True), ("slow", lambda w: w["stratum"] == "slow"), ("normal", lambda w: w["stratum"] == "normal")):
        ws = [w for w in wins if pred(w) and w["i"] in vals["ml"] and w["i"] in vals["ml_r15"]]
        if len({w["recording"] for w in ws}) < 2: continue
        boot = an.Boot([w["recording"] for w in ws], b, seed); ds = [np.array([get_metric(vals["ml"][w["i"]], m) - get_metric(vals["ml_r15"][w["i"]], m) for w in ws]) for m in an.PRIMARY]
        out[sub_name] = {m: {"n": len(d), "mean_R18c_minus_R15": float(d.mean()), "ci95": an._ci(bm), "upper95_one_sided": float(np.quantile(bm, 0.95))} for m, d, bm in zip(an.PRIMARY, ds, boot.means_many(ds))}
    return out


# ---------------------------------------------------------------- checks
def check_report(rep, ident, expect=N):
    """-> (reasons, prov, wins, scores). Pure reading + checks; prints nothing."""
    prov = json.loads((rep / "provenance.json").read_text()); wins = json.loads((rep / "windows.json").read_text()); reasons = []
    if prov.get("verdict_input") != "OK": reasons.append(f"report is {prov.get('verdict_input')}: {prov.get('refusal_reasons')}")
    ARMS = ID.arms(ident); MLS = ID.ml_slots(ident)
    if prov.get("arms") != ARMS or prov.get("identity_table") != {s: ident[s] for s in ident}: reasons.append("identity table / arm list differs between the report and this checkout")
    if prov.get("n_expected_windows") != expect or len(wins) != expect: reasons.append(f"{len(wins)} windows (report expected {prov.get('n_expected_windows')}) != {expect}")
    if prov.get("natural_slow_share") is None: reasons.append("no natural_slow_share (draw record)")
    badst = [(w["i"], s, w["arms"].get(s, {}).get("status")) for w in wins for s in ARMS if w["arms"].get(s, {}).get("status") not in OK_STATUSES]
    if badst: reasons.append(f"{len(badst)} (window, arm) sessions neither a row nor a final classified failure (MISSING / pending HARNESS / UNCLASSIFIED / IDENTITY_FAIL), first {badst[:5]}")
    if len(prov.get("env_values", [])) != 1 or "null" in prov.get("env_values", []): reasons.append("Chrome/torch environment identity not single-valued")
    if (prov.get("row_sha256") or {}).get("mismatch"): reasons.append("row_sha256 mismatch")
    for s in MLS:                                                                    # recomputed here, independent of the report's own number
        fr = [w["arms"][s].get("first_rung") for w in wins if w["arms"][s]["status"] == "ok"]; mode = max(set(fr), key=fr.count) if fr else None
        if sum(1 for x in fr if x != mode) > 0.02 * expect: reasons.append(f"ML first-rung of {s} deviates on > 2% of windows")
    if len(MLS) == 2:
        mm = sum(1 for w in wins if all(w["arms"][s]["status"] == "ok" for s in MLS) and w["arms"]["ml"].get("first_rung") != w["arms"]["ml_r15"].get("first_rung"))
        if mm > 0.02 * expect: reasons.append("ML first-rung differs between the two ML slots on > 2% of windows")
    scores = {}
    for r in map(json.loads, gzip.open(rep / "scores.jsonl.gz", "rt")): scores[r["i"]] = r
    if len(scores) != len(wins): reasons.append("scores.jsonl.gz does not cover every window")
    else:
        for w in wins:
            if any(w["arms"][s]["status"] == "ok" and s not in scores[w["i"]]["arms"] for s in ARMS): reasons.append(f"window {w['i']}: ok session without a score"); break
            if not scores[w["i"]]["arms"]: reasons.append(f"window {w['i']}: no arm has a score (cannot impute or analyse)"); break
    return reasons, prov, wins, scores


# ---------------------------------------------------------------- main
def run_unseal(rep, out, ident, prov, wins, scores, b, expect):
    import fcabr.analysis as FA
    from fcabr.pipeline import gate as FG
    an = FA.scorer(); MLS = ID.ml_slots(ident); nat = prov["natural_slow_share"]; res_all = {"arms": {}, "sensitivities": {}}
    for w in wins: w["recording"] = w.get("recording") or str(w["name"]).split("#")[0]
    vals, acct, no_ok = rows_for_policy(wins, scores, ident, an, "asym")
    res_all["accounting"] = {"denominator": expect, "per_arm": {s: dict(c) for s, c in acct.items()}, "failure_causes_per_arm": prov["causes"], "windows_with_no_ok_arm_not_imputed": no_ok}
    drop_dev = {}
    for s in MLS:
        gate_arms = [s] + ID.COMPARATORS; lost = sum(1 for w in wins if any(w["i"] not in vals[x] for x in gate_arms)); drop_dev[s] = {"windows_dropped": lost, "share": lost / expect, "drop_deviation_over_2pct": lost > 0.02 * expect}
    res_all["drop_accounting_per_gate_call"] = drop_dev
    for s in MLS:
        res, bar = gate_call(an, FG, wins, vals, ident, s, nat, b, SEED, expect); (out / f"gate_{s}.json").write_text(json.dumps(res, indent=1, default=str))
        sm = summarize(res, bar); sm["identity"] = ident[s]; sm["p2_achieved_power"] = achieved_power(next((t["boot_sd"] for t in res["analysis"]["primary"] if (t["comparator"], t["metric"]) == ("dashjs_throughput", "rebuffer_ratio")), None))
        sm["per_stratum"] = breakdown(an, wins, vals, s, "stratum"); sm["per_month"] = breakdown(an, wins, vals, s, "month"); sm["natural_mix"] = res["analysis"].get("natural_mix"); sm["strata_primary"] = res["analysis"].get("strata_primary")
        res_all["arms"][s] = sm
    res_all["paired_R18c_minus_R15_descriptive"] = paired_ml(an, wins, vals, MLS, b, SEED)
    for pol, label in (("sym", "symmetric_worst_arm_imputation"), ("cc", "complete_case"), ("look1", "look1_fugu_whole_window_drop")):          # sensitivities: reported, never binding
        v2, a2, _ = rows_for_policy(wins, scores, ident, an, pol)
        for s in MLS:
            r2, bar2 = gate_call(an, FG, wins, v2, ident, s, nat, b, SEED, None); res_all["sensitivities"].setdefault(label, {})[s] = {"accounting": {x: dict(c) for x, c in a2.items()}, **{k: v for k, v in summarize(r2, bar2).items() if k in ("browser_bar_pass", "gate_holds", "min_z", "primary_z", "n_windows")}}
    for s in MLS:
        v2, a2, _ = rows_for_policy(wins, scores, ident, an, "mlthr", s); r2, bar2 = gate_call(an, FG, wins, v2, ident, s, nat, b, SEED, None)
        t = next(t for t in r2["analysis"]["primary"] if (t["comparator"], t["metric"]) == ("dashjs_throughput", "rebuffer_ratio"))
        res_all["sensitivities"].setdefault("ml_and_thr_complete_P2", {})[s] = {"n_windows": r2["n_windows"], "P2_z": t["z"], "P2_advantage": t["advantage"], "P2_ci95": t["ci95"], "all_primary_z": r2["primary_z"]}
    res_all["binding"] = {s: {"browser_bar_pass": res_all["arms"][s]["browser_bar_pass"]} for s in MLS}
    res_all["provenance"] = {k: prov.get(k) for k in ("report_commit", "tips", "identity_table_sha256", "draw_files_sha256", "classes", "natural_slow_share")}
    res_all["verdict"] = {"commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(), "analysis14": an.__name__, "B": b, "seed": SEED, "frozen_n": expect, "zbar": ZBAR}
    return res_all


def main(argv=None, *, _b=B, _guard=True, _expect=N):
    ap = argparse.ArgumentParser(); ap.add_argument("--report", required=True); ap.add_argument("--mode", choices=["verify", "unseal"], default="verify"); ap.add_argument("--out", required=True); ap.add_argument("--identity", default=None)
    a = ap.parse_args(argv); rep = Path(a.report); out = Path(a.out)
    if _guard and subprocess.run([sys.executable, "-I", str(ROOT / "realdash14" / "sealed_guard.py")]).returncode: print("REFUSED: sealed_guard"); sys.exit(2)
    ident = ID.load(a.identity); reasons, prov, wins, scores = check_report(rep, ident, _expect)
    if reasons: print("REFUSED:", *reasons, sep="\n  "); sys.exit(2)
    ARMS = ID.arms(ident); cnt = collections.Counter(w["arms"][s]["status"] for w in wins for s in ARMS); persist_w = {w["i"] for w in wins if any(w["arms"][s]["status"] == "HARNESS_PERSIST" for s in ARMS)}
    print(f"{len(wins)} windows x {len(ARMS)} arms ({', '.join(ARMS)}) accounted; ARM failures {cnt['ARM']}, HARNESS_PERSIST {cnt['HARNESS_PERSIST']} ({100.0 * len(persist_w) / len(wins):.2f}% of windows{' -> DEVIATION > 2%' if len(persist_w) > 0.02 * len(wins) else ''})")
    if a.mode == "verify": print("VERIFY PASS (nothing scored)"); return 0
    out.mkdir(parents=True, exist_ok=True); om, hm = out / "UNSEAL_ONCE_MARKER.json", HOME_MARKER()
    for m_ in (om, hm):
        if m_.exists(): print(f"UNSEAL REFUSED: {m_} exists (single look)"); sys.exit(3)
    mk = json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "command": " ".join(sys.argv)}); om.write_text(mk); hm.parent.mkdir(parents=True, exist_ok=True); hm.write_text(mk)
    res = run_unseal(rep, out, ident, prov, wins, scores, _b, _expect); (out / "r18_verdict.json").write_text(json.dumps(res, indent=1, default=float))
    for s, v in res["arms"].items(): print(f"[{s}] {v['identity']['config'][-24:]} BROWSER BAR:", "PASS" if v["browser_bar_pass"] else "FAIL", "| gate_holds", v["gate_holds"], "| min z", round(v["min_z"], 2), "| z", {k: round(x, 2) for k, x in v["primary_z"].items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
