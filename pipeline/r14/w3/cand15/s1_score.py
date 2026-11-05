"""R15 Stage 1 scorer (LEDGER 20:45Z): paired per-window deltas (cell - base) on the binding metrics, pooled 0.5 slow + 0.5 normal, recording-clustered
bootstrap (B 2000, seed 14) 95% CI; verdict per the pre-registered kill rule (dies if any binding metric regresses with CI excluding 0, or none improves
with CI excluding 0).  Rows must be V4-scored with the switch/rungmix split (rescore_main_keys, rescore_v4, add_split).
  python3 -I s1_score.py runs/<dir> BASE_KEY CELL_KEY[,CELL_KEY...] [OUT.md]"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
BIND = [("Yin", "yin_qoe_bitrate", 1.0), ("rebuffer", "rebuffer_ratio", -1.0), ("switch part", "ssim_db_switch_part", -1.0), ("VMAF", "vmaf_mean", 1.0)]
DESC = [("stall_s", "stall_duration_s"), ("switches", "switch_count"), ("total_bytes", "total_bytes"), ("redownload_bytes", "redownload_bytes"),
        ("rungmix", "ssim_db_rungmix_part")]   # bytes: gate secondary family (coordinator 20:16Z: report in every N3c table)


def rows(d, key):
    out = {}
    for f in glob.glob(str(HERE / d / f"{key}*.jsonl")):
        if Path(f).name.split(".s")[0] != key and not Path(f).name.startswith(key + ".s"):
            continue
        for line in open(f):
            r = json.loads(line)
            out[r["i"]] = r
    return out


def main():
    d, base, cells = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
    B = rows(d, base)
    ids = sorted(B)
    slow = np.array([B[i]["stratum"] == "slow" for i in ids])
    recs = [B[i]["name"].split("#")[0] for i in ids]
    ur = sorted(set(recs))
    idx = np.array([ur.index(x) for x in recs])
    rng = np.random.default_rng(14)
    W = np.stack([np.bincount(rng.integers(0, len(ur), len(ur)), minlength=len(ur))[idx].astype(float) for _ in range(2000)])
    pooled = lambda x, w: 0.5 * (w[..., slow] @ x[slow]) / w[..., slow].sum(-1) + 0.5 * (w[..., ~slow] @ x[~slow]) / w[..., ~slow].sum(-1)   # noqa: E731
    L = [f"# Stage 1 paired deltas vs {base} ({d}; n={len(ids)}, slow {int(slow.sum())}); improvement sign: + = better", "",
         "| cell | " + " | ".join(n for n, _, _ in BIND) + " | verdict | " + " | ".join(n for n, _ in DESC) + " |", "|---|" + "---|" * (len(BIND) + 1 + len(DESC))]
    for c in cells:
        C = rows(d, c)
        assert sorted(C) == ids, (c, len(C), len(ids))
        cells_txt, worse, better = [], False, False
        for name, k, sg in BIND:
            x = np.array([sg * (C[i]["m"][k] - B[i]["m"][k]) for i in ids])
            est, bs = pooled(x, np.ones(len(x))), pooled(x, W)
            lo, hi = np.percentile(bs, [2.5, 97.5])
            worse |= hi < 0
            better |= lo > 0
            f = "{:+.4f}" if max(abs(lo), abs(hi)) < 1 else "{:+.2f}"
            cells_txt.append(f"{f.format(est)} [{f.format(lo)}, {f.format(hi)}]")
        verdict = "DIES (regression)" if worse else ("SURVIVES" if better else "DIES (no improvement)")
        dd = []
        for name, k in DESC:
            x = np.array([C[i]["m"][k] - B[i]["m"][k] for i in ids])
            dd.append(f"{pooled(x, np.ones(len(x))):+.4g}")
        L.append(f"| {c[-14:]} | " + " | ".join(cells_txt) + f" | {verdict} | " + " | ".join(dd) + " |")
    txt = "\n".join(L) + "\n"
    if len(sys.argv) > 4:
        Path(sys.argv[4]).write_text(txt)
    print(txt)


if __name__ == "__main__":
    main()
