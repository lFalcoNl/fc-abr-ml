"""R19 simulator development-check scorer (DECISIONS 2026-11-08 R19 startup fix: dev-check criterion; development loop policy).

  python3 -I score_r19.py VARIANT [--b 10000]         VARIANT = fcabr variant name of the ML arm (r19a, r19b, ...); rows from cand15/runs/m/conf_r19_<VARIANT>/

Comparator and R15 rows are the R18 rows (branches r18-sim-s0..s3; reused after r19_sim.py repro showed them bit-identical). Steps:
  1. analysis14 (git origin/main, sha 19fbb188 asserted by score_gate14) gate, B 10000, seed 14050, arms ml / dashjs_throughput / dashjs_bola / robustmpc / fugu;
     the 80-cell analysis14 cross-check (gate.json analysis14_gate_crosscheck); primary z.
  2. paired R19 - R15 (ML arm minus R15 arm on the same 4000 windows, recording-clustered bootstrap Boot(b, seed) like analysis14):
     (a) the 10 primary cells: difference of the ML advantage over the cell's comparator (positive = the variant is better), one-sided p that the variant is
         WORSE, p = (1 + #{bootstrap mean >= 0}) / (B + 1) (analysis14's convention), Holm over the 10 at alpha 0.05;
     (b) every analysis14 metric (primary + secondary + descriptive), pooled / slow / normal: mean variant - R15, 95% CI, one-sided p (variant worse).
  3. PASS (DECISIONS 2026-11-08) = gate_holds AND all 10 primary z >= 4 AND no Holm rejection in (a).
  4. startup_time_s: ML advantage over dashjs_throughput / dashjs_bola (pooled, slow, normal) for the variant and for R15; windows changed vs R15.
Writes pipeline/r19/SIMCHECK_<Variant>.json/.md (+ results/<variant>/gate.json, GATE.md).
"""
import gzip
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
W3 = ROOT / "pipeline" / "r14" / "w3"
G = W3 / "gate14"
sys.path[:0] = [str(HERE), str(W3 / "r18"), str(G)]
import r19_sim as S  # noqa: E402
import score_gate14 as SG  # noqa: E402
from score_r18_sim import A14, SEED, write_cand  # noqa: E402

N = 4000
ALPHA = 0.05
Z_BAR = 4.0


def cand_name(v):
    return f"R19_{v}_none_j0"


def window_order(rows):
    return sorted(rows)


def vec(A, rows, ids, m):
    return np.array([np.nan if (x := A._metric(rows[i]["m"], m)) is None else x for i in ids], dtype=float)


VMAF_MARGIN = 0.5  # DECISIONS 2026-11-08 09:20: non-inferiority margin of the vmaf_mean cells in the do-no-harm rule (other cells: 0)


def primary_cells(A, ml, base, comps, ids, boot):
    """Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better).
    strict: one-sided p that the variant is worse (margin 0), Holm over 10 (the rule before the 09:20 decision, kept alongside).
    tolerant (the rule now): the same test with margin 0.5 on the vmaf_mean cells, 0 on the others, Holm over 10: a cell is 'harmed' when the variant is significantly worse
    than -margin. For the vmaf cells the non-inferiority p (H0: diff <= -0.5; small = non-inferior) is reported next to it, with its Holm over the 3 vmaf cells."""
    spec = A.default_tests()
    diffs, meta = [], []
    for t in spec:
        c, m = t["comparator"], t["metric"]
        key = {"robustmpc": "released_robustmpc", "fugu": "released_fugu"}.get(c, c)
        cv = vec(A, comps[key], ids, m)
        a_new = A.advantage(vec(A, ml, ids, m), cv, m)
        a_old = A.advantage(vec(A, base, ids, m), cv, m)
        diffs.append(a_new - a_old)
        meta.append((c, m))
    out = []
    for (c, m), d, bm in zip(meta, diffs, boot.means_many(diffs)):
        mg = VMAF_MARGIN if m == "vmaf_mean" else 0.0
        e = {"comparator": c, "metric": m, "margin": mg, "diff_advantage_mean": float(d.mean()), "ci95": A._ci(bm), "p_worse": (1 + int(np.sum(bm >= 0.0))) / (len(bm) + 1),
             "p_worse_tol": (1 + int(np.sum(bm + mg >= 0.0))) / (len(bm) + 1)}
        if m == "vmaf_mean":
            e["p_noninferior"] = (1 + int(np.sum(bm + mg <= 0.0))) / (len(bm) + 1)
        out.append(e)
    adj, rej = A.holm([o["p_worse"] for o in out], ALPHA)
    adj_t, rej_t = A.holm([o["p_worse_tol"] for o in out], ALPHA)
    vi = [i for i, o in enumerate(out) if "p_noninferior" in o]
    adj_ni, _ = A.holm([out[i]["p_noninferior"] for i in vi], ALPHA)
    for o, a, r, at, rt in zip(out, adj, rej, adj_t, rej_t):
        o["p_worse_holm"], o["significantly_worse"] = a, bool(r)
        o["p_worse_tol_holm"], o["significantly_worse_tol"] = at, bool(rt)
    for i, a in zip(vi, adj_ni):
        out[i]["p_noninferior_holm3"] = a
    return out


NI_MARGINS = {"startup_time_s": 0.25, "stall_count": 0.05, "vmaf_p5": 1.0}  # DECISIONS 2026-11-08 10:20/10:40: confirmatory non-inferiority cells, pooled, vs each comparator
NI_COMPS = (("dashjs_throughput", "dashjs_throughput"), ("dashjs_bola", "dashjs_bola"), ("robustmpc", "released_robustmpc"), ("fugu", "released_fugu"))


def ni_bar(A, ml, comps, ids, boot):
    """12 non-inferiority cells (3 metrics x 4 comparators), pooled. ML advantage d (positive = ML better); a cell passes when the one-sided 95% bootstrap lower bound of d is above
    -margin; the verdict uses Holm over the 12 (p = (1 + #{boot mean + margin <= 0}) / (B + 1))."""
    cells, diffs = [], []
    for cname, key in NI_COMPS:
        for m, mg in NI_MARGINS.items():
            diffs.append(A.advantage(vec(A, ml, ids, m), vec(A, comps[key], ids, m), m))
            cells.append((cname, m, mg))
    out = []
    for (c, m, mg), d, bm in zip(cells, diffs, boot.means_many(diffs)):
        out.append({"comparator": c, "metric": m, "margin": mg, "advantage": float(d.mean()), "lower95_onesided": float(np.quantile(bm, 0.05)), "headroom": float(np.quantile(bm, 0.05) + mg),
                    "p_inferior": (1 + int(np.sum(bm + mg <= 0.0))) / (len(bm) + 1)})
    adj, rej = A.holm([o["p_inferior"] for o in out], ALPHA)
    for o, a, r in zip(out, adj, rej):
        o["p_holm"], o["noninferior_holm"], o["noninferior_95"] = a, bool(a <= ALPHA), bool(o["lower95_onesided"] > -o["margin"])
    return {"cells": out, "all_noninferior_holm": all(o["noninferior_holm"] for o in out), "all_noninferior_95": all(o["noninferior_95"] for o in out)}


def all_metrics(A, ml, base, ids, b):
    metrics = [*A.PRIMARY, *A.SECONDARY, *A.DESCRIPTIVE_SECONDARY]
    res = {}
    for s in ("pooled", "slow", "normal"):
        sel = [i for i in ids if s == "pooled" or ml[i]["stratum"] == s]
        boot = A.Boot([A.recording_of(ml[i]) for i in sel], b, SEED)
        jobs, names = [], []
        for m in metrics:
            d = vec(A, ml, sel, m) - vec(A, base, sel, m)
            if np.isnan(d).all():
                continue
            jobs.append(d)
            names.append(m)
        res[s] = {"n": len(sel), "n_recordings": boot.k, "metrics": {}}
        for m, d, bm in zip(names, jobs, boot.means_many(jobs)):
            ok = ~np.isnan(d)
            # one-sided p that the variant is WORSE: higher-better metric -> worse = negative difference -> P(boot mean >= 0); lower-better -> P(boot mean <= 0)
            worse = (1 + int(np.sum(bm >= 0.0))) / (len(bm) + 1) if m not in A.LOWER_BETTER else (1 + int(np.sum(bm <= 0.0))) / (len(bm) + 1)
            res[s]["metrics"][m] = {"mean_diff": float(np.nanmean(d)), "ci95": A._ci(bm), "p_variant_worse": worse, "lower_better": m in A.LOWER_BETTER,
                                    "n": int(ok.sum())}
    return res


def startup(A, ml, base, comps, ids, b):
    out = {}
    for s in ("pooled", "slow", "normal"):
        sel = [i for i in ids if s == "pooled" or ml[i]["stratum"] == s]
        boot = A.Boot([A.recording_of(ml[i]) for i in sel], b, SEED)
        d, names = [], []
        for arm_name, rows in (("variant", ml), ("R15", base)):
            for c in ("dashjs_throughput", "dashjs_bola"):
                d.append(A.advantage(vec(A, rows, sel, "startup_time_s"), vec(A, comps[c], sel, "startup_time_s"), "startup_time_s"))
                names.append((arm_name, c))
        out[s] = {"n": len(sel)}
        for (arm_name, c), x, bm in zip(names, d, boot.means_many(d)):
            out[s].setdefault(arm_name, {})[c] = {"ml_advantage_s": float(x.mean()), "ci95": A._ci(bm)}
        out[s]["mean_startup_s"] = {"variant": float(np.mean(vec(A, ml, sel, "startup_time_s"))), "R15": float(np.mean(vec(A, base, sel, "startup_time_s"))),
                                    "dashjs_throughput": float(np.mean(vec(A, comps["dashjs_throughput"], sel, "startup_time_s"))),
                                    "dashjs_bola": float(np.mean(vec(A, comps["dashjs_bola"], sel, "startup_time_s")))}
    return out


def changed(ml, base, thr):
    ids = sorted(ml)
    ch = [i for i in ids if ml[i]["m"] != base[i]["m"] or ml[i]["st"] != base[i]["st"]]
    seg0 = [i for i in ids if ml[i]["st"]["first_rung"] != base[i]["st"]["first_rung"]]
    dj = [i for i in ids if thr[i]["st"]["first_rung"] == 0]
    return {"windows": len(ids), "changed_vs_R15": len(ch), "changed_slow": sum(ml[i]["stratum"] == "slow" for i in ch),
            "segment0_abandoned_variant": len(seg0), "segment0_abandoned_dashjs_throughput": len(dj),
            "variant_abandons_not_dashjs": sorted(set(seg0) - set(dj))[:20], "dashjs_abandons_not_variant": sorted(set(dj) - set(seg0))[:20],
            "changed_without_seg0_abandon": len(set(ch) - set(seg0)), "changed_ids_head": ch[:10]}


def md(r):
    v = r["variant"]
    L = [f"# R19 simulator development check: {v} vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)", "",
         "Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).", "",
         f"**{'PASS' if r['PASS'] else 'FAIL'}** per the DECISIONS criterion: gate_holds={r['gate']['gate_holds']}, min primary z={r['gate']['min_z']:.3f} (bar {Z_BAR}), "
         f"{r['gate']['secondary_violations']} secondary violation(s) of {r['gate']['family_size']}, harmed vs R15 (vmaf margin 0.5) on {r['paired_primary_n_significantly_worse']} of 10 primary cells; the old strict rule: {r['paired_primary_n_significantly_worse_strict']} of 10 ({'PASS' if r['PASS_strict_old_rule'] else 'FAIL'}).", "",
         "| criterion | value | ok |", "|---|---|---|",
         f"| gate_holds | {r['gate']['gate_holds']} | {r['criterion']['gate_holds']} |",
         f"| all 10 primary z >= {Z_BAR} | min {r['gate']['min_z']:.3f} | {r['criterion']['all_z_ge_4']} |",
         f"| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | {r['paired_primary_n_significantly_worse']} cells | {r['criterion']['not_worse_than_R15']} |", "",
         "## Primary z", "", "| cell | z |", "|---|---|"]
    L += [f"| {k} | {z:.2f} |" for k, z in r["gate"]["primary_z"].items()]
    L += ["", "## analysis14 80-cell cross-check violations", ""]
    L += [f"- {x['where']} {x['metric']} vs {x['comparator']}: ML advantage {x['ml_advantage']:.4g}, p_holm {x['p_holm']:.3g}" for x in r["gate"]["violations"]] or ["- none"]
    ni = r["NI_bar"]
    L += ["", f"## Confirmatory non-inferiority bar (12 cells, one-sided 95% lower bound, Holm 12): {'MET' if ni['all_noninferior_holm'] else 'NOT MET'}; dev-ready (minimum criterion + bar): {r['DEV_READY']}", "",
          "| comparator | metric | margin | ML advantage | lower 95% bound | headroom (bound + margin) | Holm p | non-inferior |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {o['comparator']} | {o['metric']} | {o['margin']} | {o['advantage']:.4g} | {o['lower95_onesided']:.4g} | {o['headroom']:.4g} | {o['p_holm']:.4f} | {o['noninferior_holm']} |" for o in ni["cells"]]
    t = r["target"]
    L += ["", "## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)", "",
          f"**{'MET' if t['R19_TARGET_MET'] else 'NOT MET'}**: (a) no 76-cell informational loss: {t['a_no_76_cell_informational_losses']}; (b) no comparator better on the excluded cells: {t['b_no_comparator_better_on_excluded_cells']}; "
          f"(c) 80-cell cross-check clean: {t['c_80_cell_crosscheck_clean']}.", "", "Informational losses (ML advantage, 95% CI):", ""]
    L += [f"- {x['metric']} vs {x['comparator']}: {x['ml_advantage']:.5g} [{x['ci95'][0]:.5g}, {x['ci95'][1]:.5g}]" for x in t["informational_losses"]] or ["- none"]
    L += ["", "Excluded cells: " + "; ".join(f"{k}: advantage {e['advantage']:.5g}, z {e['z']:.2f}" for k, e in t["excluded_cells"].items())]
    L += ["", "## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)", "",
          "| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {c['comparator']} | {c['metric']} | {c['diff_advantage_mean']:.5g} | [{c['ci95'][0]:.5g}, {c['ci95'][1]:.5g}] | {c['margin']} | {c['p_worse_tol']:.4f} | {c['p_worse_tol_holm']:.4f} | {c['significantly_worse_tol']} | {c['p_worse_holm']:.4f} | {c['significantly_worse']} | {('%.4f (%.4f)' % (c['p_noninferior'], c['p_noninferior_holm3'])) if 'p_noninferior' in c else ''} |"
          for c in r["paired_primary"]]
    L += ["", "## Windows", "", "```", json.dumps(r["windows"], indent=1), "```", "", "## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)", "",
          "| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |", "|---|---|---|---|---|---|"]
    for s, t in r["startup"].items():
        for a in ("variant", "R15"):
            x, y = t[a]["dashjs_throughput"], t[a]["dashjs_bola"]
            L.append(f"| {s} | {a} | {x['ml_advantage_s']:.4f} | [{x['ci95'][0]:.4f}, {x['ci95'][1]:.4f}] | {y['ml_advantage_s']:.4f} | [{y['ci95'][0]:.4f}, {y['ci95'][1]:.4f}] |")
    L += ["", "Mean startup (s): " + json.dumps({s: t["mean_startup_s"] for s, t in r["startup"].items()}), "",
          "## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)", ""]
    for s, t in r["paired_all_metrics"].items():
        L += [f"### {s} (n={t['n']}, recordings={t['n_recordings']})", "", "| metric | mean diff | 95% CI | p(worse) |", "|---|---|---|---|"]
        L += [f"| {m} | {x['mean_diff']:.5g} | [{x['ci95'][0]:.5g}, {x['ci95'][1]:.5g}] | {x['p_variant_worse']:.4f} |" for m, x in t["metrics"].items()] + [""]
    return "\n".join(L)


def main():
    v = sys.argv[1]
    b = int(sys.argv[sys.argv.index("--b") + 1]) if "--b" in sys.argv else 10000
    ml = S.load_rows(S.C / "runs" / "m" / f"conf_r19_{v}", v)
    base = S.load_rows(S.R18ROWS, S.R15)
    comps = {a: S.load_rows(S.R18ROWS, a) for a in S.COMPS}
    ids = sorted(base)
    assert len(ids) == N and set(ml) == set(ids) and all(set(c) == set(ids) for c in comps.values()), "row sets differ"
    half = sys.argv[sys.argv.index("--half") + 1] if "--half" in sys.argv else None      # A: i even, B: i odd (anti-overfitting split)
    n_eff = N
    if half:
        keep = [i for i in ids if (i % 2 == 0) == (half == "A")]
        ml, base, comps, ids, n_eff = {i: ml[i] for i in keep}, {i: base[i] for i in keep}, {a: {i: c[i] for i in keep} for a, c in comps.items()}, keep, len(keep)
    name = cand_name(v) + (f"_half{half}" if half else "")
    write_cand(name, ml, comps, n_eff)
    subprocess.run([sys.executable, "-I", str(G / "score_gate14.py"), "--cand", name, "--expect-n", str(n_eff), "--b", str(b), "--analysis-commit", "origin/main",
                    "--title", f"R19 simulator development check ({v}, none_j0, {n_eff} windows)"], cwd=G, check=True)
    d = G / "results" / name
    g = json.loads((d / "gate.json").read_text())
    assert g["analysis14_sha256"] == A14
    A, _ = SG.load_analysis("origin/main", d)
    boot = A.Boot([A.recording_of(ml[i]) for i in ids], b, SEED)
    prim = primary_cells(A, ml, base, comps, ids, boot)
    z = g["primary_z"]
    cc = g["analysis14_gate_crosscheck"]
    exc = {f"{t['comparator']}:{t['metric']}": {"advantage": t["advantage"], "z": t["z"], "ci95": t["ci95"], "comparator_significantly_better": bool(t["advantage"] < 0 and t["ci95"][1] < 0)}
           for t in g["excluded_cells_descriptive"]["tests"]}
    losses = g["w3_secondary_losses_informational"]
    target = {"a_no_76_cell_informational_losses": not losses, "informational_losses": losses, "b_no_comparator_better_on_excluded_cells": not any(e["comparator_significantly_better"] for e in exc.values()),
              "excluded_cells": exc, "c_80_cell_crosscheck_clean": cc["n_violations"] == 0, "secondary_cells_checked": g["secondary_cells_checked"]}
    target["R19_TARGET_MET"] = False
    ni = ni_bar(A, ml, comps, ids, boot)
    crit = {"gate_holds": bool(g["gate_holds"]), "all_z_ge_4": bool(len(z) == 10 and min(z.values()) >= Z_BAR),
            "not_worse_than_R15": not any(p["significantly_worse_tol"] for p in prim)}
    crit_strict = {**crit, "not_worse_than_R15": not any(p["significantly_worse"] for p in prim)}
    target["R19_TARGET_MET"] = bool(all(crit.values()) and target["a_no_76_cell_informational_losses"] and target["b_no_comparator_better_on_excluded_cells"] and target["c_80_cell_crosscheck_clean"])
    r = {"variant": v, "PASS": all(crit.values()), "NI_bar": ni, "DEV_READY": bool(all(crit.values()) and ni["all_noninferior_holm"]), "PASS_strict_old_rule": all(crit_strict.values()), "criterion_strict": crit_strict, "target": target, "criterion": crit, "analysis14_sha256": A14, "B": b, "seed": SEED,
         "gate": {"gate_holds": bool(g["gate_holds"]), "primary_all_rejected": g["primary_all_rejected"], "secondary_ok": bool(g["secondary_ok"]), "primary_z": z,
                  "min_z": min(z.values()), "family_size": cc["family_size"], "secondary_violations": cc["n_violations"], "violations": cc["violations"]},
         "paired_primary": prim, "paired_primary_n_significantly_worse": sum(p["significantly_worse_tol"] for p in prim), "paired_primary_n_significantly_worse_strict": sum(p["significantly_worse"] for p in prim),
         "paired_all_metrics": all_metrics(A, ml, base, ids, b), "startup": startup(A, ml, base, comps, ids, b),
         "windows": changed(ml, base, comps["dashjs_throughput"])}
    out = HERE / f"SIMCHECK_R19{v[3:]}{'_half' + half if half else ''}"
    out.with_suffix(".json").write_text(json.dumps(r, indent=1) + "\n")
    out.with_suffix(".md").write_text(md(r))
    rd = HERE / "results" / (v + (f"_half{half}" if half else ""))
    rd.mkdir(parents=True, exist_ok=True)
    for f in ("gate.json", "GATE.md"):
        shutil.copy(d / f, rd / f)
    print(json.dumps({"PASS": r["PASS"], **crit, "min_z": r["gate"]["min_z"], "secondary_violations": cc["n_violations"], "target_met": target["R19_TARGET_MET"], "n_informational_losses": len(losses),
                      "worse_cells": r["paired_primary_n_significantly_worse"], "PASS_strict_old": r["PASS_strict_old_rule"], "worse_cells_strict": r["paired_primary_n_significantly_worse_strict"]}))


if __name__ == "__main__":
    main()
