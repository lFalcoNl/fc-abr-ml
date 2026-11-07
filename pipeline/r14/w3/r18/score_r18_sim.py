"""R18 §5 simulator CONF SCORER (PRE-FREEZE, NOT REGISTERED).  SEALED: refuses unless `--unblocked` AND the DECISIONS file of origin/main has a header
line "## ... R18 verdict unblocked ..." (written by the coordinator after BOTH the browser run and this simulator run are complete).  Nothing is read
or printed from the rows before that.
Per ML arm (slot r15 = frozen R15, slot r18c = R18c; only r15 if R18c == R15): gate14/results/R18_CONF_none_<slot>/{ml,dashjs_throughput,dashjs_bola,
released_robustmpc,released_fugu}.jsonl.gz (the arm's rows as `ml` + the SAME four comparator rows), then
  score_gate14.py --cand R18_CONF_none_<slot> --expect-n 4000 --b 10000 --analysis-commit origin/main   (analysis14 sha asserted 19fbb188...)
sim bar per arm = gate_holds AND min z >= 4 on the 10 primaries (§2).  Then the DESCRIPTIVE paired R18c - R15 table (only if both slots exist):
dVMAF (vmaf_mean), dYin (yin_qoe_bitrate), dRebuffer (rebuffer_ratio) pooled / slow / normal, recording-clustered paired bootstrap (analysis14.Boot,
B 10000, seed 14050), 95% CI (two-sided percentile) + one-sided 95% bounds, and the "R18c better than R15" label of §4b.3:
  true iff R18c passes the sim bar AND slow-window dRebuffer mean < 0 with its one-sided 95% upper bound < 0 AND pooled dVMAF >= -0.05 AND the
  one-sided 95% lower bound of pooled dYin >= -0.5% of R15's mean Yin (the two-sided-CI variant is reported next to it).  Descriptive only.
  python3 -I r18/score_r18_sim.py --unblocked [--b 10000]     -> gate14/results/R18_CONF_none_*/, r18/CONF18_SIM.json, r18/CONF18_SIM.md"""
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
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(G))
import conf_r18 as CF  # noqa: E402

A14 = "19fbb1887094aec97f8317747ae72c9750a47d469c4044195d8ee4e5d10dd240"
SEED = 14050
METRICS = (("vmaf_mean", "dVMAF"), ("yin_qoe_bitrate", "dYin"), ("rebuffer_ratio", "dRebuffer"))
VMAF_FLOOR, YIN_FRAC = -0.05, 0.005


def unblocked_line() -> str | None:
    """The first DECISIONS header (origin/main) containing 'R18 verdict unblocked', else None."""
    subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", "main"], capture_output=True)
    txt = subprocess.run(["git", "-C", str(ROOT), "show", "origin/main:DECISIONS.md"], capture_output=True, text=True).stdout
    return next((ln for ln in txt.splitlines() if ln.startswith("## ") and "R18 verdict unblocked" in ln), None)


def guard():
    if "--unblocked" not in sys.argv:
        raise SystemExit("score_r18_sim: SEALED (prereg §6 / G13): needs --unblocked after the coordinator's 'R18 verdict unblocked'")
    if unblocked_line() is None:
        raise SystemExit("score_r18_sim: REFUSED: no DECISIONS header 'R18 verdict unblocked' on origin/main")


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


def paired(a_rows, b_rows, b=10000, seed=SEED, A=None):
    """R18c (a) - R15 (b), per metric pooled / slow / normal; recording-clustered paired bootstrap on the shared windows."""
    assert set(a_rows) == set(b_rows)
    ids = sorted(a_rows)
    cl = {s: [A.recording_of(a_rows[i]) for i in ids if (a_rows[i]["stratum"] == s or s == "pooled")] for s in ("pooled", "slow", "normal")}
    out = {}
    for s in ("pooled", "slow", "normal"):
        sel = [i for i in ids if s == "pooled" or a_rows[i]["stratum"] == s]
        boot = A.Boot(cl[s], b, seed)
        d = {m: np.array([A._metric(a_rows[i]["m"], m) - A._metric(b_rows[i]["m"], m) for i in sel]) for m, _ in METRICS}
        bm = boot.means_many([d[m] for m, _ in METRICS])
        out[s] = {"n": len(sel), "n_recordings": boot.k}
        for (m, lab), dist in zip(METRICS, bm):
            out[s][lab] = {"mean": float(d[m].mean()), "ci95": A._ci(dist), "lower95_onesided": float(np.quantile(dist, 0.05)),
                           "upper95_onesided": float(np.quantile(dist, 0.95))}
    yin_r15 = float(np.mean([A._metric(b_rows[i]["m"], "yin_qoe_bitrate") for i in ids]))
    return out, yin_r15


def label(tab, yin_r15, r18c_pass):
    thr = -YIN_FRAC * yin_r15
    c = {"r18c_passes_sim_bar": bool(r18c_pass),
         "slow_dRebuffer_mean_lt_0_and_upper95_lt_0": bool(tab["slow"]["dRebuffer"]["mean"] < 0 and tab["slow"]["dRebuffer"]["upper95_onesided"] < 0),
         "pooled_dVMAF_ge_-0.05": bool(tab["pooled"]["dVMAF"]["mean"] >= VMAF_FLOOR),
         "pooled_dYin_lower95_onesided_ge_-0.5pct_R15_mean_Yin": bool(tab["pooled"]["dYin"]["lower95_onesided"] >= thr)}
    two = bool(tab["pooled"]["dYin"]["ci95"][0] >= thr)
    return {"conditions": c, "label_R18c_better_than_R15": all(c.values()), "yin_threshold": thr, "R15_mean_yin": yin_r15,
            "variant_two_sided_yin_lower": all([*list(c.values())[:3], two])}


def markdown(res):
    L = ["# R18 simulator CONF (none_j0, N=4000): descriptive paired R18c - R15", ""]
    for s in ("pooled", "slow", "normal"):
        t = res["paired"][s]
        L += [f"## {s} (n={t['n']}, recordings={t['n_recordings']})", "", "| metric | mean diff | 95% CI | one-sided 95% lower | one-sided 95% upper |", "|---|---|---|---|---|"]
        L += [f"| {lab} | {t[lab]['mean']:.6g} | [{t[lab]['ci95'][0]:.6g}, {t[lab]['ci95'][1]:.6g}] | {t[lab]['lower95_onesided']:.6g} | {t[lab]['upper95_onesided']:.6g} |"
              for _, lab in METRICS] + [""]
    L += ["## 'R18c better than R15' label (prereg §4b.3, descriptive)", "", "```", json.dumps(res["label"], indent=1), "```"]
    return "\n".join(L)


def score(b=10000, n=CF.N, base=None, standin=False, analysis_ref="origin/main"):
    comps = {a: CF.load("none_j0", k) for a, k in CF.COMPS.items()}
    ids = set(comps["dashjs_bola"])
    assert all(set(c) == ids and len(c) == n for c in comps.values()), "comparator rows incomplete"
    out, rows = {}, {}
    for slot, cfg in CF.SLOTS.items():
        ml = CF.load("none_j0", cfg)
        assert set(ml) == ids, (slot, len(ml))
        rows[slot] = ml
        name = f"R18_CONF_none_{slot}"
        d = write_cand(name, ml, comps, n, base)
        subprocess.run([sys.executable, "-I", str(G / "score_gate14.py"), "--cand", name, "--expect-n", str(n), "--b", str(b), "--analysis-commit", analysis_ref,
                        *(["--standin"] if standin else []), "--title", f"R18 simulator CONF ({slot}, none_j0, {n} windows)"], cwd=G, check=True)
        g = json.loads((d / "gate.json").read_text()) if not standin else json.loads((G / "results_standin" / name / "gate.json").read_text())
        assert g["analysis14_sha256"] == A14
        z = g["primary_z"]
        assert len(z) == 10
        out[slot] = {"config": cfg, "z": z, "gate_holds": bool(g["gate_holds"]), "secondary_ok": bool(g["secondary_ok"]), "min_z": min(z.values()),
                     "sim_bar_pass": bool(g["gate_holds"]) and min(z.values()) >= 4.0}
    res = {"arms": out, "analysis14_sha256": A14, "B": b, "seed": SEED}
    if "r18c" in rows:
        import score_gate14 as SG
        A, _ = SG.load_analysis(analysis_ref, G)
        tab, yin = paired(rows["r18c"], rows["r15"], b, SEED, A)
        res["paired"], res["label"] = tab, label(tab, yin, out["r18c"]["sim_bar_pass"])
    else:
        res["paired"] = res["label"] = "R18c == R15: no paired table"
    return res


def main():
    guard()
    b = int(sys.argv[sys.argv.index("--b") + 1]) if "--b" in sys.argv else 10000
    res = score(b)
    (HERE / "CONF18_SIM.json").write_text(json.dumps(res, indent=1) + "\n")
    if isinstance(res["paired"], dict):
        (HERE / "CONF18_SIM.md").write_text(markdown(res))
    print(json.dumps({s: {"sim_bar_pass": a["sim_bar_pass"], "min_z": a["min_z"]} for s, a in res["arms"].items()}))


if __name__ == "__main__":
    main()
