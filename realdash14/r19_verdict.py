#!/usr/bin/env python3
"""R19 browser verdict (PRE-FREEZE, NOT REGISTERED): the registered R19 browser bar on the r19 report output (same report format as r18_report.py).
Port of realdash14/r18_verdict.py (claude/r18-kit 68a550b0); unseal marker logic, refusals and imputation are the R18 ones.  Modes: verify (prints NO outcome value) | unseal (ONCE-only marker).
    python realdash14/r19_verdict.py --report DIR --mode verify|unseal --out DIR [--identity FILE]
Identity: pipeline/r19/IDENTITY_R19.json; the browser run has ONE ML slot, `ml` = R19n (R15 is not played in the browser; a table with `ml_r15` is refused).
ONE FG.gate call on the five-arm set (R19n + Thr, BOLA, RobustMPC, Fugu): analysis14 19fbb188, B=10000, seed 19050, frozen_n=6000, natural_slow_share from the draw record (via the report),
never allow_incomplete, default_tests(), rows without 'regime'.
BAR (R19_PREREG §3) = r19_bar.run_bar('browser', ...) = all 10 primaries Holm-rejected with z >= 2.81 AND the 12 non-inferiority cells (startup 0.25 s, stall_count 0.05, vmaf_p5 1.0 vs each comparator,
pooled) Holm-met (r19_bar.ni_bar, same seed/B, the windows on which all five arms have a value).  analysis14's gate_holds / secondary_ok / the 80-cell family are reported, NOT part of the bar.
Failed sessions are handled BEFORE analysis14 (unmodified): ARM failure of the ML slot -> the window's WORST value over all arms that played it; ARM failure of a comparator -> the window's BEST value;
HARNESS_PERSIST -> complete case for that arm; > 2% of 6000 windows = deviation (computed here).
Refusals: unusable report, identity table mismatch, missing session / IDENTITY_FAIL / UNCLASSIFIED / pending HARNESS, env not single-valued, launch-line sha mismatch (--launch-shas), ML first-rung > 2%, a window with no scored arm.
Descriptive, never binding: per-stratum and per-month tables, achieved power (P2 and the stall_count-vs-BOLA NI cell at pre-named effects), sensitivities (symmetric worst-arm imputation, look-1 Fugu rule, complete case, ML&Thr complete)."""
import argparse, collections, gzip, hashlib, json, math, os, subprocess, sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "pipeline" / "r14"), str(ROOT / "pipeline" / "r14" / "fcabr"), str(ROOT / "pipeline" / "r14" / "w4")]
sys.path.insert(0, str(ROOT / "pipeline" / "r19"))
import r18_identity as ID  # noqa: E402
import r19_bar as BAR  # noqa: E402
import r19_unseal as UN  # noqa: E402
DEFAULT_IDENTITY = ROOT / "pipeline" / "r19" / "IDENTITY_R19.json"
GN = {"robustmpc": "released_robustmpc", "fugu": "released_fugu"}; ZBAR = BAR.ZBAR["browser"]; SEED = 19050; B = 10000; N = 6000
P2_EFFECTS = (0.00184, 0.00092)                    # pre-named (R19_PREREG §8): R15's R18 browser P2 advantage (Thr - ML rebuffer ratio, positive = ML better) and half of it
NI_EFFECTS = (0.042, 0.02, 0.0, -0.02)             # pre-named (R19_PREREG §8): true ML advantage on stall_count vs BOLA
OK_STATUSES = ("ok", "ARM", "HARNESS_PERSIST")
HOME_MARKER = lambda: Path(os.environ.get("R19_HOME_MARKER") or (Path.home() / ".r19_unsealed"))  # noqa: E731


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
    """ONE FG.gate call for the ML arm `ml_slot` (shown to analysis14 as `ml`) against the four comparators; then the 12 NI cells (windows with all five arms).
    -> (res, ni, bar) with bar = r19_bar.run_bar('browser', ...)."""
    by_arm, failed = {}, {}
    slot_of = {"ml": ml_slot, "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
    an_name = {"ml": "ml", "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
    for gname, slot in slot_of.items():
        by_arm[gname] = [{"i": w["i"], "name": w["name"], "m": vals[slot][w["i"]], "stratum": w["stratum"]} for w in wins if w["i"] in vals[slot]]
        for w in wins:
            if w["i"] not in vals[slot]: failed.setdefault(w["i"], {})[an_name[gname]] = {"attempts": 3, "cause": w["arms"][slot]["status"]}
    res = FG.gate(_A(an, failed, nat, frozen_n), by_arm, seed=seed, b=b)
    ni = ni_call(an, wins, vals, slot_of, b, seed)
    return res, ni, BAR.run_bar("browser", res["primary_all_rejected"], dict(res["primary_z"]), ni)


def ni_call(an, wins, vals, slot_of, b, seed):
    """r19_bar.ni_bar on the windows where the ML slot and all four comparators have a value (complete case; imputed values count as values)."""
    by_i = {w["i"]: w for w in wins}
    ids = sorted(i for i in vals[slot_of["ml"]] if i in by_i and all(i in vals[s] for s in slot_of.values()))
    ml = {i: {"m": vals[slot_of["ml"]][i], "stratum": by_i[i]["stratum"]} for i in ids}
    comps = {k: {i: {"m": vals[s][i]} for i in ids} for k, s in slot_of.items() if k != "ml"}
    out = BAR.ni_bar(an, ml, comps, ids, an.Boot([by_i[i]["recording"] for i in ids], b, seed))
    out["n_windows"] = len(ids)
    return out


def summarize(res, ni, bar):
    prim = res["analysis"]["primary"]
    return {"browser_bar_pass": bool(bar["bar_pass"]), "bar": bar, "ni": ni, "gate_holds_informational": bool(res["gate_holds"]), "primary_all_rejected": bool(res["primary_all_rejected"]), "secondary_ok_informational": bool(res["secondary_ok"]),
            "min_z": res["primary_min_z"], "primary_z": res["primary_z"],
            "primary": [{k: t[k] for k in ("comparator", "metric", "advantage", "boot_sd", "z", "ci95", "p", "p_holm", "reject")} for t in prim], "excluded_cells_descriptive": res.get("excluded_cells_descriptive"),
            "n_windows": res["n_windows"], "n_recordings": res["n_recordings"], "drops": res["analysis"]["drops"], "secondary_cells_checked": res["secondary_cells_checked"], "secondary_losses_informational": res["w3_secondary_losses_informational"]}


def achieved_power(se, effects=P2_EFFECTS, zbar=ZBAR):
    """R19_PREREG §8: power of the one-sided z >= zbar test at true advantage `eff` with R19's bootstrap SE: Phi(eff / se - zbar). No observed-effect power."""
    Phi = lambda x: 0.5 * math.erfc(-x / math.sqrt(2.0))  # noqa: E731
    return {f"effect_{e}": float(Phi(e / se - zbar)) for e in effects} if se and se > 0 else None


def ni_stall_bola_power(ni):
    """Power of the tightest NI cell (stall_count vs BOLA, last in the Holm order) at the pre-named true advantages, with this run's bootstrap SE = (advantage - lower95) / 1.6449."""
    c = next((o for o in ni["cells"] if (o["comparator"], o["metric"]) == ("dashjs_bola", "stall_count")), None)
    return BAR.ni_power((c["advantage"] - c["lower95_onesided"]) / 1.6449, c["margin"], NI_EFFECTS) if c else None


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


# ---------------------------------------------------------------- checks
LAUNCH_KEYS = ("draw19.json", "draw19_windows.npz")


def launch_mismatch(prov, launch):
    """M2: the draw files' sha256 in the report provenance must equal the launch line.  `launch` = {"draw19.json": sha, "draw19_windows.npz": sha} (--launch-shas FILE); mandatory."""
    if not isinstance(launch, dict) or any(not isinstance(launch.get(k), str) or len(launch[k]) != 64 for k in LAUNCH_KEYS):
        return [f"no usable launch-line shas (--launch-shas FILE with {LAUNCH_KEYS}, 64-hex each)"]
    got = prov.get("draw_files_sha256") or {}
    return [f"draw file sha256 differs from the launch line: {k} report {got.get(k)} != launch {launch[k]}" for k in LAUNCH_KEYS if got.get(k) != launch[k]]


def check_report(rep, ident, expect=N, launch=None):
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
    for s in MLS:                                                                    # recomputed here, independent of the report's own number
        fr = [w["arms"][s].get("first_rung") for w in wins if w["arms"][s]["status"] == "ok"]; mode = max(set(fr), key=fr.count) if fr else None
        if sum(1 for x in fr if x != mode) > 0.02 * expect: reasons.append(f"ML first-rung of {s} deviates on > 2% of windows")
    if "ml_r15" in ident: reasons.append("browser identity table has a slot ml_r15: R15 is not played in the R19 browser run")
    reasons += launch_mismatch(prov, launch)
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
        res, ni, bar = gate_call(an, FG, wins, vals, ident, s, nat, b, SEED, expect); (out / f"gate_{s}.json").write_text(json.dumps({"gate": res, "ni": ni, "bar": bar}, indent=1, default=str))
        sm = summarize(res, ni, bar); sm["identity"] = ident[s]; sm["p2_achieved_power"] = achieved_power(next((t["boot_sd"] for t in res["analysis"]["primary"] if (t["comparator"], t["metric"]) == ("dashjs_throughput", "rebuffer_ratio")), None))
        sm["ni_stall_vs_bola_power"] = ni_stall_bola_power(ni)
        sm["per_stratum"] = breakdown(an, wins, vals, s, "stratum"); sm["per_month"] = breakdown(an, wins, vals, s, "month"); sm["natural_mix"] = res["analysis"].get("natural_mix"); sm["strata_primary"] = res["analysis"].get("strata_primary")
        sm["ni_by_stratum_descriptive"] = ni_by_stratum(an, wins, vals, s, b)
        res_all["arms"][s] = sm
    for pol, label in (("sym", "symmetric_worst_arm_imputation"), ("cc", "complete_case"), ("look1", "look1_fugu_whole_window_drop")):          # sensitivities: reported, never binding
        v2, a2, _ = rows_for_policy(wins, scores, ident, an, pol)
        for s in MLS:
            r2, ni2, bar2 = gate_call(an, FG, wins, v2, ident, s, nat, b, SEED, None)
            res_all["sensitivities"].setdefault(label, {})[s] = {"accounting": {x: dict(c) for x, c in a2.items()}, "browser_bar_pass": bar2["bar_pass"], "primaries_pass": bar2["primaries_pass"], "ni_pass": bar2["ni_pass"], "ni_cells_failed": bar2["ni_cells_failed"], "min_z": r2["primary_min_z"], "primary_z": r2["primary_z"], "n_windows": r2["n_windows"]}
    for s in MLS:
        v2, a2, _ = rows_for_policy(wins, scores, ident, an, "mlthr", s); r2, ni2, bar2 = gate_call(an, FG, wins, v2, ident, s, nat, b, SEED, None)
        t = next(t for t in r2["analysis"]["primary"] if (t["comparator"], t["metric"]) == ("dashjs_throughput", "rebuffer_ratio"))
        res_all["sensitivities"].setdefault("ml_and_thr_complete_P2", {})[s] = {"n_windows": r2["n_windows"], "P2_z": t["z"], "P2_advantage": t["advantage"], "P2_ci95": t["ci95"], "all_primary_z": r2["primary_z"]}
    res_all["binding"] = {s: {"browser_bar_pass": res_all["arms"][s]["browser_bar_pass"], "primaries_pass": res_all["arms"][s]["bar"]["primaries_pass"], "ni_pass": res_all["arms"][s]["bar"]["ni_pass"]} for s in MLS}
    res_all["provenance"] = {k: prov.get(k) for k in ("report_commit", "tips", "identity_table_sha256", "draw_files_sha256", "classes", "natural_slow_share")}
    res_all["verdict"] = {"commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(), "analysis14": an.__name__, "B": b, "seed": SEED, "frozen_n": expect, "zbar": ZBAR,
                          "r19_bar_sha256": hashlib.sha256((ROOT / "pipeline" / "r19" / "r19_bar.py").read_bytes()).hexdigest()}
    return res_all


def ni_by_stratum(an, wins, vals, ml_slot, b):
    """Descriptive: the 12 NI cells within each stratum (never binding)."""
    slot_of = {"ml": ml_slot, "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
    out = {}
    for st in ("slow", "normal"):
        ws = [w for w in wins if w["stratum"] == st]
        if len({w["recording"] for w in ws}) > 1:
            r = ni_call(an, ws, vals, slot_of, b, SEED); out[st] = {"n_windows": r["n_windows"], "all_noninferior_holm": r["all_noninferior_holm"], "lower95": {f"{o['comparator']}:{o['metric']}": o["lower95_onesided"] for o in r["cells"]}}
    return out


def main(argv=None, *, _b=B, _guard=True, _expect=N, _unseal_guard=None, _root=ROOT):
    ap = argparse.ArgumentParser(); ap.add_argument("--report", required=True); ap.add_argument("--mode", choices=["verify", "unseal"], default="verify"); ap.add_argument("--out", required=True); ap.add_argument("--identity", default=None); ap.add_argument("--launch-shas", required=True)
    a = ap.parse_args(argv); rep = Path(a.report); out = Path(a.out)
    if _guard and subprocess.run([sys.executable, "-I", str(ROOT / "realdash14" / "sealed_guard.py")]).returncode: print("REFUSED: sealed_guard"); sys.exit(2)
    if _guard:
        r = subprocess.run([sys.executable, "-I", str(ROOT / "realdash14" / "r19_sealed_check.py")], capture_output=True, text=True)
        if r.returncode: print("REFUSED: r19_sealed_check:", r.stdout.strip() or r.stderr.strip()[-300:]); sys.exit(2)
    ident = ID.load(a.identity or DEFAULT_IDENTITY); launch = json.loads(Path(a.launch_shas).read_text())
    reasons, prov, wins, scores = check_report(rep, ident, _expect, launch)
    if reasons: print("REFUSED (no reduced-N or partial analysis exists; an incomplete or unusable report means the browser bar is NOT met):", *reasons, sep="\n  "); sys.exit(2)
    ARMS = ID.arms(ident); cnt = collections.Counter(w["arms"][s]["status"] for w in wins for s in ARMS); persist_w = {w["i"] for w in wins if any(w["arms"][s]["status"] == "HARNESS_PERSIST" for s in ARMS)}
    print(f"{len(wins)} windows x {len(ARMS)} arms ({', '.join(ARMS)}) accounted; ARM failures {cnt['ARM']}, HARNESS_PERSIST {cnt['HARNESS_PERSIST']} ({100.0 * len(persist_w) / len(wins):.2f}% of windows{' -> DEVIATION > 2%' if len(persist_w) > 0.02 * len(wins) else ''})")
    persist_over = len(persist_w) > 0.02 * len(wins)
    if persist_over: print("BROWSER BAR NOT MET (R19_PREREG §5, M6): HARNESS_PERSIST on > 2% of windows after the re-plays; no reduced-N analysis exists")
    if a.mode == "verify": print("VERIFY PASS (nothing scored)"); return 0
    out.mkdir(parents=True, exist_ok=True); om, hm = out / "UNSEAL_ONCE_MARKER.json", HOME_MARKER()
    # M5: unblocked line on origin/main, no earlier r19_verdict.json / marker anywhere, no origin claude/r19-unsealed-verdict; the marker is committed and pushed BEFORE any value is computed
    (_unseal_guard or UN.guard)("verdict", _root, out, " ".join(sys.argv))
    for m_ in (om, hm):
        if m_.exists() and not (m_ == hm and UN.home_marker_ok(_root, hm)): print(f"UNSEAL REFUSED: {m_} exists (single look)"); sys.exit(3)      # the home marker of the one documented re-armed attempt is accepted (DECISIONS 2026-11-09 16:35)
    mk = json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "command": " ".join(sys.argv), "home_marker": str(hm)}); om.write_text(mk); hm.parent.mkdir(parents=True, exist_ok=True); hm.write_text(mk)
    res = run_unseal(rep, out, ident, prov, wins, scores, _b, _expect)
    res["verdict"]["home_marker"] = str(hm); res["verdict"]["launch_shas"] = launch                  # minor 8: R19_HOME_MARKER recorded like dup_policy
    if persist_over:                                                                                # M6: consequence of HARNESS_PERSIST > 2%
        for s_, v_ in res["arms"].items():
            v_["browser_bar_pass_if_not_forced"] = v_["browser_bar_pass"]; v_["browser_bar_pass"] = False; v_["bar_not_met_reason"] = "HARNESS_PERSIST > 2% of windows after re-plays (prereg §5)"
            res["binding"][s_]["browser_bar_pass"] = False
    (out / "r19_verdict.json").write_text(json.dumps(res, indent=1, default=float))
    for s, v in res["arms"].items(): print(f"[{s}] {v['identity']['config'][-24:]} BROWSER BAR:", "PASS" if v["browser_bar_pass"] else "FAIL", "| primaries", v["bar"]["primaries_pass"], "| NI", v["bar"]["ni_pass"], "| min z", round(v["min_z"], 2), "| z", {k: round(x, 2) for k, x in v["primary_z"].items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
