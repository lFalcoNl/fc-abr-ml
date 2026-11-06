"""R15 release comparison (pipeline/r15/AUDIT_RELEASES_R9_R14.md section 5 'Release comparison'; owner decision 2026-11-06T02:11Z: R15 = N3c-B3).
Identical conditions: sim15, SEL 1200, imod, K76, V4 scoring with the switch/rung-mix split, mode-c Fugu.  Arms: R9 r9i, R10 r10b, R11/R13 r11c (one arm),
R14 = the pick @ f100 (sw15 extra row), R15 = N3c-B3 @ R15-0 (runs/m/sel_s2d_r150k76); N8 kappa 9.7 @ R15-0 descriptive; 4 comparators.  R12 r12b is NOT in the
release harness (branch-only release, no policy wrapper here) -> omitted, disclosed.  Old releases run through the policy wrapper (a transplant: tuned for
4.004-s segments and linear QoE), so they are descriptive; only R15 vs the R14 pick decides advancement (section 6 condition 2).
Tables: (1) levels slow / normal / pooled; (2) stall tails (p90 / p99 / max of per-window stall seconds, slow and normal); (3) paired deltas vs the R14 pick with
recording-clustered bootstrap 95% CI (B 2000, seed 14); (4) advancement check R15 vs R14 pick: better on >= 1 binding metric, no significant regression on Yin /
rebuffer / VMAF / switch part / stall p90 / stall p99 (tail CIs: recording bootstrap of the quantile difference).   python3 -I rel15_table.py [OUT.md]"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage0  # noqa: E402

R = HERE / "runs"
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr"
PICK = "R14 pick @f100"
ARMS = [("R9 r9i", "sel_v2imod_relk76/rel_R9_r9i.s*of4.jsonl"), ("R10 r10b", "sel_v2imod_relk76/rel_R10_r10b.s*of4.jsonl"),
        ("R11/R13 r11c", "sel_v2imod_relk76/rel_R11R13_r11c.s*of4.jsonl"), ("R14 sw15 (extra row)", "sel_v2imod_relk76/rel_R14a_sw15.s*of4.jsonl"),
        (PICK, "sel_v2imod_relk76/rel_R14b_pick_f100.s*of4.jsonl"), ("R15 N3c-B3 @R15-0", f"m/sel_s2d_r150k76/{P}_tbk0.000126.s*of4.jsonl"),
        ("N8 k9.7 @R15-0 (descr.)", f"m/sel_s2c_r150k76/{P}.s*of4.jsonl")]
COMPS = [("Thr", "sel_v2k76imod/dashjs_throughput.s*"), ("BOLA", "sel_v2k76imod/dashjs_bola.s*"), ("RobustMPC", "sel_v2k76imod/released_robustmpc.s*"),
         ("Fugu (mode c)", "sel_v2_x1ck76/released_fugu.s*")]


def reversals(row):
    rg = stage0.v4_rungs(row)
    d = [np.sign(b - a) for a, b in zip(rg, rg[1:]) if b != a]
    return float(sum(1 for a, b in zip(d, d[1:]) if a != b))


MET = [("VMAF", lambda r: r["m"]["vmaf_mean"], 1), ("reb", lambda r: r["m"]["rebuffer_ratio"], -1), ("Yin", lambda r: r["m"]["yin_qoe_bitrate"], 1),
       ("switch part dB", lambda r: r["m"]["ssim_db_switch_part"], -1), ("rung-mix dB", lambda r: r["m"]["ssim_db_rungmix_part"], -1),
       ("sw/min", lambda r: r["m"]["switch_count"] / (r["m"]["n_segments"] * 2.0 / 60.0), -1), ("reversals", reversals, -1),
       ("redownload MB", lambda r: r["m"]["redownload_bytes"] / 1e6, -1), ("total MB", lambda r: r["m"]["total_bytes"] / 1e6, -1)]


def load(pat):
    rows = {}
    for f in glob.glob(str(R / pat)):
        if f.endswith(".manifest.json"):
            continue
        for line in open(f):
            r = json.loads(line)
            rows[r["i"]] = r
    return rows


def main():
    data = {lab: load(p) for lab, p in ARMS + COMPS}
    pick = data[PICK]
    ids = sorted(pick)
    assert len(ids) == 1200, len(ids)
    for lab, d in data.items():
        assert sorted(d) == ids, (lab, len(d))
    slow = np.array([pick[i]["stratum"] == "slow" for i in ids])
    recs = [pick[i]["name"].split("#")[0] for i in ids]
    ur = sorted(set(recs))
    idx = np.array([ur.index(r) for r in recs])
    rng = np.random.default_rng(14)
    draws = [rng.integers(0, len(ur), len(ur)) for _ in range(2000)]
    W = np.stack([np.bincount(dr, minlength=len(ur))[idx].astype(float) for dr in draws])
    by_rec = [np.flatnonzero(idx == j) for j in range(len(ur))]

    def pooled(x, w=None):
        w = np.ones(len(x)) if w is None else w
        return 0.5 * (w[..., slow] @ x[slow]) / w[..., slow].sum(-1) + 0.5 * (w[..., ~slow] @ x[~slow]) / w[..., ~slow].sum(-1)

    def tail(x, q, mask):
        return float(np.quantile(x[mask], q)) if q < 1 else float(x[mask].max())

    val = {lab: {n: np.array([f(d[i]) for i in ids], float) for n, f, _ in MET} for lab, d in data.items()}
    stall = {lab: np.array([d[i]["m"]["stall_duration_s"] for i in ids], float) for lab, d in data.items()}
    L = ["# R15 release comparison (sim15, SEL 1200 imod, K76, V4 + switch/rung-mix split; Fugu mode c)", "",
         "R12 r12b omitted (not in the release harness). Old releases are transplants (descriptive); only R15 vs the R14 pick decides advancement.", "",
         "## 1. Levels (slow / normal / pooled 50/50)", "", "| arm | " + " | ".join(n for n, _, _ in MET) + " |", "|---|" + "---|" * len(MET)]
    for lab in data:
        cells = []
        for n, _, _ in MET:
            x = val[lab][n]
            fmt = "{:.4f}" if abs(x.mean()) < 1 else "{:.2f}"
            cells.append(" / ".join(fmt.format(v) for v in (x[slow].mean(), x[~slow].mean(), pooled(x))))
        L.append(f"| {lab} | " + " | ".join(cells) + " |")
    L += ["", "## 2. Stall tails (per-window stall seconds): p90 / p99 / max", "", "| arm | slow | normal |", "|---|---|---|"]
    for lab in data:
        s = stall[lab]
        L.append(f"| {lab} | " + " | ".join(" / ".join(f"{tail(s, q, m):.2f}" for q in (0.9, 0.99, 1.0)) for m in (slow, ~slow)) + " |")
    L += ["", f"## 3. Paired deltas vs {PICK} (arm - pick; + = arm larger), pooled, clustered 95% CI", "", "| arm | " + " | ".join(n for n, _, _ in MET) + " |",
          "|---|" + "---|" * len(MET)]
    for lab in data:
        if lab == PICK:
            continue
        cells = []
        for n, _, _ in MET:
            x = val[lab][n] - val[PICK][n]
            lo, hi = np.percentile(pooled(x, W), [2.5, 97.5])
            fmt = "{:+.4f}" if max(abs(lo), abs(hi)) < 1 else "{:+.2f}"
            cells.append(f"{fmt.format(pooled(x))} [{fmt.format(lo)}, {fmt.format(hi)}]")
        L.append(f"| {lab} | " + " | ".join(cells) + " |")
    # 4. advancement check (section 6 condition 2)
    r15 = "R15 N3c-B3 @R15-0"
    L += ["", f"## 4. Advancement check: {r15} vs {PICK} (+ = R15 better)", "", "| metric | estimate [95% CI] | verdict |", "|---|---|---|"]
    better, worse = [], []
    for n, _, sg in MET[:4]:
        x = sg * (val[r15][n] - val[PICK][n])
        est = pooled(x)
        lo, hi = np.percentile(pooled(x, W), [2.5, 97.5])
        v = "better" if lo > 0 else ("WORSE" if hi < 0 else "n.s.")
        (better if lo > 0 else worse if hi < 0 else []).append(n)
        L.append(f"| {n} | {est:+.4g} [{lo:+.4g}, {hi:+.4g}] | {v} |")
    for q in (0.9, 0.99):
        for nm, m in (("slow", slow), ("normal", ~slow)):
            d0 = tail(stall[PICK], q, m) - tail(stall[r15], q, m)          # + = R15 lower tail (better)
            bs = []
            for dr in draws:
                sel = np.concatenate([by_rec[j] for j in dr])
                sel = sel[m[sel]]
                bs.append(np.quantile(stall[PICK][sel], q) - np.quantile(stall[r15][sel], q))
            lo, hi = np.percentile(bs, [2.5, 97.5])
            v = "better" if lo > 0 else ("WORSE" if hi < 0 else "n.s.")
            if hi < 0:
                worse.append(f"stall p{int(q * 100)} {nm}")
            L.append(f"| stall p{int(q * 100)} {nm} (s, pick - R15) | {d0:+.3f} [{lo:+.3f}, {hi:+.3f}] | {v} |")
    ok = bool(better) and not worse
    L += ["", f"ADVANCEMENT (section 6 condition 2): {'MET' if ok else 'NOT MET'} - better on {better or 'none'}; significant regressions: {worse or 'none'}"]
    out = "\n".join(L) + "\n"
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(out)
    print(out)


if __name__ == "__main__":
    main()
