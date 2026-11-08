"""R19 §6 simulator CONF SCORER (PRE-FREEZE, NOT REGISTERED).  Port of r18/score_r18_sim.py.  SEALED: refuses unless `--unblocked` AND the DECISIONS file of
origin/main has a header line "## ... R19 verdict unblocked ..." (written by the coordinator after BOTH the browser run and this simulator run are complete).
Nothing is read or printed from the rows before that.

Per ML slot (r19n = `ml`, the TESTED arm; r15 = `ml_r15`, frozen R15, DESCRIPTIVE): gate14/results/R19_CONF_none_<slot>/{ml,dashjs_throughput,dashjs_bola,
released_robustmpc,released_fugu}.jsonl.gz (the slot's rows as `ml` + the SAME four comparator rows), then
  score_gate14.py --cand R19_CONF_none_<slot> --expect-n 6000 --b 10000 --seed 19050 --analysis-commit origin/main   (analysis14 sha asserted 19fbb188...)
Simulator bar (binding, slot r19n only; R19_PREREG §3) = r19_bar.run_bar('simulator', ...): all 10 primaries Holm-rejected with z >= 4 AND the 12 non-inferiority cells
(startup 0.25 s, stall_count 0.05, vmaf_p5 1.0 vs each comparator, pooled) Holm-met (r19_bar.ni_bar, B 10000, seed 19050).  analysis14's gate_holds / secondary_ok / the 80-cell family are
reported, not part of the bar.  The r15 slot gets the same numbers for information only (its `sim_bar_pass` is labelled DESCRIPTIVE and decides nothing).
Then the DESCRIPTIVE paired R19n - R15 table on EVERY analysis14 metric (pooled / slow / normal; recording-clustered paired bootstrap, B 10000, seed 19050; mean, 95% CI, one-sided p
that R19n is worse).
  python3 -I r19/score_r19_sim.py --unblocked [--b 10000]     -> gate14/results/R19_CONF_none_*/, r19/CONF19_SIM.json, r19/CONF19_SIM.md"""
import gzip
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
ROOT = W3.parents[2]
G = W3 / "gate14"
sys.path[:0] = [str(HERE), str(G), str(ROOT / "pipeline" / "r19")]
import conf_r19 as CF  # noqa: E402
import r19_bar as BAR  # noqa: E402

A14 = "19fbb1887094aec97f8317747ae72c9750a47d469c4044195d8ee4e5d10dd240"
SEED = 19050
N = CF.N
BINDING_SLOT = "r19n"


def unblocked_line() -> str | None:
    """The first DECISIONS header (origin/main) containing 'R19 verdict unblocked', else None."""
    subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", "main"], capture_output=True)
    txt = subprocess.run(["git", "-C", str(ROOT), "show", "origin/main:DECISIONS.md"], capture_output=True, text=True).stdout
    return next((ln for ln in txt.splitlines() if ln.startswith("## ") and "R19 verdict unblocked" in ln), None)


def guard():
    if "--unblocked" not in sys.argv:
        raise SystemExit("score_r19_sim: SEALED (prereg §6): needs --unblocked after the coordinator's 'R19 verdict unblocked'")
    if unblocked_line() is None:
        raise SystemExit("score_r19_sim: REFUSED: no DECISIONS header 'R19 verdict unblocked' on origin/main")


def write_cand(name, ml, comps, n, base=None):
    d = (base or G / "results") / name
    d.mkdir(parents=True, exist_ok=True)
    for arm, rows in [("ml", ml)] + list(comps.items()):
        assert len(rows) == n, (name, arm, len(rows))
        assert all(not r["m"].get("unscored") and "ssim_db_switch_part" in r["m"] for r in rows.values()), arm
        with gzip.open(d / f"{arm}.jsonl.gz", "wt") as g:
            for i in sorted(rows):
                r = dict(rows[i])
                r["slow"] = r["stratum"] == "slow"
                g.write(json.dumps(r) + "\n")
    return d


def paired_all(A, ml, base, ids, b, seed=SEED):
    """R19n (ml) - R15 (base) on EVERY analysis14 metric, pooled / slow / normal: mean difference, 95% CI, one-sided p that R19n is WORSE (analysis14's convention
    p = (1 + #{bootstrap mean on the 'worse' side}) / (B + 1)).  Descriptive only."""
    metrics = [*A.PRIMARY, *A.SECONDARY, *A.DESCRIPTIVE_SECONDARY]
    res = {}
    for s in ("pooled", "slow", "normal"):
        sel = [i for i in ids if s == "pooled" or ml[i]["stratum"] == s]
        if len({A.recording_of(ml[i]) for i in sel}) < 2:
            continue
        boot = A.Boot([A.recording_of(ml[i]) for i in sel], b, seed)
        jobs, names = [], []
        for m in metrics:
            d = BAR.vec(A, ml, sel, m) - BAR.vec(A, base, sel, m)
            if np.isnan(d).all():
                continue
            jobs.append(d)
            names.append(m)
        res[s] = {"n": len(sel), "n_recordings": boot.k, "metrics": {}}
        for m, d, bm in zip(names, jobs, boot.means_many(jobs)):
            lower = m in A.LOWER_BETTER
            worse = (1 + int(np.sum(bm <= 0.0))) / (len(bm) + 1) if lower else (1 + int(np.sum(bm >= 0.0))) / (len(bm) + 1)
            res[s]["metrics"][m] = {"mean_diff": float(np.nanmean(d)), "ci95": A._ci(bm), "p_variant_worse": worse, "lower_better": lower, "n": int((~np.isnan(d)).sum())}
    return res


def score_slot(slot, ml, comps, ids, A, b, n, base, standin, analysis_ref):
    """One slot: the five-arm score_gate14 call + the 12 NI cells + the run bar.  -> dict."""
    import score_gate14 as SG
    name = f"R19_CONF_none_{slot}"
    d = write_cand(name, ml, comps, n, base)
    subprocess.run([sys.executable, "-I", str(G / "score_gate14.py"), "--cand", name, "--expect-n", str(n), "--b", str(b), "--seed", str(SEED), "--analysis-commit", analysis_ref,
                    *(["--standin"] if standin else []), "--title", f"R19 simulator CONF ({slot}, none_j0, {n} windows)"], cwd=G, check=True)
    g = json.loads(((G / "results_standin" / name) if standin else d).joinpath("gate.json").read_text())
    assert g["analysis14_sha256"] == A14 and g["seed"] == SEED
    z = g["primary_z"]
    assert len(z) == 10
    boot = A.Boot([A.recording_of(ml[i]) for i in ids], b, SEED)
    ni = BAR.ni_bar(A, ml, comps, ids, boot)
    bar = BAR.run_bar("simulator", g["primary_all_rejected"], z, ni)
    se = next(((o["advantage"] - o["lower95_onesided"]) / 1.6449 for o in ni["cells"] if (o["comparator"], o["metric"]) == ("dashjs_bola", "stall_count")), None)
    return {"slot": slot, "config": CF.SLOTS[slot], "role": "TESTED (binding)" if slot == BINDING_SLOT else "DESCRIPTIVE (decides nothing)", "z": z, "min_z": min(z.values()),
            "primary_all_rejected": bool(g["primary_all_rejected"]), "bar": bar, "sim_bar_pass": bool(bar["bar_pass"]), "ni": ni, "ni_stall_vs_bola_power": BAR.ni_power(se, 0.05, (0.042, 0.02, 0.0, -0.02)),
            "gate_holds_informational": bool(g["gate_holds"]), "secondary_ok_informational": bool(g["secondary_ok"]), "secondary_losses_informational": g["w3_secondary_losses_informational"],
            "analysis14_crosscheck_informational": g["analysis14_gate_crosscheck"]}


def markdown(res):
    L = ["# R19 simulator CONF (none_j0, N=%d)" % N, ""]
    for slot, a in res["arms"].items():
        b = a["bar"]
        L += [f"## slot {slot} [{a['role']}]  sim bar: **{'PASS' if a['sim_bar_pass'] else 'FAIL'}** (primaries {b['primaries_pass']}, NI {b['ni_pass']}); min z {a['min_z']:.3f}", "",
              "| comparator | metric | margin | advantage | lower 95% | headroom | Holm p | NI |", "|---|---|---|---|---|---|---|---|"]
        L += [f"| {o['comparator']} | {o['metric']} | {o['margin']} | {o['advantage']:.4g} | {o['lower95_onesided']:.4g} | {o['headroom']:.4g} | {o['p_holm']:.4f} | {o['noninferior_holm']} |" for o in a["ni"]["cells"]] + [""]
    for s in ("pooled", "slow", "normal"):
        t = res.get("paired", {}).get(s) if isinstance(res.get("paired"), dict) else None
        if not t:
            continue
        L += [f"## paired R19n - R15, {s} (n={t['n']}, recordings={t['n_recordings']}), all metrics (descriptive)", "", "| metric | mean diff | 95% CI | p (R19n worse) |", "|---|---|---|---|"]
        L += [f"| {m} | {v['mean_diff']:.6g} | [{v['ci95'][0]:.6g}, {v['ci95'][1]:.6g}] | {v['p_variant_worse']:.4f} |" for m, v in t["metrics"].items()] + [""]
    return "\n".join(L)


def score(b=10000, n=N, base=None, standin=False, analysis_ref="origin/main"):
    import score_gate14 as SG
    comps = {a: CF.load("none_j0", k) for a, k in CF.COMPS.items()}
    ids = sorted(comps["dashjs_bola"])
    assert all(sorted(c) == ids and len(c) == n for c in comps.values()), "comparator rows incomplete"
    A, _ = SG.load_analysis(analysis_ref, G)
    out, rows = {}, {}
    for slot, cfg in CF.SLOTS.items():
        ml = CF.load("none_j0", cfg)
        assert sorted(ml) == ids, (slot, len(ml))
        rows[slot] = ml
        out[slot] = score_slot(slot, ml, comps, ids, A, b, n, base, standin, analysis_ref)
    res = {"arms": out, "binding_slot": BINDING_SLOT, "sim_bar_pass": out[BINDING_SLOT]["sim_bar_pass"], "analysis14_sha256": A14, "B": b, "seed": SEED, "n": n,
           "r19_bar_sha256": __import__("hashlib").sha256((ROOT / "pipeline" / "r19" / "r19_bar.py").read_bytes()).hexdigest(),
           "paired": paired_all(A, rows[BINDING_SLOT], rows["r15"], ids, b, SEED)}
    return res


def main():
    guard()
    b = int(sys.argv[sys.argv.index("--b") + 1]) if "--b" in sys.argv else 10000
    res = score(b)
    (HERE / "CONF19_SIM.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    (HERE / "CONF19_SIM.md").write_text(markdown(res))
    print(json.dumps({"sim_bar_pass": res["sim_bar_pass"], **{s: {"min_z": a["min_z"], "bar": a["bar"]["bar_pass"]} for s, a in res["arms"].items()}}))


if __name__ == "__main__":
    main()
