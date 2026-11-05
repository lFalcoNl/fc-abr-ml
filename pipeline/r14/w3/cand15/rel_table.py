"""R9->R14 release baseline table (coordinator 17:17Z; LEDGER 17:25Z): SEL 1200 imod, K76, V4, sim15.
Rows: runs/sel_v2imod_relk76/<release key>.s*of4.jsonl (rescored V4); comparators runs/sel_v2k76imod (Thr, BOLA, RMPC) and runs/sel_v2_x1ck76 (Fugu mode c).
Per arm: mean VMAF, rebuffer ratio, Yin QoE (bitrate), ssim_db_abs_change, switches per media minute (switch_count / (n_segments * 2 s / 60)),
for slow / normal / pooled (= 0.5 slow + 0.5 normal).  Paired deltas (arm - pick-f100) per window, recording-clustered bootstrap (B 2000, seed 14) 95% CI.
Descriptive only.   python3 -I rel_table.py [OUT.md]"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
R = HERE / "runs"
PICK = "rel_R14b_pick_f100"
ARMS = [("R9 r9i", "rel_R9_r9i"), ("R10 r10b", "rel_R10_r10b"), ("R11/R13 r11c", "rel_R11R13_r11c"), ("R14a sw15", "rel_R14a_sw15"), ("R14b pick f100", PICK),
        ("R9 r9i rung0 (sens.)", "rel_R9_r9i_rung0"), ("R10 r10b rung0 (sens.)", "rel_R10_r10b_rung0"), ("R11/R13 r11c rung0 (sens.)", "rel_R11R13_r11c_rung0")]
COMPS = [("Thr", "sel_v2k76imod/dashjs_throughput.s*"), ("BOLA", "sel_v2k76imod/dashjs_bola.s*"), ("RobustMPC", "sel_v2k76imod/released_robustmpc.s*"),
         ("Fugu (mode c)", "sel_v2_x1ck76/released_fugu.s*")]
MET = [("VMAF", lambda m: m["vmaf_mean"]), ("reb", lambda m: m["rebuffer_ratio"]), ("Yin", lambda m: m["yin_qoe_bitrate"]),
       ("|dSSIM|dB", lambda m: m["ssim_db_abs_change"]), ("sw/min", lambda m: m["switch_count"] / (m["n_segments"] * 2.0 / 60.0))]


def load(pat):
    rows = {}
    for f in glob.glob(str(R / pat)):
        for line in open(f):
            r = json.loads(line)
            rows[r["i"]] = r
    return rows


def main():
    data = {lab: load(f"sel_v2imod_relk76/{k}.s*of4.jsonl") for lab, k in ARMS}
    data.update({lab: load(p) for lab, p in COMPS})
    pick = data["R14b pick f100"]
    ids = sorted(pick)
    assert len(ids) == 1200, len(ids)
    slow = np.array([pick[i]["stratum"] == "slow" for i in ids])
    recs = [pick[i]["name"].split("#")[0] for i in ids]
    ur = sorted(set(recs))
    idx = np.array([ur.index(r) for r in recs])
    rng = np.random.default_rng(14)
    W = np.stack([np.bincount(rng.integers(0, len(ur), len(ur)), minlength=len(ur))[idx].astype(float) for _ in range(2000)])

    def pooled(x, w=None):
        w = np.ones(len(x)) if w is None else w
        return 0.5 * (w[..., slow] @ x[slow]) / w[..., slow].sum(-1) + 0.5 * (w[..., ~slow] @ x[~slow]) / w[..., ~slow].sum(-1)

    L = ["# R9->R14 release baseline (sim15, SEL 1200 imod, K76, V4; Fugu mode c)", "",
         "Levels: slow / normal / pooled (0.5 slow + 0.5 normal). |dSSIM|dB = ssim_db_abs_change; sw/min = switches per media minute.", "",
         "| arm | n | " + " | ".join(f"{n} slow / normal / pooled" for n, _ in MET) + " |", "|---|---|" + "---|" * len(MET)]
    for lab in [a for a, _ in ARMS] + [c for c, _ in COMPS]:
        d = data[lab]
        if len(d) != 1200:
            L.append(f"| {lab} | {len(d)} | (incomplete) |")
            continue
        cells = []
        for _, f in MET:
            x = np.array([f(d[i]["m"]) for i in ids])
            fmt = "{:.4f}" if abs(x.mean()) < 1 else "{:.2f}"
            cells.append(" / ".join(fmt.format(v) for v in (x[slow].mean(), x[~slow].mean(), pooled(x))))
        L.append(f"| {lab} | {len(d)} | " + " | ".join(cells) + " |")
    L += ["", "Paired deltas vs R14b pick f100 (arm - pick), pooled, recording-clustered bootstrap 95% CI; slow-only delta in brackets.", "",
          "| arm | " + " | ".join(n for n, _ in MET) + " |", "|---|" + "---|" * len(MET)]
    for lab in [a for a, _ in ARMS if a != "R14b pick f100"] + [c for c, _ in COMPS]:
        d = data[lab]
        if len(d) != 1200:
            continue
        cells = []
        for _, f in MET:
            x = np.array([f(d[i]["m"]) - f(pick[i]["m"]) for i in ids])
            est, bs = pooled(x), pooled(x, W)
            lo, hi = np.percentile(bs, [2.5, 97.5])
            fmt = "{:+.4f}" if max(abs(lo), abs(hi)) < 1 else "{:+.2f}"
            cells.append(f"{fmt.format(est)} [{fmt.format(lo)}, {fmt.format(hi)}] ({fmt.format(x[slow].mean())})")
        L.append(f"| {lab} | " + " | ".join(cells) + " |")
    # R15 accent (owner, DECISIONS main 2f127287): advantage of each release over the advanced comparators on the 4 target metrics; positive = ML better
    ADV = [("Yin", lambda m: m["yin_qoe_bitrate"], 1.0), ("reb", lambda m: m["rebuffer_ratio"], -1.0), ("VMAF", lambda m: m["vmaf_mean"], 1.0),
           ("|dSSIM|dB", lambda m: m["ssim_db_abs_change"], -1.0)]
    for cl in ("RobustMPC", "Fugu (mode c)"):
        c = data[cl]
        L += ["", f"Advantage vs {cl} (positive = ML better; reb and |dSSIM| as comparator - ML), pooled, clustered 95% CI, z = est / bootstrap SD; slow-only in brackets.", "",
              "| release | " + " | ".join(n for n, _, _ in ADV) + " |", "|---|" + "---|" * len(ADV)]
        for lab, _ in ARMS:
            d = data[lab]
            if len(d) != 1200:
                continue
            cells = []
            for _, f, sg in ADV:
                x = np.array([sg * (f(d[i]["m"]) - f(c[i]["m"])) for i in ids])
                est, bs = pooled(x), pooled(x, W)
                lo, hi = np.percentile(bs, [2.5, 97.5])
                z = est / bs.std() if bs.std() > 0 else float("nan")
                fmt = "{:+.4f}" if max(abs(lo), abs(hi)) < 1 else "{:+.2f}"
                cells.append(f"{fmt.format(est)} [{fmt.format(lo)}, {fmt.format(hi)}] z {z:.1f} ({fmt.format(x[slow].mean())})")
            L.append(f"| {lab} | " + " | ".join(cells) + " |")
    out = "\n".join(L) + "\n"
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(out)
    print(out)


if __name__ == "__main__":
    main()
