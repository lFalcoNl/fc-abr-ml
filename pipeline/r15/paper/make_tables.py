"""R15 paper results package: tables (descriptive; COMMITTED rows and gate outputs only, no new looks).

  python3 -I make_tables.py        -> MAIN_TABLE.md, ABLATION.md, REL_COMPARE_R15.md (regenerated with W3's rel15_table.py), tables.json

Sources (all on the branch, paths relative to pipeline/r14/w3):
  CONF  gate14/results/R15_CONF/gate.json   (the single CONF look: 600 windows, B 10000, analysis14 19fbb188 at 6f48192f)
  SEL   gate14/results_standin/s2d_r150/gate.json   (SEL Stage 2-D, N3c-B3 @ R15-0: 1200 windows, B 10000)
  Ablation rows: cand15/runs/m/* (D300: cand15/lists/d300.json, 200 slow + 100 normal; SEL 1200), ML instance = window i mod 5, K76, V4 + switch/rung-mix split.
Paired deltas: per-window cell − base, pooled 0.5 slow + 0.5 normal, recording-clustered bootstrap B 2000 seed 14 (the Stage-1 convention).
"""
from __future__ import annotations

import glob
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parents[1] / "r14" / "w3"
RUNS = W3 / "cand15" / "runs"
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"
PRIMARY_LABEL = {"yin_qoe_bitrate": "Yin QoE", "rebuffer_ratio": "rebuffer ratio", "vmaf_mean": "VMAF"}
COMP_LABEL = {"dashjs_throughput": "dash.js ThroughputRule", "dashjs_bola": "dash.js BOLA", "robustmpc": "RobustMPC", "fugu": "Fugu"}
SECONDARY = [("ssim_db_switch_part", "switch part |dSSIM| dB"), ("switch_count", "switches"), ("vmaf_p5", "VMAF p5"), ("ssim_db_mean", "SSIM dB mean"),
             ("startup_time_s", "startup s"), ("total_bytes", "total bytes"), ("redownload_bytes", "redownload bytes")]


def fmt(x: float, d: int = 4) -> str:
    return f"{x:+.{d}g}"


def gate_section(name: str, path: Path) -> tuple[list[str], dict]:
    g = json.loads(path.read_text())
    a = g["analysis"]
    L = [f"### {name}", "",
         f"{g['n_windows']} windows / {g['n_recordings']} recordings; B = {g['B']}; analysis14 {g['analysis14_sha256'][:16]} ({g['analysis14_ref']}). "
         f"Primary {g['primary_passed']}/{g['primary_of']} Holm-rejected; min z {g['primary_min_z']:.2f}; secondary_ok {g['secondary_ok']}; **gate_holds {g['gate_holds']}**.", "",
         "| comparator | metric | ML | comparator | ML advantage | 95% CI | z | Holm reject |", "|---|---|---|---|---|---|---|---|"]
    for t in a["primary"]:
        L.append(f"| {COMP_LABEL[t['comparator']]} | {PRIMARY_LABEL[t['metric']]} | {t['ml_mean']:.4g} | {t['comparator_mean']:.4g} | {fmt(t['advantage'])} | "
                 f"[{t['ci95'][0]:+.4g}, {t['ci95'][1]:+.4g}] | {t['z']:.2f} | {t['reject']} |")
    for t in g["excluded_cells_descriptive"]["tests"]:
        L.append(f"| {COMP_LABEL[t['comparator']]} | {PRIMARY_LABEL[t['metric']]} (excluded, descriptive) | {t['ml_mean']:.4g} | {t['comparator_mean']:.4g} | {fmt(t['advantage'])} | "
                 f"[{t['ci95'][0]:+.4g}, {t['ci95'][1]:+.4g}] | {t['z']:.2f} | – |")
    sec = a["secondary"]["metrics"]
    L += ["", "Selected secondary cells (ML advantage, + = ML better; lower-better metrics oriented; 95% CI):", "",
          "| metric | " + " | ".join(COMP_LABEL[c] for c in COMP_LABEL) + " |", "|---|" + "---|" * len(COMP_LABEL)]
    for m, lab in SECONDARY:
        if m not in sec:
            continue
        adv = sec[m]["ml_advantage"]
        sc = 1e-6 if "bytes" in m else 1.0
        unit = " (MB)" if "bytes" in m else ""
        cells = [f"{adv[c]['mean'] * sc:+.3g} [{adv[c]['ci95'][0] * sc:+.3g}, {adv[c]['ci95'][1] * sc:+.3g}]" for c in COMP_LABEL]
        L.append(f"| {lab}{unit} (ML {sec[m]['arms']['ml']['mean'] * sc:.4g}) | " + " | ".join(cells) + " |")
    L.append("")
    return L, {"gate_holds": g["gate_holds"], "min_z": g["primary_min_z"], "primary": a["primary"], "excluded": g["excluded_cells_descriptive"]["tests"]}


def rows(pattern, imod: bool = True) -> dict:
    out = {}
    pats = pattern if isinstance(pattern, list) else [pattern]
    for f in [x for p in pats for x in glob.glob(str(RUNS / p))]:
        for line in open(f):
            if line.strip():
                r = json.loads(line)
                if imod and "seed" in r and r["seed"] != r["i"] % 5:
                    continue
                out[r["i"]] = r
    return out


def paired(a: dict, b: dict, ids: list, st: np.ndarray, rec: np.ndarray, f: str, sign: float, scale: float = 1.0):
    d = np.array([sign * (b[i]["m"][f] - a[i]["m"][f]) * scale for i in ids])
    rng = np.random.default_rng(14)
    tot, est = np.zeros(2000), 0.0
    for s in (True, False):
        m = st == s
        u, inv = np.unique(rec[m], return_inverse=True)
        sums, cnt = np.bincount(inv, weights=d[m]), np.bincount(inv).astype(float)
        idx = rng.integers(0, len(u), (2000, len(u)))
        tot += 0.5 * sums[idx].sum(1) / cnt[idx].sum(1)
        est += 0.5 * d[m].mean()
    return float(est), float(np.percentile(tot, 2.5)), float(np.percentile(tot, 97.5))


ABL_METRICS = [("Yin", "yin_qoe_bitrate", 1.0, 1.0), ("VMAF", "vmaf_mean", 1.0, 1.0), ("rebuffer", "rebuffer_ratio", -1.0, 1.0),
               ("switch part", "ssim_db_switch_part", -1.0, 1.0), ("total MB", "total_bytes", 1.0, 1e-6), ("redownload MB", "redownload_bytes", 1.0, 1e-6)]


def ablation() -> tuple[list[str], dict]:
    chains = {
        "D300 (cand15/lists/d300.json; every step on the R15-0 forecaster except the first row's base)": (
            "lists/d300.json", [
                ("R14 pick @f100", f"m/d300_s1fix_f100k76/{P}.s*of4.jsonl"),
                ("R14 pick @R15-0 (forecaster only)", f"m/d300_r15c_r150k76/{P}.s*of4.jsonl"),
                ("+ N3 (rung, fastSwitch on/off) action", f"m/d300_n7p_r150k76/{P}_fs.s*of4.jsonl"),
                ("+ N3c switch cost κ5.59 (first step)", f"m/d300_r15c_r150k76/{P}_fs_swk5.59.s*of4.jsonl"),
                ("+ N3c-B re-download price v1", f"m/d300_r15c_r150k76/{P}_fs_swk5.59_rdk0.000529.s*of4.jsonl"),
                ("N8: consistent κ in every rollout step, κ9.7", f"m/d300_n8_r150k76/{P}_fs_swk9.7_rdk0.000529_swr.s*of4.jsonl"),
                ("N3c-B3 = N8 + total-kbit price 0.000126 (R15; calA ∪ verB halves, calA was its calibration half)",
                 [f"m/d300_calA_n8_r150k76/{P}_fs_swk9.7_rdk0.000529_swr_tbk0.000126.s*of4.jsonl",
                  f"m/d300_verB_r150k76/{P}_fs_swk9.7_rdk0.000529_swr_tbk0.000126.s*of4.jsonl"])]),
        "SEL 1200 (no SEL rows exist for 'pick @R15-0' and 'N3'; those steps are skipped)": (
            "lists/sel.json", [
                ("R14 pick @f100", f"sel_v2imod_relk76/rel_R14b_pick_f100.s*of4.jsonl"),
                ("N3c κ5.59 @R15-0", f"m/sel_s2_r150k76/{P}_fs_swk5.59.s*of4.jsonl"),
                ("N3c-B v1 @R15-0", f"m/sel_s2b_r150k76/{P}_fs_swk5.59_rdk0.000529.s*of4.jsonl"),
                ("N8 κ9.7 @R15-0", f"m/sel_s2c_r150k76/{P}_fs_swk9.7_rdk0.000529_swr.s*of4.jsonl"),
                ("N3c-B3 @R15-0 (R15)", f"m/sel_s2d_r150k76/{P}_fs_swk9.7_rdk0.000529_swr_tbk0.000126.s*of4.jsonl")])}
    L = ["# R15 ablation chain", "",
         "Each row is one step. 'step' = paired delta vs the previous row; 'vs R14' = paired delta vs the first row (the R14 release, the pick @ f100).",
         "+ = better for Yin, VMAF, rebuffer and switch part; bytes are ML − base (+ = more data). Pooled 0.5 slow + 0.5 normal; recording-clustered bootstrap 95% CI.", ""]
    out = {}
    for title, (lst, steps) in chains.items():
        wins = json.loads((W3 / "cand15" / lst).read_text())["windows"]
        ids = [w["i"] for w in wins]
        st = np.array([w["stratum"] == "slow" for w in wins])
        rec = np.array([w["name"].split("#")[0] for w in wins])
        R = [(lab, rows(p)) for lab, p in steps]
        for lab, r in R:
            missing = [i for i in ids if i not in r]
            assert not missing, (lab, len(missing))
        L += [f"## {title}", "", "| step | " + " | ".join(f"{m} step | {m} vs R14" for m, *_ in ABL_METRICS) + " |",
              "|---|" + "---|---|" * len(ABL_METRICS)]
        out[title] = []
        for j, (lab, r) in enumerate(R):
            cells, rowd = [], {"step": lab}
            for m, f, sg, sc in ABL_METRICS:
                if j == 0:
                    lev = np.mean([r[i]["m"][f] * sc for i in ids])
                    cells += [f"level {lev:.4g}", "–"]
                    continue
                e1, l1, h1 = paired(R[j - 1][1], r, ids, st, rec, f, sg, sc)
                e0, l0, h0 = paired(R[0][1], r, ids, st, rec, f, sg, sc)
                cells += [f"{e1:+.3g} [{l1:+.3g}, {h1:+.3g}]", f"{e0:+.3g} [{l0:+.3g}, {h0:+.3g}]"]
                rowd[m] = {"step": [e1, l1, h1], "vs_R14": [e0, l0, h0]}
            L.append(f"| {lab} | " + " | ".join(cells) + " |")
            out[title].append(rowd)
        L.append("")
    return L, out


def main() -> None:
    L = ["# R15 main results (sim15; ML = N3c-B3 @ R15-0, frozen 3bf9ee73)", "",
         "Registered family: 10 one-sided superiority tests (Holm), recording-clustered paired bootstrap of analysis14, ML instance = window i mod 5, pooled 0.5 slow + 0.5 normal.",
         "Excluded cells (owner, DECISIONS 2026-11-05 14:10Z) are descriptive and outside Holm. Gate = all 10 Holm-rejected AND no comparator significantly better on any gated secondary cell.", ""]
    l1, conf = gate_section("CONF (the single confirmatory look, 600 windows)", W3 / "gate14" / "results" / "R15_CONF" / "gate.json")
    l2, sel = gate_section("SEL (selection set, Stage 2-D, 1200 windows)", W3 / "gate14" / "results_standin" / "s2d_r150" / "gate.json")
    (HERE / "MAIN_TABLE.md").write_text("\n".join(L + l1 + l2) + "\n")
    la, abl = ablation()
    (HERE / "ABLATION.md").write_text("\n".join(la) + "\n")
    out = subprocess.run([sys.executable, "-I", str(W3 / "cand15" / "rel15_table.py"), str(HERE / "REL_COMPARE_R15.md")], capture_output=True, text=True, cwd=W3 / "cand15")
    assert out.returncode == 0, out.stderr[-2000:]
    (HERE / "tables.json").write_text(json.dumps({"conf": conf, "sel": sel, "ablation": abl}, indent=1, default=float))
    print("MAIN_TABLE.md, ABLATION.md, REL_COMPARE_R15.md, tables.json written")


if __name__ == "__main__":
    main()
